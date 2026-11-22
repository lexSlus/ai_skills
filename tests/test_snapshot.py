import importlib.util
import os
from pathlib import Path
import shlex
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bundle_snapshot", ROOT / "skills/ai-verify/scripts/snapshot.py")
snapshot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(snapshot)


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.repo = Path(self.temporary.name)
        self.git("-c", "init.templateDir=", "init", "--initial-branch=main")
        (self.repo / "source.txt").write_text("initial\n")
        (self.repo / ".gitignore").write_text("ignored/\n")
        self.git("add", "source.txt", ".gitignore")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false", "commit", "-m", "initial")

    def git(self, *args, input=None):
        result = subprocess.run(
            ["git", "-c", f"core.hooksPath={os.devnull}", "-c", "core.fsmonitor=false",
             "-C", str(self.repo), *args],
            capture_output=True, check=True, env=snapshot.git_environment(), input=input,
        )
        return result.stdout

    def fingerprint(self):
        return snapshot.snapshot(self.repo)["source_sha256"]

    def test_repeat_is_stable(self):
        self.assertEqual(self.fingerprint(), self.fingerprint())

    def test_uncommitted_change_is_detected(self):
        before = self.fingerprint()
        (self.repo / "source.txt").write_text("modified\n")
        self.assertNotEqual(before, self.fingerprint())

    def test_index_only_change_invalidates_snapshot(self):
        before = self.fingerprint()
        contents = (self.repo / "source.txt").read_bytes()
        blob = self.git("hash-object", "-w", "--stdin", input=b"unreviewed index content\n").decode().strip()
        self.git("update-index", "--cacheinfo", f"100644,{blob},source.txt")
        self.assertEqual((self.repo / "source.txt").read_bytes(), contents)
        self.assertNotEqual(before, self.fingerprint())

    def test_untracked_binary_is_detected(self):
        before = self.fingerprint()
        (self.repo / "new.bin").write_bytes(b"\x00\xff")
        self.assertNotEqual(before, self.fingerprint())

    def test_deletion_is_detected(self):
        before = self.fingerprint()
        (self.repo / "source.txt").unlink()
        self.assertNotEqual(before, self.fingerprint())

    def test_ignored_artifacts_are_excluded(self):
        before = self.fingerprint()
        (self.repo / "ignored").mkdir()
        (self.repo / "ignored/log.txt").write_text("log")
        self.assertEqual(before, self.fingerprint())

    def test_executable_bit_is_detected(self):
        before = self.fingerprint()
        (self.repo / "source.txt").chmod(0o755)
        self.assertNotEqual(before, self.fingerprint())

    def test_symlink_hashes_link_not_external_content(self):
        outside = self.repo.parent / (self.repo.name + "-outside")
        self.addCleanup(lambda: outside.unlink(missing_ok=True))
        outside.write_text("first")
        (self.repo / "link").symlink_to(outside)
        before = self.fingerprint()
        outside.write_text("second")
        self.assertEqual(before, self.fingerprint())

    def test_submodule_is_explicitly_rejected(self):
        head = self.git("rev-parse", "HEAD").decode().strip()
        self.git("update-index", "--add", "--cacheinfo", f"160000,{head},vendor")
        with self.assertRaisesRegex(ValueError, "Submodules"):
            self.fingerprint()

    def test_nested_symlink_parent_is_rejected(self):
        directory = self.repo / "nested"
        directory.mkdir()
        (directory / "file.txt").write_text("safe")
        self.git("add", "nested/file.txt")
        (directory / "file.txt").unlink()
        directory.rmdir()
        directory.symlink_to(self.repo.parent, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlink parent"):
            self.fingerprint()

    def test_empty_repository_is_not_reported_verified(self):
        with tempfile.TemporaryDirectory() as empty:
            self.git("-c", "init.templateDir=", "init", empty)
            with self.assertRaises(ValueError):
                snapshot.snapshot(Path(empty))

    def test_snapshot_does_not_execute_fsmonitor(self):
        marker = self.repo / "fsmonitor-executed"
        hook = self.repo / "fsmonitor-hook"
        hook.write_text(f"#!/bin/sh\nprintf triggered >> {shlex.quote(str(marker))}\n")
        hook.chmod(0o755)
        self.git("config", "core.fsmonitor", str(hook))
        self.fingerprint()
        self.assertFalse(marker.exists())

    def test_snapshot_ignores_repository_environment(self):
        expected = self.fingerprint()
        with patch.dict(os.environ, {
            "GIT_DIR": str(self.repo / "nonexistent-git-dir"),
            "GIT_WORK_TREE": str(self.repo.parent),
            "GIT_INDEX_FILE": str(self.repo / "nonexistent-index"),
        }):
            self.assertEqual(self.fingerprint(), expected)

    def test_fixture_cannot_write_inherited_repository_or_run_hooks(self):
        before_head = self.git("rev-parse", "HEAD")
        (self.repo / "source.txt").write_text("user edit\n")
        marker = self.repo / "hook-executed"
        hooks = self.repo / "hooks"
        hooks.mkdir()
        hook = hooks / "pre-commit"
        hook.write_text(f"#!/bin/sh\nprintf triggered >> {shlex.quote(str(marker))}\nexit 1\n")
        hook.chmod(0o755)
        config = self.repo / "global-config"
        config.write_text(f'[core]\n    hooksPath = "{hooks}"\n')
        with patch.dict(os.environ, {
            "GIT_DIR": str(self.repo / ".git"),
            "GIT_WORK_TREE": str(self.repo),
            "GIT_INDEX_FILE": str(self.repo / ".git/index"),
            "GIT_CONFIG_GLOBAL": str(config),
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "core.hooksPath",
            "GIT_CONFIG_VALUE_0": str(hooks),
            "GIT_TEMPLATE_DIR": str(hooks),
        }):
            result = unittest.TestResult()
            SnapshotTests("test_repeat_is_stable").run(result)
        self.assertTrue(result.wasSuccessful(), result.errors + result.failures)
        self.assertEqual(self.git("rev-parse", "HEAD"), before_head)
        self.assertEqual((self.repo / "source.txt").read_text(), "user edit\n")
        self.assertFalse(marker.exists())

    def test_repository_name_with_trailing_space(self):
        original = self.repo
        self.repo = original / "repository with trailing space "
        self.repo.mkdir()
        self.git("-c", "init.templateDir=", "init", "--initial-branch=main")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "--allow-empty", "-m", "initial")
        self.assertEqual(snapshot.snapshot(self.repo)["file_count"], 0)


if __name__ == "__main__":
    unittest.main()
