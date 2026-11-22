#!/usr/bin/env python3
"""Validate this bundle without installing it or executing its payload."""

import ast
from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"ai-workflow", "ai-research", "ai-plan", "ai-implement", "ai-verify", "ai-review", "ai-pr"}
MODELS = {
    "ai-researcher": "gpt-6.1-sol",
    "ai-builder": "gpt-6.1-sol",
    "ai-critical-builder": "gpt-6-astra",
    "ai-reviewer": "gpt-6-astra",
    "ai-ui-reviewer": "gpt-6.1-sol",
    "ai-security-reviewer": "gpt-6-astra",
}


def validate(root):
    errors = []
    skills = list((root / "skills").glob("*/SKILL.md"))
    if {path.parent.name for path in skills} != SKILLS:
        errors.append("Skill inventory does not match the seven documented skills")
    for path in skills:
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\n---\n" not in text[4:]:
            errors.append(f"{path}: missing YAML frontmatter")
            continue
        header = text.split("---\n", 2)[1]
        fields = {}
        for line in header.strip().splitlines():
            key, separator, value = line.partition(": ")
            if not separator or key in fields:
                errors.append(f"{path}: expected unique, flat YAML metadata")
            fields[key] = value
        if fields.get("name") != path.parent.name:
            errors.append(f"{path}: name must match directory")
        if not fields.get("description", "").strip():
            errors.append(f"{path}: missing description")
        if len(text.splitlines()) > 150:
            errors.append(f"{path}: move conditional detail into references")
    profiles = list((root / "agents").glob("*.toml"))
    if {path.stem for path in profiles} != set(MODELS):
        errors.append("Agent inventory does not match the documented roles")
    for path in profiles:
        try:
            profile = tomllib.loads(path.read_text(encoding="utf-8"))
            if profile.get("name") != path.stem:
                errors.append(f"{path}: agent name does not match filename")
            if profile.get("model") != MODELS.get(path.stem):
                errors.append(f"{path}: unexpected model; update routing and tests intentionally")
            if profile.get("model_reasoning_effort") != "high":
                errors.append(f"{path}: expected explicit high reasoning effort")
            for key in ("description", "developer_instructions"):
                if not isinstance(profile.get(key), str) or not profile[key].strip():
                    errors.append(f"{path}: missing {key}")
            allowed = {"name", "description", "model", "model_reasoning_effort", "developer_instructions"}
            if set(profile) - allowed:
                errors.append(f"{path}: unexpected settings; profiles must not override permissions/MCP")
        except (ValueError, OSError) as error:
            errors.append(f"{path}: {error}")
    for path in root.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for destination in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" in destination or destination.startswith("#"):
                continue
            target = (path.parent / destination.split("#", 1)[0]).resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                errors.append(f"{path}: broken or escaping local link: {destination}")
    for path in list((root / "scripts").glob("*.py")) + list((root / "skills").rglob("*.py")):
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as error:
            errors.append(str(error))
    return errors


if __name__ == "__main__":
    problems = validate(ROOT)
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"Bundle validation: {'FAIL' if problems else 'PASS'}")
    raise SystemExit(bool(problems))
