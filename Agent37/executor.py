from pathlib import Path
import re

SUPPORTED = ("create a project readme", "write a checklist")

def plan_from_goal(goal: str) -> list[dict]:
    text = goal.lower()
    tasks = []
    if "readme" in text:
        tasks.append({"id": 1, "action": "create_readme", "description": "Create a project README"})
    if "checklist" in text:
        tasks.append({"id": len(tasks) + 1, "action": "write_checklist", "description": "Write a checklist"})
    if not tasks:
        raise ValueError("No supported tasks detected. Try including 'README' or 'checklist'.")
    return tasks

def execute_task(task: dict, workspace: Path) -> dict:
    try:
        workspace.mkdir(parents=True, exist_ok=True)
        if task["action"] == "create_readme":
            target = workspace / "README.md"
            if target.exists():
                return {**task, "status": "failed", "error": f"Refusing to overwrite existing file: {target}"}
            target.write_text("# Project Workspace\n\nCreated by Plan-and-Execute Agent.\n", encoding="utf-8")
            return {**task, "status": "completed", "result": str(target)}
        elif task["action"] == "write_checklist":
            target = workspace / "checklist.md"
            if target.exists():
                return {**task, "status": "failed", "error": f"Refusing to overwrite existing file: {target}"}
            target.write_text("# Checklist\n\n- [ ] Review project requirements\n- [ ] Complete first milestone\n- [ ] Run tests\n", encoding="utf-8")
            return {**task, "status": "completed", "result": str(target)}
        return {**task, "status": "failed", "error": "Action not allowlisted."}
    except OSError as exc:
        return {**task, "status": "failed", "error": str(exc)}

def run_plan(goal: str, workspace: Path, dry_run: bool = False) -> list[dict]:
    plan = plan_from_goal(goal)
    results = []
    for task in plan:
        if dry_run:
            results.append({**task, "status": "preview"})
        else:
            results.append(execute_task(task, workspace))
    return results

def render_results(results: list[dict]) -> str:
    lines = ["PLAN-AND-EXECUTE AGENT REPORT", "=" * 30]
    for task in results:
        lines.append(f"Task {task['id']}: {task['description']} — {task['status'].upper()}")
        if "result" in task:
            lines.append(f"  Output: {task['result']}")
        if "error" in task:
            lines.append(f"  Error: {task['error']}")
    return "\n".join(lines) + "\n"
