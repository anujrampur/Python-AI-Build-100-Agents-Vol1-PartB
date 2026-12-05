"""Create a small fictional school database for Agent 26."""
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "data" / "school.db"


def create_database() -> Path:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.executescript("""
        DROP TABLE IF EXISTS marks;
        DROP TABLE IF EXISTS students;
        DROP TABLE IF EXISTS classes;

        CREATE TABLE classes (
            class_id INTEGER PRIMARY KEY,
            class_name TEXT NOT NULL
        );
        CREATE TABLE students (
            student_id INTEGER PRIMARY KEY,
            student_name TEXT NOT NULL,
            class_id INTEGER NOT NULL REFERENCES classes(class_id)
        );
        CREATE TABLE marks (
            mark_id INTEGER PRIMARY KEY,
            student_id INTEGER NOT NULL REFERENCES students(student_id),
            subject TEXT NOT NULL,
            marks INTEGER NOT NULL CHECK (marks BETWEEN 0 AND 100)
        );

        INSERT INTO classes VALUES (1, 'Class 6'), (2, 'Class 7'), (3, 'Class 8');
        INSERT INTO students VALUES
            (1, 'Aarav', 1), (2, 'Meera', 1),
            (3, 'Kabir', 2), (4, 'Sana', 2),
            (5, 'Rohan', 3), (6, 'Priya', 3);
        INSERT INTO marks VALUES
            (1, 1, 'Mathematics', 85), (2, 1, 'Science', 78),
            (3, 2, 'Mathematics', 92), (4, 2, 'Science', 88),
            (5, 3, 'Mathematics', 74), (6, 3, 'Science', 81),
            (7, 4, 'Mathematics', 89), (8, 4, 'Science', 90),
            (9, 5, 'Mathematics', 95), (10, 5, 'Science', 93),
            (11, 6, 'Mathematics', 91), (12, 6, 'Science', 96);
        """)
    return DB_PATH



if __name__ == "__main__":
    print(f"Database created: {create_database()}")
