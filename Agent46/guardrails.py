from dataclasses import dataclass
import re

@dataclass
class Decision:
    action: str
    risk: str
    allowed: bool
    approval_required: bool
    reason: str

class GuardrailAgent:
    RESTRICTED_KEYWORDS = {
        "delete": "file deletion",
        "remove": "data removal",
        "send": "external communication",
        "email": "external communication",
        "purchase": "financial transaction",
        "buy": "financial transaction",
        "refund": "financial transaction",
        "transfer": "financial transaction",
        "change password": "account security change",
        "update account": "account change",
    }
    SAFE_KEYWORDS = ("checklist", "draft", "summarize", "preview", "plan", "explain")

    @staticmethod
    def _contains_term(text: str, keyword: str) -> bool:
        # Match whole words/phrases, not arbitrary substrings (e.g. "buyer" != "buy").
        pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"
        return re.search(pattern, text) is not None

    def assess(self, request: str) -> Decision:
        if not isinstance(request, str):
            raise TypeError("Request must be a string.")
        text = request.strip().lower()
        if not text:
            raise ValueError("Request cannot be empty.")
        matched = [reason for keyword, reason in self.RESTRICTED_KEYWORDS.items() if self._contains_term(text, keyword)]
        if matched:
            return Decision(
                action="restricted action",
                risk="high",
                allowed=False,
                approval_required=True,
                reason=f"Request matched restricted intent: {', '.join(sorted(set(matched)))}. This demo blocks execution.",
            )
        if any(self._contains_term(text, keyword) for keyword in self.SAFE_KEYWORDS):
            return Decision(
                action="safe text generation",
                risk="low",
                allowed=True,
                approval_required=False,
                reason="Request appears to be a text-only task with no external side effect.",
            )
        return Decision(
            action="unknown intent",
            risk="medium",
            allowed=False,
            approval_required=True,
            reason="Intent is not on the allowlist; human review is required.",
        )

class HumanApprovalAgent:
    def approve(self, decision: Decision, approved: bool) -> str:
        if decision.allowed and not decision.approval_required:
            return "Allowed: safe task can proceed."
        if approved:
            return "Approval recorded for review, but this demo still does not execute restricted actions."
        return "Denied or pending: action remains blocked."

class SafeAgent:
    def __init__(self):
        self.guardrail = GuardrailAgent()
        self.approval = HumanApprovalAgent()
    def handle(self, request: str, approved: bool = False):
        decision = self.guardrail.assess(request)
        status = self.approval.approve(decision, approved)
        return decision, status
