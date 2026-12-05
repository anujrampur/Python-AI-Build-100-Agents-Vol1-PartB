from dataclasses import dataclass

@dataclass
class Task:
    task_id: str
    role: str
    title: str
    instructions: str

class ManagerAgent:
    def create_tasks(self, goal: str) -> list[Task]:
        if not isinstance(goal, str):
            raise TypeError("Goal must be a string.")
        goal = goal.strip()
        if not goal:
            raise ValueError("Goal cannot be empty.")
        return [
            Task("T1", "research", "Research checklist", f"Identify information to verify for: {goal}"),
            Task("T2", "planning", "Action plan", f"Create practical milestones for: {goal}"),
            Task("T3", "writing", "Report outline", f"Prepare an organized outline for: {goal}"),
        ]

    def assign(self, tasks: list[Task], workers: dict[str, "WorkerAgent"]) -> dict[str, str]:
        assigned = {}
        seen_ids = set()
        for task in tasks:
            if not isinstance(task, Task):
                raise TypeError("Every task must be a Task instance.")
            if not isinstance(task.task_id, str) or not task.task_id.strip():
                raise ValueError("Task ID must be a non-empty string.")
            if task.task_id in seen_ids:
                raise ValueError(f"Duplicate task ID: {task.task_id}")
            seen_ids.add(task.task_id)
            if task.role not in workers:
                raise ValueError(f"No worker available for role: {task.role}")
            worker = workers[task.role]
            if worker.role != task.role:
                raise ValueError(f"Worker role mismatch for task {task.task_id}.")
            assigned[task.task_id] = worker.work(task)
        return assigned

    def assemble(self, goal: str, tasks: list[Task], results: dict[str, str]) -> str:
        sections = [f"# Manager–Worker Report: {goal}", "", "## Delegation Summary", ""]
        for task in tasks:
            sections += [f"### {task.task_id} — {task.title}", results.get(task.task_id, "[No result]"), ""]
        sections += ["## Manager's Next Step", "Review worker outputs, verify facts, and prioritize the actions before execution.", ""]
        return "\n".join(sections)

class WorkerAgent:
    def __init__(self, role: str):
        self.role = role
    def work(self, task: Task) -> str:
        if not isinstance(task, Task):
            raise TypeError("Worker expects a Task instance.")
        if task.role != self.role:
            raise ValueError(f"Worker '{self.role}' cannot handle role '{task.role}'.")
        goal = task.instructions.split(": ", 1)[-1]
        if self.role == "research":
            return (
                f"Research checklist for **{goal}**:\n"
                "- Identify official or primary sources.\n"
                "- Verify dates, requirements, costs, and constraints.\n"
                "- Record citations and unresolved questions."
            )
        if self.role == "planning":
            return (
                f"Action plan for **{goal}**:\n"
                "1. Define scope and success criteria.\n"
                "2. Assign owners and deadlines.\n"
                "3. Review dependencies and risks.\n"
                "4. Test, launch, and evaluate."
            )
        if self.role == "writing":
            return (
                f"Report outline for **{goal}**:\n"
                "- Purpose and audience\n"
                "- Background and requirements\n"
                "- Proposed approach\n"
                "- Timeline, risks, and next steps"
            )
        raise ValueError(f"Unsupported worker role: {self.role}")

class ManagerWorkerTeam:
    def __init__(self):
        self.manager = ManagerAgent()
        self.workers = {
            "research": WorkerAgent("research"),
            "planning": WorkerAgent("planning"),
            "writing": WorkerAgent("writing"),
        }
    def run(self, goal: str) -> tuple[list[Task], dict[str, str], str]:
        tasks = self.manager.create_tasks(goal)
        results = self.manager.assign(tasks, self.workers)
        report = self.manager.assemble(goal, tasks, results)
        return tasks, results, report
