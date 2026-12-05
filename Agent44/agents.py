from dataclasses import dataclass


@dataclass
class Argument:
    side: str
    position: str
    points: list[str]
    text: str


class DebateAgent:
    def __init__(self, side: str):
        side = str(side).strip().upper()
        if side not in {"A", "B"}:
            raise ValueError("Side must be 'A' or 'B'.")
        self.side = side

    def argue(self, topic: str, position: str) -> Argument:
        if not isinstance(topic, str) or not isinstance(position, str):
            raise ValueError("Topic and position must be strings.")
        topic, position = topic.strip(), position.strip()
        if not topic or not position:
            raise ValueError("Topic and position must be provided.")
        if self.side == "A":
            points = [
                f"Potential benefit: {position} may help address {topic}.",
                f"Implementation of this position on {topic} could create opportunities if goals and safeguards are defined.",
                f"A pilot with measurable outcomes related to {topic} could test the proposal before wider adoption.",
            ]
        else:
            points = [
                f"Potential concern: {position} may create risks related to {topic}.",
                f"Costs, unintended effects, and practical limitations of this position on {topic} should be examined.",
                f"Alternatives and safeguards related to {topic} may be needed before accepting the proposal.",
            ]
        text = f"## Side {self.side}: {position}\n\n" + "\n".join(f"- {p}" for p in points)
        return Argument(self.side, position, points, text)


class JudgeAgent:
    CHECKS = {
        "Argument has at least 3 points": lambda a: len(a.points) >= 3,
        "Mentions potential benefit or opportunity": lambda a: any("benefit" in p.lower() or "opportunit" in p.lower() for p in a.points),
        "Mentions concern, risk, or limitation": lambda a: any(any(w in p.lower() for w in ("concern", "risk", "limitation", "cost")) for p in a.points),
        "Includes a test or evidence-oriented suggestion": lambda a: any(any(w in p.lower() for w in ("pilot", "measurable", "examined")) for p in a.points),
    }

    def evaluate(self, arg_a: Argument, arg_b: Argument) -> dict:
        if not isinstance(arg_a, Argument) or not isinstance(arg_b, Argument):
            raise TypeError("Judge requires two Argument objects.")
        if arg_a.side != "A" or arg_b.side != "B":
            raise ValueError("Judge expects Side A followed by Side B arguments.")
        results_a = {name: bool(check(arg_a)) for name, check in self.CHECKS.items()}
        results_b = {name: bool(check(arg_b)) for name, check in self.CHECKS.items()}
        total = len(results_a) + len(results_b)
        passed = sum(results_a.values()) + sum(results_b.values())
        score = round(100 * passed / total) if total else 0
        if score >= 80:
            label = "balanced"
        elif score >= 50:
            label = "needs-more-evidence"
        else:
            label = "one-sided"
        synthesis = (
            "Both positions identify potential trade-offs. Compare their claims against reliable sources, "
            "context, costs, and measurable outcomes before making a decision. The score and label reflect "
            "checklist coverage only, not factual accuracy or actual balance between the positions."
        )
        return {"checks_a": results_a, "checks_b": results_b, "score": score, "label": label, "synthesis": synthesis}


class DebateTeam:
    def __init__(self):
        self.agent_a = DebateAgent("A")
        self.agent_b = DebateAgent("B")
        self.judge = JudgeAgent()



    def run(self, topic: str, position_a: str, position_b: str):
        a = self.agent_a.argue(topic, position_a)
        b = self.agent_b.argue(topic, position_b)
        verdict = self.judge.evaluate(a, b)
        return a, b, verdict
