from pathlib import Path
import re

def infer_project_type(goal: str) -> str:
    g = goal.lower()
    # Avoid obvious finance-related false positives (e.g., "student loan calculator").
    if "student loan" in g:
        return "general"
    if any(word in g for word in ("student", "school", "attendance", "school management")):
        return "school_app"
    if any(word in g for word in ("website", "blog", "web app", "web application")):
        return "web_app"
    if any(word in g for word in ("data", "analysis", "dashboard", "analytics")):
        return "data_project"
    return "general"

def build_plan(goal: str) -> list[dict]:
    goal = goal.strip()
    if not goal:
        raise ValueError("Goal cannot be empty.")
    kind = infer_project_type(goal)
    templates = {
        "school_app": [
            ("Clarify requirements and user roles", "high", []),
            ("Design the database schema and data model", "high", [1]),
            ("Create project structure and development environment", "high", [1]),
            ("Implement student records and validation", "high", [2, 3]),
            ("Implement attendance workflow", "medium", [4]),
            ("Build user interface for core workflows", "medium", [4, 5]),
            ("Add reporting and export features", "medium", [5, 6]),
            ("Write tests and verify edge cases", "high", [4, 5, 6, 7]),
            ("Document setup, usage, and backups", "low", [8]),
        ],
        "web_app": [
            ("Define audience, goals, and page requirements", "high", []),
            ("Choose stack and create project structure", "high", [1]),
            ("Build layout and navigation", "high", [2]),
            ("Implement core content or features", "high", [3]),
            ("Add accessibility and responsive behavior", "medium", [3, 4]),
            ("Test on target browsers and devices", "high", [4, 5]),
            ("Deploy and document maintenance", "medium", [6]),
        ],
        "data_project": [
            ("Define the question and success criteria", "high", []),
            ("Collect and inspect data sources", "high", [1]),
            ("Clean data and validate assumptions", "high", [2]),
            ("Perform analysis and build visualizations", "medium", [3]),
            ("Check findings and limitations", "high", [4]),
            ("Present results and reproducible steps", "medium", [5]),
        ],
        "general": [
            ("Clarify goal, audience, and success criteria", "high", []),
            ("Break scope into milestones", "high", [1]),
            ("Identify tools, resources, and risks", "medium", [1, 2]),
            ("Complete the first milestone", "high", [2, 3]),
            ("Review progress and adjust the plan", "medium", [4]),
            ("Test, finalize, and document the result", "high", [4, 5]),
        ],
    }
    raw = templates[kind]
    tasks = []
    for i, (title, priority, deps) in enumerate(raw, 1):
        tasks.append({"id": i, "title": title, "priority": priority, "depends_on": deps})
    return tasks

def render_markdown(goal: str, tasks: list[dict]) -> str:
    lines = [f"# Project Plan: {goal}", "", "## Task Checklist", ""]
    for task in tasks:
        deps = ", ".join(f"T{d:02d}" for d in task["depends_on"]) or "None"
        lines.append(f"- [ ] **T{task['id']:02d}** {task['title']}  ")
        lines.append(f"  - Priority: {task['priority'].upper()} | Depends on: {deps}")
    lines += ["", "## Suggested execution order", "", "Complete tasks in ID order, but revisit dependencies if scope changes.", ""]
    return "\n".join(lines)

def save_plan(markdown: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")
