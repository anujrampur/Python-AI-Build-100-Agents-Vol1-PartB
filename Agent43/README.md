# Agent 43 — Manager–Worker Team

A deterministic multi-agent task distribution demo. The Manager breaks a goal into task cards and assigns them to Workers by category. Workers only execute fixed template actions: create a report section, write a checklist, or produce a summary stub. The Manager assembles their outputs.


## Requirements
Python 3.10+; no third-party packages.

## Run
```bash
python main.py --goal "Plan a school website launch" --output team_report.md
```
Preview without writing the report:
```bash
python main.py --goal "Plan a school website launch" --dry-run
```

## Worker roles
- Research Worker: creates a research checklist (does not search the web).
- Planning Worker: creates a launch-plan checklist.
- Writing Worker: drafts a short report outline.

## Safety and limitations
This is a deterministic template-based demonstration, not autonomous AI agents. It does not search the web, run shell commands, or execute arbitrary code. When run normally, it writes the report to the selected output path, overwriting an existing file at that path. Choose a path you own and avoid pointing it at important files. `--dry-run` prints the report without creating the output file.
