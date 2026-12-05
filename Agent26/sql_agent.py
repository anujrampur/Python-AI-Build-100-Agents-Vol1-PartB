"""Natural-language SQL agent. Requires an API key for live SQL generation."""
import os
import re
from dotenv import load_dotenv
from openai import OpenAI
from database import DB_PATH, get_schema, execute_readonly

load_dotenv()


def clean_sql(text: str) -> str:
    text = text.strip()
    # Remove a surrounding Markdown code fence, if the model accidentally returns one.
    text = re.sub(r"^```(?:sql)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def generate_sql(question: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL")
    if not api_key or api_key.startswith("replace_"):
        raise RuntimeError("Set OPENAI_API_KEY in your .env file first.")
    if not model or model.startswith("replace_"):
        raise RuntimeError("Set OPENAI_MODEL to a model available to your API account in .env.")

    client = OpenAI(api_key=api_key)
    schema = get_schema()
    prompt = f"""You convert natural-language questions into SQLite SQL.
Database schema:\n{schema}
Rules: Return exactly one read-only SELECT statement (WITH...SELECT is okay).
Never use modifying statements, multiple statements, PRAGMA, ATTACH, or schema changes.
Use only tables and columns in the schema. Limit output to at most 100 rows.
Return SQL only, without explanation or Markdown.
Question: {question}"""
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "Generate safe read-only SQLite queries only."},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )
    return clean_sql(response.choices[0].message.content or "")


def run_question(question: str):
    sql = generate_sql(question)
    print("\nGenerated SQL:\n", sql)
    result = execute_readonly(sql)
    print("\nResults:")
    if not result["rows"]:
        print("(No rows returned.)")
    else:
        print(" | ".join(result["columns"]))
        for row in result["rows"]:
            print(" | ".join(str(value) for value in row))
    if result["truncated"]:
        print(f"\nOnly the first {len(result['rows'])} rows are shown.")
    return result


if __name__ == "__main__":
    from create_database import create_database
    create_database()
    print("SQL Agent ready. Type 'exit' to quit.")
    while True:
        question = input("\nAsk a database question: ").strip()
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not question:
            print("Please enter a question.")
            continue
        try:
            run_question(question)
        except Exception as exc:
            print(f"Agent error: {exc}")
