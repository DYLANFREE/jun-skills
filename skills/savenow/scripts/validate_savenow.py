#!/usr/bin/env python3
"""Structural validator for a project-local Savenow v3 memory system."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys


CORE_FILES = {
    "root": Path("SAVENOW.md"),
    "guide": Path("_savenow/GUIDE.md"),
    "project": Path("_savenow/PROJECT.md"),
    "checkpoint": Path("_savenow/CHECKPOINT.md"),
    "memory": Path("_savenow/MEMORY.md"),
    "changelog": Path("_savenow/CHANGELOG.md"),
    "index": Path("_savenow/INDEX.md"),
    "handoff_index": Path("_savenow/handoffs/INDEX.md"),
    "history_index": Path("_savenow/history/INDEX.md"),
}

STARTUP_ADAPTERS = {
    "Codex / Cursor": Path("AGENTS.md"),
    "Claude": Path("CLAUDE.md"),
}

V2_CURRENT_FILES = (
    Path("_savenow/HANDOFF.md"),
    Path("_savenow/DECISIONS.md"),
    Path("_savenow/LESSONS.md"),
)

REQUIRED_HEADINGS = {
    "guide": (
        "## 3. 恢复工程",
        "## 4. 首次整理一个工程",
        "## 5. 保存或更新",
        "## 6. 工作线与交接",
        "## 8. 压缩与归档",
        "## 9. 冲突与权威顺序",
        "## 10. 权限边界",
    ),
    "project": (
        "## 背景与服务对象",
        "## 根目标与真实价值",
        "## 整体架构",
        "## 角色、权力与责任边界",
        "## 权威事实来源",
    ),
    "checkpoint": (
        "## 现在真正要解决的根问题",
        "## 有效工作线",
        "## 已确认事实与完成证明",
        "## 主人裁定与当前授权",
        "## 推理与仍未验证内容",
        "## 自然接续",
    ),
    "memory": ("## 当前有效决定", "## 可复用错误经验"),
    "index": (
        "## 当前文件地图",
        "## 权威与证据来源地图",
        "## 业务关键词索引",
        "## 旧交接与成熟体系整合",
        "## 未解决冲突",
    ),
    "handoff_index": (
        "## Active",
        "## Waiting",
        "## Parked",
        "## Done / Superseded / Archived",
        "## Legacy mapping",
    ),
}

DATE_RE = re.compile(r"\b20\d{2}-[01]\d-[0-3]\d\b")
PLACEHOLDER_RE = re.compile(r"\{\{[^{}]+\}\}")
WORKSTREAM_RE = re.compile(r"\bW-20\d{6}-\d{3}\b")
HANDOFF_RE = re.compile(r"\bH-20\d{6}-\d{3}\b")
DECISION_HEADING_RE = re.compile(r"(?m)^###\s+(D-20\d{6}-\d{3})\b")
LESSON_HEADING_RE = re.compile(r"(?m)^###\s+(L-20\d{6}-\d{3})\b")
EVENT_ROW_RE = re.compile(r"(?m)^\|\s*(E-20\d{6}-\d{3})\s*\|")
WORKSTREAM_ROW_RE = re.compile(r"(?m)^\|\s*(W-20\d{6}-\d{3})\s*\|")
CODE_PATH_RE = re.compile(r"`([^`\n]+)`")
ALLOWED_HANDOFF_STATUSES = {"active", "waiting", "parked", "done", "superseded"}


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def read_text(path: Path, report: Report) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        report.error(f"无法读取 {path}: {exc}")
        return ""


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    values: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return values
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"\'')
    return {}


def safe_resolve(root: Path, base: Path, raw: str, report: Report, source: Path) -> Path | None:
    if "{{" in raw or raw.lower() in {"none", "n/a"}:
        return None
    candidate = Path(raw)
    resolved = candidate.resolve() if candidate.is_absolute() else (base / candidate).resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        report.error(f"路径越出工程根目录：{source.relative_to(root)} -> {raw}")
        return None
    if not resolved.exists():
        report.error(f"索引路径不存在：{source.relative_to(root)} -> {raw}")
        return None
    return resolved


def validate_index_paths(root: Path, index_path: Path, text: str, report: Report) -> None:
    for raw in CODE_PATH_RE.findall(text):
        raw = raw.strip()
        if raw.startswith(("http://", "https://")):
            continue
        safe_resolve(root, index_path.parent, raw, report, index_path)


def parse_checkpoint_workstreams(text: str, report: Report) -> dict[str, dict[str, str]]:
    section = text.split("## 有效工作线", 1)[-1].split("\n## ", 1)[0]
    workstreams: dict[str, dict[str, str]] = {}
    for line in section.splitlines():
        if not WORKSTREAM_RE.search(line) or not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            report.error(f"CHECKPOINT 工作线行字段不足：{line.strip()}")
            continue
        workstream_id, status, breakpoint, handoff, next_gate, owner = cells[:6]
        if workstream_id in workstreams:
            report.error(f"CHECKPOINT 重复定义工作线：{workstream_id}")
            continue
        if status not in ALLOWED_HANDOFF_STATUSES:
            report.error(f"CHECKPOINT 工作线 {workstream_id} 状态无效：{status}")
        if status in {"active", "waiting", "parked"} and next_gate.lower() in {"", "none", "无", "n/a"}:
            report.error(f"CHECKPOINT 工作线 {workstream_id} 缺少下一道门")
        workstreams[workstream_id] = {
            "status": status,
            "breakpoint": breakpoint,
            "handoff": handoff,
            "next_gate": next_gate,
            "owner": owner,
        }
    return workstreams


def validate_handoffs(
    root: Path,
    texts: dict[str, str],
    workstreams: dict[str, dict[str, str]],
    report: Report,
) -> None:
    handoff_dir = root / "_savenow/handoffs"
    handoff_files = sorted(path for path in handoff_dir.rglob("*.md") if path.name != "INDEX.md")
    index_text = texts.get("handoff_index", "")
    checkpoint_text = texts.get("checkpoint", "")
    seen_handoff_ids: dict[str, Path] = {}
    handoff_workstreams: dict[str, str] = {}
    current_by_workstream: defaultdict[str, list[Path]] = defaultdict(list)

    for path in handoff_files:
        relative = path.relative_to(root)
        if path.is_symlink():
            report.error(f"handoff 不可使用符号链接：{relative}")
            continue
        text = read_text(path, report)
        if PLACEHOLDER_RE.search(text):
            report.error(f"存在未替换占位符：{relative}")
        meta = parse_frontmatter(text)
        required = ("handoff_id", "workstream_id", "status", "last_updated")
        missing = [key for key in required if not meta.get(key)]
        if missing:
            report.error(f"handoff 缺少 frontmatter 字段 {', '.join(missing)}：{relative}")
            continue

        handoff_id = meta["handoff_id"]
        workstream_id = meta["workstream_id"]
        status = meta["status"]
        if not HANDOFF_RE.fullmatch(handoff_id):
            report.error(f"无效 handoff ID {handoff_id}：{relative}")
        if not WORKSTREAM_RE.fullmatch(workstream_id):
            report.error(f"无效工作线 ID {workstream_id}：{relative}")
        if status not in ALLOWED_HANDOFF_STATUSES:
            report.error(f"无效 handoff 状态 {status}：{relative}")
        relative_in_handoffs = path.relative_to(handoff_dir)
        if status in {"active", "waiting", "parked"} and relative_in_handoffs.parts[0] != "current":
            report.error(f"当前 handoff 必须放在 handoffs/current/：{relative}")
        if status in {"done", "superseded"}:
            parts = relative_in_handoffs.parts
            if len(parts) < 3 or parts[0] != "archive" or not re.fullmatch(r"20\d{2}", parts[1]):
                report.error(f"完成或被取代的 handoff 必须放在 handoffs/archive/YYYY/：{relative}")
        if not DATE_RE.search(meta["last_updated"]):
            report.error(f"handoff last_updated 缺少有效日期：{relative}")
        if not path.name.startswith(handoff_id):
            report.error(f"handoff 文件名必须以 {handoff_id} 开头：{relative}")
        if handoff_id in seen_handoff_ids:
            report.error(
                f"重复 handoff ID {handoff_id}：{seen_handoff_ids[handoff_id].relative_to(root)} 与 {relative}"
            )
        seen_handoff_ids[handoff_id] = path
        handoff_workstreams[handoff_id] = workstream_id
        if handoff_id not in index_text or workstream_id not in index_text:
            report.error(f"handoff 未完整登记 ID/工作线：{relative}")
        if status in {"active", "waiting", "parked"}:
            current_by_workstream[workstream_id].append(path)
            if workstream_id not in workstreams:
                report.error(f"有效 handoff 的工作线未出现在 CHECKPOINT：{relative}")
            elif workstreams[workstream_id]["status"] != status:
                report.error(
                    f"工作线 {workstream_id} 状态不一致：CHECKPOINT={workstreams[workstream_id]['status']}，handoff={status}"
                )
        if str(relative_in_handoffs) not in index_text and str(relative) not in index_text:
            report.error(f"handoff 文件未登记路径：{relative}")

    for workstream_id, paths in current_by_workstream.items():
        if len(paths) > 1:
            joined = ", ".join(str(path.relative_to(root)) for path in paths)
            report.error(f"工作线 {workstream_id} 有多个当前 handoff：{joined}")

    for workstream_id, row in workstreams.items():
        reference = row["handoff"].strip()
        ids = set(HANDOFF_RE.findall(reference))
        if not ids and re.match(r"^(?:无|none|n/a)(?:$|[；;，,\s])", reference, re.IGNORECASE):
            continue
        paths = re.findall(r"\]\(<?([^)>]+)>?\)", reference)
        if not paths:
            paths = CODE_PATH_RE.findall(reference)
        if not paths and ".md" in reference:
            paths = [reference.strip("` ")]
        if len(ids) != 1:
            report.error(f"CHECKPOINT 工作线 {workstream_id} 必须指向一个 handoff 或明确写无")
            continue
        handoff_id = next(iter(ids))
        target = seen_handoff_ids.get(handoff_id)
        if target is None:
            report.error(f"CHECKPOINT 工作线 {workstream_id} 引用了不存在的 handoff：{handoff_id}")
            continue
        if handoff_workstreams[handoff_id] != workstream_id:
            report.error(f"CHECKPOINT 工作线 {workstream_id} 指向了其他工作线的 handoff：{handoff_id}")
        for raw in paths:
            raw = raw.split("#", 1)[0].strip()
            base = root if raw.startswith("_savenow/") else (root / "_savenow")
            resolved = safe_resolve(root, base, raw, report, root / CORE_FILES["checkpoint"])
            if resolved is not None and resolved != target.resolve():
                report.error(f"CHECKPOINT 工作线 {workstream_id} 的路径与 handoff 不一致：{raw}")

    for handoff_id in set(HANDOFF_RE.findall(checkpoint_text)):
        if handoff_id not in seen_handoff_ids:
            report.error(f"CHECKPOINT 引用了不存在的 handoff：{handoff_id}")


def validate_coverage(root: Path, report: Report) -> None:
    handoff_index_path = root / CORE_FILES["handoff_index"]
    history_index_path = root / CORE_FILES["history_index"]
    handoff_index = read_text(handoff_index_path, report) if handoff_index_path.exists() else ""
    history_index = read_text(history_index_path, report) if history_index_path.exists() else ""

    handoff_dir = root / "_savenow/handoffs"
    for path in handoff_dir.rglob("*.md") if handoff_dir.exists() else []:
        if path.name == "INDEX.md":
            continue
        if path.is_symlink():
            report.error(f"handoff 不可使用符号链接：{path.relative_to(root)}")
            continue
        relative_to_dir = str(path.relative_to(handoff_dir))
        relative_to_root = str(path.relative_to(root))
        if relative_to_dir not in handoff_index and relative_to_root not in handoff_index:
            report.error(f"未被 handoffs/INDEX.md 索引：{relative_to_root}")

    history_dir = root / "_savenow/history"
    for path in history_dir.rglob("*.md") if history_dir.exists() else []:
        if path.name == "INDEX.md":
            continue
        if path.is_symlink():
            report.error(f"history 不可使用符号链接：{path.relative_to(root)}")
            continue
        relative_to_dir = str(path.relative_to(history_dir))
        relative_to_root = str(path.relative_to(root))
        if relative_to_dir not in history_index and relative_to_root not in history_index:
            report.error(f"未被 history/INDEX.md 索引：{relative_to_root}")


def duplicate_definitions(root: Path, texts: dict[str, str], report: Report) -> None:
    definitions: defaultdict[str, list[str]] = defaultdict(list)

    memory_path = root / CORE_FILES["memory"]
    for pattern in (DECISION_HEADING_RE, LESSON_HEADING_RE):
        for stable_id in pattern.findall(texts.get("memory", "")):
            definitions[stable_id].append(str(memory_path.relative_to(root)))

    checkpoint_path = root / CORE_FILES["checkpoint"]
    for stable_id in WORKSTREAM_ROW_RE.findall(texts.get("checkpoint", "")):
        definitions[stable_id].append(str(checkpoint_path.relative_to(root)))

    changelog_path = root / CORE_FILES["changelog"]
    for stable_id in EVENT_ROW_RE.findall(texts.get("changelog", "")):
        definitions[stable_id].append(str(changelog_path.relative_to(root)))

    history_dir = root / "_savenow/history"
    for path in history_dir.rglob("*.md") if history_dir.exists() else []:
        if path.name == "INDEX.md":
            continue
        if path.is_symlink():
            continue
        text = read_text(path, report)
        for pattern in (DECISION_HEADING_RE, LESSON_HEADING_RE, EVENT_ROW_RE):
            for stable_id in pattern.findall(text):
                definitions[stable_id].append(str(path.relative_to(root)))

    for stable_id, locations in definitions.items():
        if len(locations) > 1:
            report.error(f"稳定 ID 被重复定义 {stable_id}：{', '.join(locations)}")


def validate(root: Path) -> Report:
    report = Report()
    texts: dict[str, str] = {}

    for key, relative in CORE_FILES.items():
        path = root / relative
        if not path.is_file():
            report.error(f"缺少必需文件：{relative}")
            continue
        if path.is_symlink():
            report.error(f"必需文件不可使用符号链接：{relative}")
            continue
        texts[key] = read_text(path, report)

    adapter_texts: dict[str, str] = {}
    for provider, relative in STARTUP_ADAPTERS.items():
        path = root / relative
        if not path.is_file():
            report.error(f"缺少 {provider} 启动路牌：{relative}")
            continue
        if path.is_symlink():
            report.error(f"启动路牌不可使用符号链接：{relative}")
            continue
        adapter_texts[provider] = read_text(path, report)

    if report.errors:
        return report

    root_text = texts["root"]
    if not re.search(r"(?m)^-\s*版本[：:]\s*3\s*$", root_text):
        report.error("SAVENOW.md 未声明版本 3")
    for required_path in (
        "_savenow/GUIDE.md",
        "_savenow/PROJECT.md",
        "_savenow/CHECKPOINT.md",
        "_savenow/INDEX.md",
    ):
        if required_path not in root_text:
            report.error(f"SAVENOW.md 恢复入口缺少：{required_path}")

    for provider, relative in STARTUP_ADAPTERS.items():
        text = adapter_texts.get(provider, "")
        if "SAVENOW.md" not in text:
            report.error(f"{provider} 启动路牌没有指向根目录 SAVENOW.md：{relative}")
        if PLACEHOLDER_RE.search(text):
            report.error(f"{relative} 存在未替换占位符")

    for relative in ("../AGENTS.md", "../CLAUDE.md"):
        if relative not in texts["index"]:
            report.error(f"_savenow/INDEX.md 未登记启动路牌：{relative}")

    for path in V2_CURRENT_FILES:
        if (root / path).exists():
            report.error(f"v3 中仍有会竞争当前真相的旧文件：{path}")

    for key, required_headings in REQUIRED_HEADINGS.items():
        text = texts.get(key, "")
        for heading in required_headings:
            if heading not in text:
                report.error(f"{CORE_FILES[key]} 缺少章节：{heading}")

    for key, text in texts.items():
        matches = PLACEHOLDER_RE.findall(text)
        if matches:
            report.error(f"{CORE_FILES[key]} 存在 {len(matches)} 个未替换占位符")

    for key in ("root", "project", "checkpoint", "memory", "index", "handoff_index", "history_index"):
        if not DATE_RE.search(texts.get(key, "")):
            report.error(f"{CORE_FILES[key]} 缺少可核实日期")

    for key in ("index", "handoff_index", "history_index"):
        validate_index_paths(root, root / CORE_FILES[key], texts[key], report)

    workstreams = parse_checkpoint_workstreams(texts["checkpoint"], report)
    validate_handoffs(root, texts, workstreams, report)
    validate_coverage(root, report)
    duplicate_definitions(root, texts, report)

    event_ids = EVENT_ROW_RE.findall(texts["changelog"])
    duplicates = [item for item, count in Counter(event_ids).items() if count > 1]
    for stable_id in duplicates:
        report.error(f"CHANGELOG 重复事件 ID：{stable_id}")
    if len(event_ids) > 12:
        report.warn(f"CHANGELOG 当前有 {len(event_ids)} 条事件，建议归档到 12 条以内")

    checkpoint_lines = len(texts["checkpoint"].splitlines())
    memory_lines = len(texts["memory"].splitlines())
    if checkpoint_lines > 220:
        report.warn(f"CHECKPOINT 有 {checkpoint_lines} 行，可能已妨碍快速恢复")
    if memory_lines > 420:
        report.warn(f"MEMORY 有 {memory_lines} 行，建议检查是否需要压缩历史")
    if len(texts["root"].splitlines()) > 60:
        report.warn("SAVENOW.md 超过 60 行，根入口可能已经承担了交接正文")

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate structural consistency of Savenow v3.")
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()

    root = args.project_root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    report = validate(root)
    for warning in report.warnings:
        print(f"WARN\t{warning}")
    for error in report.errors:
        print(f"FAIL\t{error}")
    if report.errors:
        print(f"RESULT\tFAIL ({len(report.errors)} errors, {len(report.warnings)} warnings)")
        return 1
    print(f"RESULT\tPASS ({len(report.warnings)} warnings)")
    print("BOUNDARY\tStartup routing and structural consistency only; factual truth and natural cross-AI recovery still require blind acceptance.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
