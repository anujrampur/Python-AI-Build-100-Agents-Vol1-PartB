SUPPORTED_TASKS = {"summarize", "plan", "explain"}


def process_task(message: str, task: str) -> str:
    """Return a deterministic demo response for a supported task."""
    if not isinstance(message, str):
        raise ValueError("Message must be a string.")
    if not isinstance(task, str):
        raise ValueError("Task must be a string.")

    message = message.strip()
    task = task.strip().lower()
    if not message:
        raise ValueError("Please enter a message.")

    if task == "summarize":
        return f"Summary request received: {message}"
    if task == "plan":
        return f"Planning request received: {message}. Next, break it into steps."
    if task == "explain":
        return f"Explanation request received: {message}. Add relevant context for a full explanation."
    raise ValueError("Unsupported task. Choose summarize, plan, or explain.")
