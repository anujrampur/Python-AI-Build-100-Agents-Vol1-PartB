from dataclasses import dataclass

@dataclass
class Ticket:
    message: str
    category: str
    confidence: str

class TriageAgent:
    BILLING_KEYWORDS = ("billing", "charged", "charge", "payment", "invoice", "refund", "subscription", "price")
    TECH_KEYWORDS = ("error", "bug", "crash", "not working", "login", "install", "slow", "failed", "problem")

    def classify(self, message: str) -> Ticket:
        text = message.strip()
        if not text:
            raise ValueError("Customer message cannot be empty.")
        lowered = text.lower()
        billing_hits = sum(word in lowered for word in self.BILLING_KEYWORDS)
        tech_hits = sum(word in lowered for word in self.TECH_KEYWORDS)
        if billing_hits > tech_hits and billing_hits:
            category, confidence = "billing", "rule-based"
        elif tech_hits > billing_hits and tech_hits:
            category, confidence = "technical", "rule-based"
        else:
            category, confidence = "general", "rule-based / uncertain"
        return Ticket(text, category, confidence)

class BillingAgent:
    def respond(self, ticket: Ticket) -> str:
        return (
            "Billing Support\n"
            "Thanks for contacting us about a billing issue. Please check your receipt or invoice "
            "and compare it with your payment statement. If the issue remains, contact support "
            "through the official channel and include the transaction date and reference. "
            "Do not share full card numbers or passwords."
        )

class TechnicalAgent:
    def respond(self, ticket: Ticket) -> str:
        return (
            "Technical Support\n"
            "Thanks for reporting the technical issue. Please try restarting the app, checking for "
            "updates, and noting the exact error message and steps that caused the issue. "
            "Avoid sharing passwords or sensitive account data."
        )

class GeneralAgent:
    def respond(self, ticket: Ticket) -> str:
        return (
            "General Support\n"
            "Thanks for your message. We can help with your question. Please provide any non-sensitive "
            "details that clarify what you need, and we will direct it to the appropriate team."
        )

class SupportManager:
    def __init__(self):
        self.triage = TriageAgent()
        self.billing = BillingAgent()
        self.technical = TechnicalAgent()
        self.general = GeneralAgent()

    def route(self, ticket: Ticket) -> str:
        if ticket.category == "billing":
            return self.billing.respond(ticket)
        if ticket.category == "technical":
            return self.technical.respond(ticket)
        return self.general.respond(ticket)

    def handle(self, message: str):
        ticket = self.triage.classify(message)
        response = self.route(ticket)
        return ticket, response
