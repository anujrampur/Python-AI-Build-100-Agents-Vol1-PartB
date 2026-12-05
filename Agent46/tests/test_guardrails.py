import unittest
from guardrails import GuardrailAgent, HumanApprovalAgent, SafeAgent

class Agent46Tests(unittest.TestCase):
    def test_empty_request_rejected(self):
        with self.assertRaises(ValueError):
            GuardrailAgent().assess(" ")

    def test_safe_text_request_allowed(self):
        d = GuardrailAgent().assess("Create a checklist for launch")
        self.assertTrue(d.allowed)
        self.assertFalse(d.approval_required)
        self.assertEqual(d.risk, "low")

    def test_delete_restricted(self):
        d = GuardrailAgent().assess("Delete project files")
        self.assertFalse(d.allowed)
        self.assertTrue(d.approval_required)
        self.assertEqual(d.risk, "high")

    def test_send_message_restricted(self):
        d = GuardrailAgent().assess("Send this email to the client")
        self.assertTrue(d.approval_required)
        self.assertFalse(d.allowed)

    def test_restricted_keyword_whole_word_matching(self):
        d = GuardrailAgent().assess("I am a buyer reviewing the catalog")
        self.assertEqual(d.action, "unknown intent")
        self.assertTrue(d.approval_required)

    def test_safe_keyword_whole_word_matching(self):
        d = GuardrailAgent().assess("Observe the planet")
        self.assertEqual(d.action, "unknown intent")
        self.assertTrue(d.approval_required)

    def test_non_string_request_rejected(self):
        with self.assertRaises(TypeError):
            GuardrailAgent().assess(None)

    def test_unknown_intent_requires_review(self):
        d = GuardrailAgent().assess("Open the blue dashboard")
        self.assertEqual(d.action, "unknown intent")
        self.assertTrue(d.approval_required)

    def test_approval_does_not_execute_restricted_action(self):
        d = GuardrailAgent().assess("Purchase this item")
        status = HumanApprovalAgent().approve(d, True)
        self.assertIn("does not execute", status)

    def test_safe_agent_pipeline(self):
        d, status = SafeAgent().handle("Summarize this note")
        self.assertTrue(d.allowed)
        self.assertIn("Allowed", status)

if __name__ == "__main__":
    unittest.main()
