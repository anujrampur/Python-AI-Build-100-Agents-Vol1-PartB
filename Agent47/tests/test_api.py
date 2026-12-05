import unittest
from fastapi.testclient import TestClient
from app import app


class AgentApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_root_status(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "running")

    def test_health(self):
        self.assertEqual(self.client.get("/health").json(), {"status": "healthy"})

    def test_agent_success(self):
        response = self.client.post("/agent", json={"message": "Hello agent", "task": "summarize"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "task": "summarize",
            "reply": "Summary request received: Hello agent",
            "status": "completed",
        })

    def test_task_normalized_in_response(self):
        response = self.client.post("/agent", json={"message": "Hello", "task": " SUMMARIZE "})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["task"], "summarize")

    def test_blank_message_returns_400(self):
        response = self.client.post("/agent", json={"message": "   ", "task": "summarize"})
        self.assertEqual(response.status_code, 400)

    def test_unsupported_task_returns_400(self):
        response = self.client.post("/agent", json={"message": "Hi", "task": "other"})
        self.assertEqual(response.status_code, 400)

    def test_missing_fields_returns_422(self):
        response = self.client.post("/agent", json={"message": "Hi"})
        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
