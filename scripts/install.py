#!/usr/bin/env python3
"""Install the local bundle into one project; dry run unless --apply is given."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ".codex/ai-workflow-install.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def payload(source):
    files = {}
    for folder, destination in (("skills", ".agents/skills"), ("agents", ".codex/agents")):
        base = source / folder
        if base.is_symlink() or not base.is_dir():
            raise ValueError(f"Invalid bundle directory: {base}")
        for path in sorted(base.rglob("*")):
            if path.is_symlink():
                raise ValueError(f"Bundle contains a symlink: {path}")
            if "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            if path.is_file():
                if path.suffix not in {".md", ".py", ".toml", ".yaml"}:
                    raise ValueError(f"Unexpected bundle file: {path}")
                relative = path.relative_to(base).as_posix()
                files[f"{destination}/{relative}"] = path.read_bytes()
            elif not path.is_dir():
                raise ValueError(f"Not a regular bundle entry: {path}")
    if not files or not any(key.endswith("/SKILL.md") for key in files):
        raise ValueError("Bundle contains no skills")
    return files


def target_path(root, relative):
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts or "\\" in relative or not rel.parts:
        raise ValueError(f"Unsafe destination: {relative}")
    current = root
    for index, part in enumerate(rel.parts):
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Refusing symlink destination: {current}")
        if current.exists():
            wanted_directory = index < len(rel.parts) - 1
            if wanted_directory and not current.is_dir():
                raise ValueError(f"Destination parent is not a directory: {current}")
            if not wanted_directory and not current.is_file():
                raise ValueError(f"Destination is not a regular file: {current}")
    return current


def read_existing(path):
    return path.read_bytes() if path.exists() else None


def load_manifest(path):
    if not path.exists():
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        if value["schema_version"] != 1 or not isinstance(value["files"], dict):
            raise ValueError("Unsupported manifest schema")
        for key, checksum in value["files"].items():
            if not isinstance(key, str) or not isinstance(checksum, str):
                raise ValueError("Invalid manifest entry")
            if not re.fullmatch(r"[0-9a-f]{64}", checksum):
                raise ValueError("Invalid manifest checksum")
        return value
    except (KeyError, TypeError, ValueError, UnicodeError) as error:
        raise ValueError(f"Invalid existing manifest: {path}: {error}") from error


def plan_install(source, project, update=False, adopt_existing=False):
    source = source.resolve()
    root = project.resolve(strict=True)
    if not root.is_dir() or root == source or source.is_relative_to(root) or root.is_relative_to(source):
        raise ValueError("Choose a separate existing project directory")
    files = payload(source)
    manifest_path = target_path(root, MANIFEST)
    old = load_manifest(manifest_path)
    if update and old is None:
        raise ValueError("--update requires an existing installation manifest")
    old_files = old["files"] if old else {}
    retired = set(old_files) - set(files)
    if retired:
        raise ValueError(f"Previously installed paths were removed upstream; review manually: {sorted(retired)}")
    changes = []
    conflicts = []
    unmanaged = []
    for relative, data in sorted(files.items()):
        path = target_path(root, relative)
        existing = read_existing(path)
        if existing == data:
            if relative in old_files:
                action = "unchanged"
            elif adopt_existing:
                action = "adopt"
            else:
                unmanaged.append(relative)
                continue
        elif existing is None:
            action = "create"
        elif update and relative in old_files and digest(existing) == old_files[relative]:
            action = "update"
        else:
            conflicts.append(relative)
            continue
        changes.append((relative, data, existing, action))
    if conflicts:
        raise ValueError("Conflicting files; nothing installed: " + ", ".join(conflicts))
    if unmanaged:
        raise ValueError("Unmanaged identical files; review ownership before using --adopt-existing: "
                         + ", ".join(unmanaged))
    manifest = {
        "schema_version": 1,
        "bundle_version": (source / "VERSION").read_text(encoding="utf-8").strip(),
        "files": {path: digest(data) for path, data in sorted(files.items())},
    }
    encoded = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    previous = read_existing(manifest_path)
    action = "unchanged" if encoded == previous else ("create" if previous is None else "update")
    changes.append((MANIFEST, encoded, previous, action))
    return root, changes


def apply_install(root, changes):
    # Check every expected file again before writing any payload.
    for relative, _, previous, _ in changes:
        if read_existing(target_path(root, relative)) != previous:
            raise ValueError(f"Destination changed since preflight: {relative}")
    for relative, data, previous, action in changes:
        if action in {"unchanged", "adopt"}:
            continue
        path = target_path(root, relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        path = target_path(root, relative)
        if previous is None:
            with path.open("xb") as handle:
                handle.write(data)
        else:
            if read_existing(path) != previous:
                raise ValueError(f"Destination changed during installation: {relative}")
            temporary = None
            try:
                with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
                    temporary = Path(handle.name)
                    handle.write(data)
                target_path(root, relative)
                os.replace(temporary, path)
            finally:
                if temporary is not None and temporary.exists():
                    temporary.unlink()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--apply", action="store_true", help="Write the previewed bundle files")
    parser.add_argument("--update", action="store_true", help="Replace only unmodified managed files")
    parser.add_argument("--adopt-existing", action="store_true",
                        help="Explicitly take ownership of byte-identical unmanaged bundle files")
    args = parser.parse_args(argv)
    try:
        root, changes = plan_install(ROOT, args.project, args.update, args.adopt_existing)
        for relative, _, _, action in changes:
            print(f"{action:9} {relative}")
        if args.apply:
            apply_install(root, changes)
            print(f"Installed into {root}; existing settings and project guidance preserved.")
        else:
            print("Dry run only. Review the bundle, then repeat with --apply.")
        return 0
    except (OSError, ValueError) as error:
        print(f"install: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
