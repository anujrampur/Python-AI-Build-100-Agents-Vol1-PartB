def run_agent(task: str, text: str) -> str:
    task = task.strip().lower()
    text = text.strip()
    if task == "summarize":
        return f"Summary request received: {text}"
    if task == "plan":
        return f"Planning request received: {text}. Break it into actionable steps."
    if task == "explain":
        return f"Explanation request received: {text}. Provide context and examples."
    if task == "fail":
        raise RuntimeError("Intentional sample failure for monitoring demonstration.")
    raise ValueError("Unknown task. Use summarize, plan, explain, or fail.")
