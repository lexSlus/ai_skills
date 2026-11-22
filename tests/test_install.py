import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bundle_install", ROOT / "scripts/install.py")
install = importlib.util.module_from_spec(spec)
spec.loader.exec_module(install)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.project = self.base / "project with spaces"
        self.project.mkdir()

    def apply(self, source=ROOT, update=False, adopt_existing=False):
        root, changes = install.plan_install(source, self.project, update, adopt_existing)
        install.apply_install(root, changes)
        return changes

    def source_copy(self):
        copy = self.base / "source"
        for directory in ("skills", "agents"):
            shutil.copytree(ROOT / directory, copy / directory, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(ROOT / "VERSION", copy / "VERSION")
        return copy

    def test_dry_run_writes_nothing(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/install.py"), "--project", str(self.project)], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(b"Dry run only", result.stdout)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_install_is_complete_and_idempotent(self):
        self.apply()
        manifest = json.loads((self.project / install.MANIFEST).read_text())
        self.assertEqual(len(manifest["files"]), len(install.payload(ROOT)))
        for relative, checksum in manifest["files"].items():
            self.assertEqual(install.digest((self.project / relative).read_bytes()), checksum)
        self.assertTrue(all(change[3] == "unchanged" for change in self.apply()))

    def test_preserves_settings_and_project_guidance(self):
        files = {"AGENTS.md": b"team rules", ".codex/config.toml": b"model = 'custom'", ".gitignore": b"local-ignore"}
        for name, data in files.items():
            path = self.project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.apply()
        for name, data in files.items():
            self.assertEqual((self.project / name).read_bytes(), data)

    def test_conflict_stops_before_any_payload_write(self):
        conflict = self.project / ".agents/skills/ai-review/SKILL.md"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("my local skill")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.apply()
        self.assertFalse((self.project / ".codex").exists())
        self.assertFalse((self.project / ".agents/skills/ai-implement").exists())
        self.assertEqual(conflict.read_text(), "my local skill")

    def test_destination_symlink_is_rejected(self):
        outside = self.base / "outside"
        outside.mkdir()
        (self.project / ".agents").symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.apply()
        self.assertEqual(list(outside.iterdir()), [])

    def test_dangling_file_symlink_is_rejected(self):
        path = self.project / ".codex/ai-workflow-install.json"
        path.parent.mkdir()
        path.symlink_to(self.base / "missing")
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.apply()

    def test_source_symlink_is_rejected(self):
        source = self.source_copy()
        (source / "skills/ai-review/extra.md").symlink_to(ROOT / "README.md")
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.apply(source)

    def test_unchanged_managed_file_can_update(self):
        self.apply()
        source = self.source_copy()
        path = source / "skills/ai-review/SKILL.md"
        path.write_text(path.read_text() + "\nAdditional review rule.\n")
        self.apply(source, update=True)
        self.assertEqual((self.project / ".agents/skills/ai-review/SKILL.md").read_bytes(), path.read_bytes())

    def test_update_does_not_overwrite_local_edit(self):
        self.apply()
        path = self.project / ".agents/skills/ai-review/SKILL.md"
        path.write_text("local edits")
        old_manifest = (self.project / install.MANIFEST).read_bytes()
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.apply(update=True)
        self.assertEqual(path.read_text(), "local edits")
        self.assertEqual((self.project / install.MANIFEST).read_bytes(), old_manifest)

    def test_update_requires_manifest(self):
        with self.assertRaisesRegex(ValueError, "requires"):
            self.apply(update=True)

    def test_changed_bundle_requires_update_flag(self):
        self.apply()
        source = self.source_copy()
        (source / "agents/ai-builder.toml").write_text("new profile")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.apply(source)

    def test_corrupt_manifest_is_not_replaced(self):
        path = self.project / install.MANIFEST
        path.parent.mkdir()
        path.write_text("not json")
        with self.assertRaisesRegex(ValueError, "Invalid"):
            self.apply()
        self.assertEqual(path.read_text(), "not json")

    def test_destination_directory_instead_of_file_is_rejected(self):
        (self.project / ".codex/agents/ai-builder.toml").mkdir(parents=True)
        with self.assertRaisesRegex(ValueError, "regular file"):
            self.apply()

    def test_identical_unmanaged_file_requires_explicit_adoption(self):
        relative, data = next(iter(install.payload(ROOT).items()))
        path = self.project / relative
        path.parent.mkdir(parents=True)
        path.write_bytes(data)
        with self.assertRaisesRegex(ValueError, "Unmanaged identical"):
            self.apply()
        self.assertFalse((self.project / install.MANIFEST).exists())
        self.assertEqual(path.read_bytes(), data)
        changes = self.apply(adopt_existing=True)
        self.assertIn("adopt", [entry[3] for entry in changes])
        self.assertTrue((self.project / install.MANIFEST).is_file())

    def test_adoption_does_not_overwrite_different_content(self):
        path = self.project / ".agents/skills/ai-review/SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text("user content")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.apply(adopt_existing=True)
        self.assertEqual(path.read_text(), "user content")
        self.assertFalse((self.project / install.MANIFEST).exists())

    def test_explicitly_adopted_file_can_later_update(self):
        relative = ".agents/skills/ai-review/SKILL.md"
        path = self.project / relative
        path.parent.mkdir(parents=True)
        path.write_bytes(install.payload(ROOT)[relative])
        self.apply(adopt_existing=True)
        source = self.source_copy()
        upstream = source / "skills/ai-review/SKILL.md"
        upstream.write_text(upstream.read_text() + "\nUpdated rule.\n")
        self.apply(source, update=True)
        self.assertEqual(path.read_bytes(), upstream.read_bytes())

    def test_removed_upstream_file_requires_manual_review(self):
        self.apply()
        source = self.source_copy()
        (source / "agents/ai-builder.toml").unlink()
        with self.assertRaisesRegex(ValueError, "removed upstream"):
            self.apply(source, update=True)
        self.assertTrue((self.project / ".codex/agents/ai-builder.toml").is_file())

    def test_change_after_preflight_is_rejected(self):
        root, changes = install.plan_install(ROOT, self.project)
        relative = changes[0][0]
        path = self.project / relative
        path.parent.mkdir(parents=True)
        path.write_text("concurrent edit")
        with self.assertRaisesRegex(ValueError, "changed since preflight"):
            install.apply_install(root, changes)
        self.assertFalse((self.project / install.MANIFEST).exists())

    def test_path_traversal_is_rejected(self):
        for name in ("../outside", "/tmp/outside", "a/../../outside", "a\\b"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                install.target_path(self.project, name)

    def test_install_into_bundle_itself_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "separate"):
            install.plan_install(ROOT, ROOT)


if __name__ == "__main__":
    unittest.main()
