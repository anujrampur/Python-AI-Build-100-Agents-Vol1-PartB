"""Offline tests for Agent 26 database safety and sample data."""
import unittest
from create_database import create_database
from database import get_schema, execute_readonly



class Agent26Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db_path = create_database()



    def test_schema_discovery(self):
        schema = get_schema()
        self.assertIn("students", schema)
        self.assertIn("marks", schema)
        self.assertIn("classes", schema)



    def test_top_math_score(self):
        result = execute_readonly("SELECT student_name, marks FROM students JOIN marks USING(student_id) WHERE subject='Mathematics' ORDER BY marks DESC LIMIT 1")
        self.assertEqual(result["rows"][0], ("Rohan", 95))



    def test_average_by_class(self):
        result = execute_readonly("SELECT c.class_name, AVG(m.marks) FROM classes c JOIN students s USING(class_id) JOIN marks m USING(student_id) WHERE m.subject='Mathematics' GROUP BY c.class_name ORDER BY c.class_id")
        self.assertEqual([round(row[1], 1) for row in result["rows"]], [88.5, 81.5, 93.0])



    def test_reject_multiple_statements(self):
        with self.assertRaises(ValueError):
            execute_readonly("SELECT 1; DROP TABLE students")



    def test_reject_delete(self):
        with self.assertRaises(ValueError):
            execute_readonly("DELETE FROM students")



    def test_cte_read_query_allowed(self):
        result = execute_readonly("WITH x AS (SELECT 42 AS answer) SELECT answer FROM x")
        self.assertEqual(result["rows"], [(42,)])



if __name__ == "__main__":
    unittest.main()
