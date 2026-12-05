import tempfile
import unittest
from pathlib import Path
from tracker import GoalTracker

class GoalTrackerTests(unittest.TestCase):
    def test_add_goal_and_auto_id(self):
        with tempfile.TemporaryDirectory() as td:
            tracker = GoalTracker(Path(td) / "goals.json")
            goal = tracker.add_goal("Learn Python", ["Basics", "Projects"])
            self.assertEqual(goal["id"], 1)
            self.assertEqual(tracker.add_goal("Learn Git", ["Practice"])["id"], 2)

    def test_empty_goal_or_milestones_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            tracker = GoalTracker(Path(td) / "goals.json")
            with self.assertRaises(ValueError): tracker.add_goal("", ["one"])
            with self.assertRaises(ValueError): tracker.add_goal("Goal", [])

    def test_update_status_and_note_persist(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "goals.json"
            tracker = GoalTracker(db)
            tracker.add_goal("Goal", ["step"])
            tracker.update_milestone(1, 1, "blocked", "Waiting for review")
            loaded = GoalTracker(db)
            m = loaded.get_goal(1)["milestones"][0]
            self.assertEqual(m["status"], "blocked")
            self.assertEqual(m["note"], "Waiting for review")

    def test_invalid_status_and_index_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            tracker = GoalTracker(Path(td) / "goals.json")
            tracker.add_goal("Goal", ["step"])
            with self.assertRaises(ValueError): tracker.update_milestone(1, 1, "done")
            with self.assertRaises(ValueError): tracker.update_milestone(1, 2, "completed")

    def test_progress_completed_only(self):
        with tempfile.TemporaryDirectory() as td:
            tracker = GoalTracker(Path(td) / "goals.json")
            goal = tracker.add_goal("Goal", ["a", "b", "c", "d"])
            tracker.update_milestone(1, 1, "completed")
            tracker.update_milestone(1, 2, "in_progress")
            tracker.update_milestone(1, 3, "blocked")
            self.assertEqual(tracker.progress(goal), 25)

    def test_show_and_list_reports(self):
        with tempfile.TemporaryDirectory() as td:
            tracker = GoalTracker(Path(td) / "goals.json")
            tracker.add_goal("Goal A", ["First"])
            self.assertIn("Goal A", tracker.list_report())
            self.assertIn("PENDING", tracker.show_report(1))

    def test_corrupt_json_detected(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "goals.json"
            db.write_text("{bad", encoding="utf-8")
            with self.assertRaises(ValueError): GoalTracker(db)

    def test_invalid_milestone_input_type_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            tracker = GoalTracker(Path(td) / "goals.json")
            with self.assertRaises(ValueError):
                tracker.add_goal("Goal", "not a list")
            with self.assertRaises(ValueError):
                tracker.add_goal("Goal", ["step", 123])
            with self.assertRaises(ValueError):
                tracker.add_goal(123, ["step"])

    def test_malformed_goal_structure_rejected(self):
        cases = [
            [{"id": 1, "title": "Goal", "milestones": [{"title": "Step", "status": "unknown", "note": ""}]}],
            [{"id": 1, "title": "Goal", "milestones": [{"title": "Step", "status": "pending", "note": 4}]}],
            [{"id": 1, "title": "Goal", "milestones": []}],
            [{"id": 1, "title": "Goal", "milestones": [{"title": "", "status": "pending", "note": ""}]}],
            [{"id": 1, "title": "Goal", "milestones": [{"title": "Step", "status": "pending", "note": ""}]},
             {"id": 1, "title": "Duplicate", "milestones": [{"title": "Step", "status": "pending", "note": ""}]}],
        ]
        with tempfile.TemporaryDirectory() as td:
            for index, data in enumerate(cases):
                db = Path(td) / f"malformed_{index}.json"
                db.write_text(__import__("json").dumps(data), encoding="utf-8")
                with self.assertRaises(ValueError):
                    GoalTracker(db)

    def test_progress_rounding_and_zero_milestones(self):
        goal = {"milestones": [{"status": "completed"}, {"status": "pending"}, {"status": "pending"}]}
        self.assertEqual(GoalTracker.progress(goal), 33)
        self.assertEqual(GoalTracker.progress({"milestones": []}), 0)

if __name__ == "__main__":
    unittest.main()
