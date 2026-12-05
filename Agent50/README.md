# Agent 50 — Personal Super Assistant (Capstone)

A deterministic, local capstone that combines:
- Task classification and planning
- Safe allowlisted tools (notes, checklist, calculator)
- Human approval simulation for restricted actions
- Persistent local notes and run logs
- FastAPI endpoint (optional)
- Streamlit dashboard (optional)

## Requirements
Python 3.10+. Install dependencies:
```bash
pip install -r requirements.txt
```

## CLI examples
```bash
python main.py "Create a checklist for publishing my book"
python main.py "Remember: my next project is Agent 50"
python main.py "Calculate 125 * 8"
python main.py "Delete my notes"
python main.py stats
```

## Tests
From the Agent50 project folder, run:
```bash
python -m unittest discover -v
```

## Optional web interface
```bash
streamlit run dashboard.py
```

## Optional API
```bash
uvicorn api:app --reload
```
Docs: http://127.0.0.1:8000/docs

## Safety model
The assistant only performs allowlisted actions: append a local note, create a checklist, or calculate a basic arithmetic expression. It does not delete files, send email, make purchases, access the internet, or execute arbitrary code. Restricted intents are labelled as requiring approval, but this is only a simulation: no approval mechanism exists and the action remains blocked. The assistant does not provide a secure isolation boundary.

## Limitations
This is a deterministic demo, not an LLM. The intent parser is keyword-based and simplistic, so it can misclassify requests. Arithmetic is parsed safely with AST and supports only numeric constants and basic operators, with limits on expression length, exponent magnitude, and numeric result size. Persistent storage is local JSON.
