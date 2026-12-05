from pathlib import Path
import subprocess
import sys

TEMPLATES = {
    "calculator": '''def calculate(a, b, operation):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError("Unknown operation")

if __name__ == "__main__":
    print("10 + 5 =", calculate(10, 5, "add"))
    print("10 - 5 =", calculate(10, 5, "subtract"))
    print("10 * 5 =", calculate(10, 5, "multiply"))
    print("10 / 5 =", calculate(10, 5, "divide"))
''' 
}

def generate_code(template_name: str) -> str:
    if template_name not in TEMPLATES:
        raise ValueError(f"Unsupported template: {template_name}")
    return TEMPLATES[template_name]

def save_code(code: str, workspace: Path) -> Path:
    workspace.mkdir(parents=True, exist_ok=True)
    path = workspace / "generated_program.py"
    path.write_text(code, encoding="utf-8")
    return path

def run_code(path: Path, timeout_seconds: int = 15) -> dict:
    """Run trusted generated code in a subprocess. This is not a security sandbox."""
    if isinstance(timeout_seconds, bool) or not isinstance(timeout_seconds, (int, float)) or timeout_seconds <= 0:
        raise ValueError("timeout_seconds must be a positive number")

    script_path = Path(path).resolve()
    if not script_path.is_file():
        return {
            "returncode": 1,
            "stdout": "",
            "stderr": f"Script not found: {script_path}",
            "timed_out": False,
        }

    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            cwd=script_path.parent,
        )
        return {
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as exc:
        def as_text(value):
            if value is None:
                return ""
            if isinstance(value, bytes):
                return value.decode("utf-8", errors="replace")
            return value

        return {
            "returncode": None,
            "stdout": as_text(exc.stdout),
            "stderr": as_text(exc.stderr),
            "timed_out": True,
        }
