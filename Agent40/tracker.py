from pathlib import Path
import json

STATUSES = {"pending", "in_progress", "completed", "blocked"}

class GoalTracker:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.goals = self._load()

    def _load(self):
        if not self.db_path.exists():
            return []
        try:
            data = json.loads(self.db_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError("Goals file contains invalid JSON.") from exc
        if not isinstance(data, list):
            raise ValueError("Goals file must contain a JSON list.")
        seen_ids = set()
        for index, goal in enumerate(data, 1):
            if not isinstance(goal, dict):
                raise ValueError(f"Goal entry {index} must be a JSON object.")
            goal_id = goal.get("id")
            if not isinstance(goal_id, int) or isinstance(goal_id, bool) or goal_id < 1:
                raise ValueError(f"Goal entry {index} must have a positive integer id.")
            if goal_id in seen_ids:
                raise ValueError(f"Duplicate goal id: {goal_id}.")
            seen_ids.add(goal_id)
            if not isinstance(goal.get("title"), str) or not goal["title"].strip():
                raise ValueError(f"Goal #{goal_id} must have a non-empty title.")
            milestones = goal.get("milestones")
            if not isinstance(milestones, list) or not milestones:
                raise ValueError(f"Goal #{goal_id} must contain a non-empty milestones list.")
            for milestone_index, milestone in enumerate(milestones, 1):
                if not isinstance(milestone, dict):
                    raise ValueError(f"Goal #{goal_id}, milestone {milestone_index} must be an object.")
                if not isinstance(milestone.get("title"), str) or not milestone["title"].strip():
                    raise ValueError(f"Goal #{goal_id}, milestone {milestone_index} must have a title.")
                if milestone.get("status") not in STATUSES:
                    raise ValueError(f"Goal #{goal_id}, milestone {milestone_index} has an invalid status.")
                if not isinstance(milestone.get("note", ""), str):
                    raise ValueError(f"Goal #{goal_id}, milestone {milestone_index} note must be text.")
        return data

    def save(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.db_path.write_text(json.dumps(self.goals, indent=2, ensure_ascii=False), encoding="utf-8")

    def add_goal(self, title: str, milestones: list[str]) -> dict:
        if not isinstance(title, str):
            raise ValueError("Goal title must be text.")
        if not isinstance(milestones, list):
            raise ValueError("Milestones must be provided as a list of text values.")
        if any(not isinstance(m, str) for m in milestones):
            raise ValueError("Each milestone must be text.")
        title = title.strip()
        milestones = [m.strip() for m in milestones if m.strip()]
        if not title:
            raise ValueError("Goal title cannot be empty.")
        if not milestones:
            raise ValueError("At least one milestone is required.")
        next_id = max((g["id"] for g in self.goals), default=0) + 1
        goal = {"id": next_id, "title": title, "milestones": [
            {"title": m, "status": "pending", "note": ""} for m in milestones
        ]}
        self.goals.append(goal)
        self.save()
        return goal

    def update_milestone(self, goal_id: int, milestone_index: int, status: str, note: str = ""):
        if status not in STATUSES:
            raise ValueError(f"Invalid status. Choose: {', '.join(sorted(STATUSES))}")
        if not isinstance(note, str):
            raise ValueError("Milestone note must be text.")
        goal = self.get_goal(goal_id)
        if milestone_index < 1 or milestone_index > len(goal["milestones"]):
            raise ValueError("Milestone number out of range.")
        milestone = goal["milestones"][milestone_index - 1]
        milestone["status"] = status
        milestone["note"] = note.strip()
        self.save()
        return milestone

    def get_goal(self, goal_id: int) -> dict:
        for goal in self.goals:
            if goal["id"] == goal_id:
                return goal
        raise ValueError(f"Goal ID {goal_id} not found.")

    @staticmethod
    def progress(goal: dict) -> int:
        milestones = goal["milestones"]
        if not milestones:
            return 0
        done = sum(1 for m in milestones if m["status"] == "completed")
        return round(done * 100 / len(milestones))

    def list_report(self) -> str:
        if not self.goals:
            return "No goals tracked yet."
        lines = ["GOAL TRACKER", "=" * 12]
        for goal in self.goals:
            lines.append(f"#{goal['id']} {goal['title']} — {self.progress(goal)}% complete")
        return "\n".join(lines)

    def show_report(self, goal_id: int) -> str:
        goal = self.get_goal(goal_id)
        lines = [f"GOAL #{goal['id']}: {goal['title']}", f"Progress: {self.progress(goal)}%", ""]
        for i, m in enumerate(goal["milestones"], 1):
            lines.append(f"{i}. [{m['status'].upper()}] {m['title']}")
            if m["note"]:
                lines.append(f"   Note: {m['note']}")
        return "\n".join(lines)
