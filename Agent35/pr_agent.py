from pathlib import Path
import subprocess

def run_git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=repo, text=True, capture_output=True, check=False
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "Git command failed")
    return result.stdout

def summarize_changes(repo: Path, staged: bool = False) -> dict:
    diff_args = ["diff", "--cached"] if staged else ["diff"]
    diff = run_git(repo, *diff_args)
    files_args = ["diff", "--cached", "--name-only"] if staged else ["diff", "--name-only"]
    changed_files = [line.strip() for line in run_git(repo, *files_args).splitlines() if line.strip()]
    if not diff.strip():
        return {"diff": "", "changed_files": [], "summary": "No changes detected.", "commit_message": "", "pr_description": ""}
    added = sum(1 for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++"))
    removed = sum(1 for line in diff.splitlines() if line.startswith("-") and not line.startswith("---"))
    file_names = ", ".join(Path(f).name for f in changed_files[:5])
    summary = f"Changed {len(changed_files)} file(s): {file_names}. Diff contains {added} added and {removed} removed line(s)."
    commit_message = "Update code and documentation" if added + removed else "Update project"
    pr_description = (
        "## Summary\n\n"
        f"- Changed files: {len(changed_files)}\n"
        f"- Files: {', '.join(changed_files) if changed_files else 'None'}\n"
        f"- Lines added: {added}\n"
        f"- Lines removed: {removed}\n\n"
        "## Testing\n\n- [ ] Tests run\n- [ ] Changes reviewed\n"
    )
    return {"diff": diff, "changed_files": changed_files, "summary": summary, "commit_message": commit_message, "pr_description": pr_description}

def write_report(result: dict, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "commit_suggestion.txt").write_text(result["commit_message"] + "\n", encoding="utf-8")
    (output_dir / "pr_description.md").write_text(result["pr_description"], encoding="utf-8")
    (output_dir / "change_summary.txt").write_text(result["summary"] + "\n", encoding="utf-8")
