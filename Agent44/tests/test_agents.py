import unittest
from agents import Argument, DebateAgent, JudgeAgent, DebateTeam


class Agent44Tests(unittest.TestCase):
    def test_agent_rejects_blank_topic_or_position(self):
        for topic, position in (("", "Position"), ("Topic", ""), ("  ", "Position"), ("Topic", "   ")):
            with self.subTest(topic=topic, position=position), self.assertRaises(ValueError):
                DebateAgent("A").argue(topic, position)


    def test_agent_rejects_non_string_input(self):
        with self.assertRaises(ValueError):
            DebateAgent("A").argue(None, "Position")

    def test_invalid_side_rejected(self):
        with self.assertRaises(ValueError):
            DebateAgent("C")

    def test_side_a_generates_topic_specific_points(self):
        a = DebateAgent("a").argue("AI tutors in schools", "Support the proposal")
        self.assertEqual(len(a.points), 3)
        self.assertIn("benefit", a.points[0].lower())
        self.assertTrue(all("AI tutors in schools" in p for p in a.points))
    def test_side_b_generates_topic_specific_points(self):
        b = DebateAgent("B").argue("AI tutors in schools", "Oppose the proposal")
        self.assertEqual(len(b.points), 3)
        self.assertIn("concern", b.points[0].lower())
        self.assertTrue(all("AI tutors in schools" in p for p in b.points))
    def test_judge_score_and_label(self):
        a = DebateAgent("A").argue("Topic", "Yes")
        b = DebateAgent("B").argue("Topic", "No")
        result = JudgeAgent().evaluate(a, b)
        self.assertEqual(result["score"], 75)
        self.assertEqual(result["label"], "needs-more-evidence")
        self.assertIn("checklist coverage only", result["synthesis"])
    def test_judge_rejects_wrong_argument_order(self):
        a = DebateAgent("A").argue("Topic", "For")
        with self.assertRaises(ValueError):
            JudgeAgent().evaluate(a, a)
    def test_judge_rejects_non_argument_objects(self):
        with self.assertRaises(TypeError):
            JudgeAgent().evaluate("not an argument", "also not")
    def test_team_pipeline(self):
        a, b, verdict = DebateTeam().run("AI in classrooms", "Use AI", "Limit AI")
        self.assertIn("Side A", a.text)
        self.assertIn("Side B", b.text)
        self.assertTrue(verdict["label"])
        self.assertIn("AI in classrooms", a.points[0])
        self.assertIn("AI in classrooms", b.points[0])

if __name__ == "__main__":
    unittest.main()
