"""Entry point for Agent 26."""
from create_database import create_database

if __name__ == "__main__":
    create_database()
    from sql_agent import run_question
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
