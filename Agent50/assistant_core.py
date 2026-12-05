import re
from safe_tools import safe_calculate
from storage import load_data, save_data, append_log, read_logs

RESTRICTED = ("delete", "send email", "purchase", "buy", "transfer", "refund")

def classify(text):
    if not isinstance(text, str):
        raise TypeError("Request must be a string.")
    low = text.strip().lower()
    if low.startswith("remember:") or low.startswith("note:"):
        return "note"
    if any(re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", low) for term in RESTRICTED):
        return "restricted"
    if "calculate" in low or re.search(r"\d+\s*[+*/-]\s*\d+", low):
        return "calculate"
    if re.search(r"(?<!\w)remember(?!\w)", low):
        return "note"
    if any(re.search(r"(?<!\w)" + word + r"(?!\w)", low) for word in ("checklist", "steps", "plan")):
        return "checklist"
    return "general"

def handle_request(text):
    if not isinstance(text, str):
        raise TypeError("Request must be a string.")
    text = text.strip()
    if not text:
        raise ValueError("Please enter a request.")
    intent = classify(text)
    if intent == "restricted":
        result = {"intent": intent, "status": "approval_required", "reply": "This request is restricted. Approval is required, but this demo will not execute the action."}
    elif intent == "calculate":
        expr = re.search(r"(-?\d+(?:\.\d+)?\s*(?:\*\*|[+*/-])\s*-?\d+(?:\.\d+)?(?:\s*\*\*\s*-?\d+)?)", text)
        if not expr:
            result = {"intent": intent, "status": "error", "reply": "Could not extract a simple arithmetic expression."}
        else:
            try:
                result = {"intent": intent, "status": "completed", "reply": f"Result: {safe_calculate(expr.group(1))}"}
            except Exception as exc:
                result = {"intent": intent, "status": "error", "reply": f"Calculation error: {exc}"}
    elif intent == "note":
        if text.lower().startswith(("remember:", "note:")):
            note = text.split(":", 1)[1].strip()
        else:
            note = re.sub(r"(?<!\w)remember(?!\w)", "", text, count=1, flags=re.IGNORECASE).strip()
        if not note:
            result = {"intent": intent, "status": "error", "reply": "Please provide note text after 'Remember:' or 'Note:'."}
        else:
            data = load_data(); data["notes"].append(note); save_data(data)
            result = {"intent": intent, "status": "completed", "reply": f"Note saved locally: {note}"}
    elif intent == "checklist":
        topic = re.sub(r"(?<!\w)(?:checklist|plan|steps)(?!\w)", "", text, flags=re.IGNORECASE).strip(" :,-")
        topic = re.sub(r"^(?:create|make|build)\s+(?:a\s+)?", "", topic, flags=re.IGNORECASE).strip()
        topic = re.sub(r"^(?:for|of|about)\s+", "", topic, flags=re.IGNORECASE).strip()
        items = [f"Clarify goal: {topic or 'your task'}", "Break work into manageable steps", "Complete the first step", "Review progress"]
        data = load_data(); data["checklists"].append({"topic": topic, "items": items}); save_data(data)
        result = {"intent": intent, "status": "completed", "reply": "Checklist created:\n- " + "\n- ".join(items), "items": items}
    else:
        result = {"intent": intent, "status": "completed", "reply": f"I received: {text}. Try asking me to plan, remember a note, or calculate."}
    append_log({"request": text, "intent": intent, "status": result["status"]})
    return result

def get_stats():
    logs = read_logs()
    return {"runs": len(logs), "completed": sum(1 for log in logs if log.get("status") == "completed"), "restricted": sum(1 for log in logs if log.get("status") == "approval_required"), "errors": sum(1 for log in logs if log.get("status") == "error")}
