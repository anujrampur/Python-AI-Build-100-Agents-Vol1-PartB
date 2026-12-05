import unittest
from agents import TriageAgent, SupportManager, BillingAgent, TechnicalAgent, GeneralAgent, Ticket

class Agent45Tests(unittest.TestCase):
    def test_empty_message_rejected(self):
        with self.assertRaises(ValueError):
            TriageAgent().classify(" ")

    def test_billing_classification(self):
        ticket = TriageAgent().classify("I was charged twice on my subscription")
        self.assertEqual(ticket.category, "billing")

    def test_technical_classification(self):
        ticket = TriageAgent().classify("The app crashes and gives an error")
        self.assertEqual(ticket.category, "technical")

    def test_general_fallback(self):
        ticket = TriageAgent().classify("What are your service hours?")
        self.assertEqual(ticket.category, "general")

    def test_specialist_responses_exist(self):
        ticket = Ticket("Test issue", "billing", "rule-based")
        self.assertIn("Billing Support", BillingAgent().respond(ticket))
        self.assertIn("Technical Support", TechnicalAgent().respond(ticket))
        self.assertIn("General Support", GeneralAgent().respond(ticket))

    def test_manager_routes_billing(self):
        ticket, response = SupportManager().handle("Please check my invoice payment")
        self.assertEqual(ticket.category, "billing")
        self.assertIn("Billing Support", response)

    def test_manager_routes_technical(self):
        ticket, response = SupportManager().handle("The app is not working")
        self.assertEqual(ticket.category, "technical")
        self.assertIn("Technical Support", response)

    def test_manager_routes_general(self):
        ticket, response = SupportManager().handle("How can I learn about the service?")
        self.assertEqual(ticket.category, "general")
        self.assertIn("General Support", response)

if __name__ == "__main__":
    unittest.main()
