#!/usr/bin/env python3
"""Read-only source fingerprint. Ignored files and external state are not covered."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys


def git_environment():
    # An explicit --repo must not be redirected by the caller's Git environment.
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    environment.update({
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_TERMINAL_PROMPT": "0",
    })
    return environment


def git(repo, *args):
    result = subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "-c", f"core.hooksPath={os.devnull}",
         "-C", str(repo), *args], capture_output=True,
        env=git_environment(), check=False,
    )
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip())
    return result.stdout


def snapshot(repo):
    root = Path(os.fsdecode(git(repo, "rev-parse", "--show-toplevel").removesuffix(b"\n"))).resolve()
    head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    index = git(root, "ls-files", "--stage", "-z")
    staged = index.split(b"\0")
    for record in filter(None, staged):
        mode, _, stage = record.split(b"\t", 1)[0].split()
        if mode == b"160000":
            raise ValueError("Submodules are not covered; verify them separately")
        if stage != b"0":
            raise ValueError("Unresolved index conflicts")
    names = git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
    entries = []
    for raw in sorted(set(filter(None, names.split(b"\0")))):
        name = os.fsdecode(raw)
        path = root / name
        for parent in path.parents:
            if parent == root:
                break
            if parent.is_symlink():
                raise ValueError(f"Refusing symlink parent: {name}")
        try:
            before = path.lstat()
        except FileNotFoundError:
            entries.append([name, "missing"])
            continue
        if stat.S_ISLNK(before.st_mode):
            entries.append([name, "symlink", os.readlink(path)])
        elif stat.S_ISREG(before.st_mode):
            checksum = hashlib.sha256()
            with path.open("rb") as handle:
                for block in iter(lambda: handle.read(1024 * 1024), b""):
                    checksum.update(block)
            after = path.lstat()
            if (before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode) != (
                after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode
            ):
                raise ValueError(f"File changed while hashing: {name}")
            entries.append([name, "file", before.st_mode & 0o111, checksum.hexdigest()])
        else:
            raise ValueError(f"Not a regular file or symlink: {name}")
    if git(root, "rev-parse", "HEAD").decode().strip() != head:
        raise ValueError("HEAD changed while hashing")
    if git(root, "ls-files", "--stage", "-z") != index:
        raise ValueError("Index changed while hashing")
    if git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z") != names:
        raise ValueError("File inventory changed while hashing")
    index_sha256 = hashlib.sha256(index).hexdigest()
    encoded = json.dumps({"head": head, "index_sha256": index_sha256, "files": entries},
                         ensure_ascii=True, sort_keys=True).encode()
    return {"head": head, "source_sha256": hashlib.sha256(encoded).hexdigest(),
            "index_sha256": index_sha256, "file_count": len(entries)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(snapshot(args.repo), sort_keys=True))
        return 0
    except (OSError, ValueError) as error:
        print(f"snapshot: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
