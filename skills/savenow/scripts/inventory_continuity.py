#!/usr/bin/env python3
"""Read-only inventory of files that may contain project continuity facts."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re


EXCLUDED_DIRS = {
    ".git",
    ".svn",
    ".hg",
    "_savenow",
    "node_modules",
    "vendor",
    "dist",
    "build",
    "__pycache__",
}
TEXT_SUFFIXES = {".md", ".txt", ".rst"}
MAX_BYTES = 1_000_000

NAME_SIGNALS = {
    "handoff": 8,
    "交接": 8,
    "checkpoint": 8,
    "断点": 8,
    "continuity": 7,
    "连续": 7,
    "续航": 7,
    "memory": 6,
    "记忆": 6,
    "decision": 5,
    "决定": 5,
    "裁定": 5,
    "lesson": 5,
    "错误": 5,
    "复盘": 4,
    "changelog": 4,
    "日志": 3,
    "guide": 3,
    "指南": 3,
    "readme": 2,
    "agents": 3,
    "claude": 2,
    "saveme": 8,
    "savenow": 8,
}

CONTENT_SIGNALS = {
    "当前断点": 5,
    "下一步": 3,
    "下一道门": 4,
    "已确认事实": 4,
    "完成证明": 4,
    "权限边界": 4,
    "不得": 2,
    "交接": 3,
    "恢复": 3,
    "continuation": 3,
    "source of truth": 4,
    "authority": 3,
    "superseded": 3,
}


@dataclass(frozen=True)
class Candidate:
    path: Path
    score: int
    signals: tuple[str, ...]


def score_file(path: Path) -> Candidate | None:
    if path.suffix.lower() not in TEXT_SUFFIXES:
        return None
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None

    haystack_name = path.name.lower()
    haystack_content = text[:80_000].lower()
    score = 0
    signals: list[str] = []

    for signal, weight in NAME_SIGNALS.items():
        if signal.lower() in haystack_name:
            score += weight
            signals.append(f"name:{signal}")

    for signal, weight in CONTENT_SIGNALS.items():
        if signal.lower() in haystack_content:
            score += weight
            signals.append(f"content:{signal}")

    heading_bonus = len(re.findall(r"(?m)^#{1,3}\s+", text[:80_000]))
    if heading_bonus:
        score += min(heading_bonus, 3)

    if score < 3:
        return None
    return Candidate(path=path, score=score, signals=tuple(signals))


def inventory(root: Path) -> list[Candidate]:
    root = root.resolve()
    candidates: list[Candidate] = []
    for path in root.rglob("*"):
        if path.is_symlink() or not path.is_file():
            continue
        try:
            path.resolve().relative_to(root)
        except ValueError:
            continue
        try:
            relative_parts = path.relative_to(root).parts
        except ValueError:
            continue
        if any(part in EXCLUDED_DIRS for part in relative_parts[:-1]):
            continue
        candidate = score_file(path)
        if candidate:
            candidates.append(candidate)
    return sorted(candidates, key=lambda item: (-item.score, str(item.path)))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only inventory of possible handoff, checkpoint, memory, and authority files."
    )
    parser.add_argument("project_root", type=Path)
    parser.add_argument("--limit", type=int, default=80)
    args = parser.parse_args()

    root = args.project_root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    print(f"ROOT\t{root}")
    print("NOTE\tCandidates only; scores do not establish truth, authority, or freshness.")
    print("SCORE\tPATH\tSIGNALS")
    for candidate in inventory(root)[: max(args.limit, 0)]:
        relative = candidate.path.relative_to(root)
        print(f"{candidate.score}\t{relative}\t{','.join(candidate.signals)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
