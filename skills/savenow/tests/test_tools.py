"""Checks for the bundled read-only tools; not a model-behavior evaluation."""

import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
import unittest


PACKAGE = Path(__file__).resolve().parents[1]
EXAMPLE = PACKAGE / "examples/first-save/after"


def load_tool(name):
    spec = importlib.util.spec_from_file_location(name, PACKAGE / "scripts" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


validator = load_tool("validate_savenow")
inventory = load_tool("inventory_continuity")


class ToolChecks(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = (Path(self.workspace.name) / "project").resolve()
        shutil.copytree(EXAMPLE, self.root)

    def test_saved_example_is_structurally_consistent(self):
        self.assertEqual(validator.validate(self.root).errors, [])

    def test_missing_startup_route_is_rejected(self):
        (self.root / "AGENTS.md").unlink()
        self.assertTrue(validator.validate(self.root).errors)

    def test_unrouted_startup_file_is_rejected(self):
        (self.root / "CLAUDE.md").write_text("# Project\nNo recovery route.\n", encoding="utf-8")
        self.assertTrue(validator.validate(self.root).errors)

    def test_unfilled_checkpoint_is_rejected(self):
        with (self.root / "_savenow/CHECKPOINT.md").open("a", encoding="utf-8") as stream:
            stream.write("\n{{UNFILLED}}\n")
        self.assertTrue(validator.validate(self.root).errors)

    def test_index_cannot_escape_project(self):
        outside = self.root.parent / "outside.md"
        outside.write_text("Outside the project.\n", encoding="utf-8")
        with (self.root / "_savenow/INDEX.md").open("a", encoding="utf-8") as stream:
            stream.write("\n`../../outside.md`\n")
        self.assertTrue(validator.validate(self.root).errors)

    def test_unindexed_history_is_rejected(self):
        (self.root / "_savenow/history/unindexed.md").write_text("Preserved old record.\n", encoding="utf-8")
        self.assertTrue(validator.validate(self.root).errors)

    def test_duplicate_decision_ids_are_rejected(self):
        with (self.root / "_savenow/MEMORY.md").open("a", encoding="utf-8") as stream:
            stream.write("\n### D-20300101-999 First\n\n### D-20300101-999 Second\n")
        self.assertTrue(validator.validate(self.root).errors)

    def test_handoff_for_another_workstream_is_rejected(self):
        path = self.root / "_savenow/CHECKPOINT.md"
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        for index, line in enumerate(lines):
            if line.startswith("| W-20261106-001 |"):
                cells = line.split("|")
                cells[4] = " handoffs/current/H-20261106-001-窄屏阅读.md "
                lines[index] = "|".join(cells)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertTrue(validator.validate(self.root).errors)

    def test_nonexistent_handoff_path_is_rejected(self):
        path = self.root / "_savenow/CHECKPOINT.md"
        text = path.read_text(encoding="utf-8").replace(
            "handoffs/current/H-20261106-001-窄屏阅读.md",
            "handoffs/current/nonexistent/H-20261106-001-窄屏阅读.md",
        )
        path.write_text(text, encoding="utf-8")
        self.assertTrue(validator.validate(self.root).errors)

    def test_inventory_excludes_internal_memory_dependencies_and_symlinks(self):
        outside = self.root.parent / "outside-handoff.md"
        outside.write_text("# Handoff\nAuthority and current checkpoint.\n", encoding="utf-8")
        (self.root / "linked-handoff.md").symlink_to(outside)
        dependency = self.root / "node_modules"
        dependency.mkdir()
        (dependency / "HANDOFF.md").write_text("# Handoff\nAuthority.\n", encoding="utf-8")
        found = [item.path.relative_to(self.root) for item in inventory.inventory(self.root)]
        self.assertTrue(found)
        self.assertTrue(all("_savenow" not in path.parts for path in found))
        self.assertTrue(all("node_modules" not in path.parts for path in found))
        self.assertNotIn(Path("linked-handoff.md"), found)


if __name__ == "__main__":
    unittest.main()
