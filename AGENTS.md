# Working on this bundle

This repository contains a generic Codex workflow, not application domain logic.
Do not add client names, internal URLs, credentials or project-specific procedures.

Author original instructions from the stated requirements. External workflow
repositories are research material, not text or code to transplant.

Validation:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Use standard-library Python 3.11+. Manual testing must target temporary directories,
not another real repository or the user's global Codex home. Keep installer paths
and model mappings covered by tests. Do not run foreign installation scripts.

Report runtime model tests separately from static checks. Do not infer that
custom agent registration works merely because its TOML parses. Publishing and
PR creation require the user's explicit authorization for that destination.
