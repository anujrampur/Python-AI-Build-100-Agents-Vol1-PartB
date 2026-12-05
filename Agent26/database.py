"""Database schema discovery and restricted query execution."""
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "data" / "school.db"


def get_schema(db_path: Path = DB_PATH) -> str:
    with sqlite3.connect(db_path) as conn:
        table_rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
        descriptions = []
        for (table_name,) in table_rows:
            # Table names come from sqlite_master, not user input.
            cols = conn.execute(f'PRAGMA table_info("{table_name}")').fetchall()
            descriptions.append(f"Table {table_name}: " + ", ".join(c[1] for c in cols))
    return "\n".join(descriptions)



# Allow only read-oriented SQLite actions. This is enforced by SQLite, not solely by prompt text.
_ALLOWED_ACTIONS = {
    sqlite3.SQLITE_SELECT,
    sqlite3.SQLITE_READ,
    sqlite3.SQLITE_FUNCTION,
}



def execute_readonly(sql: str, db_path: Path = DB_PATH, row_limit: int = 100):
    sql = sql.strip()
    if not sql:
        raise ValueError("SQL query is empty.")
    if sql.endswith(";"):
        sql = sql[:-1].rstrip()
    if ";" in sql:
        raise ValueError("Only one SQL statement is allowed.")
    if not sql.upper().startswith(("SELECT", "WITH")):
        raise ValueError("Only SELECT queries are allowed.")

    uri = db_path.resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.execute("PRAGMA query_only = ON")

    def authorize(action, arg1, arg2, database, trigger):
        return sqlite3.SQLITE_OK if action in _ALLOWED_ACTIONS else sqlite3.SQLITE_DENY



    conn.set_authorizer(authorize)
    try:
        cursor = conn.execute(sql)
        rows = cursor.fetchmany(row_limit + 1)
        columns = [item[0] for item in cursor.description] if cursor.description else []
        truncated = len(rows) > row_limit
        return {"columns": columns, "rows": rows[:row_limit], "truncated": truncated}
    finally:
        conn.close()
