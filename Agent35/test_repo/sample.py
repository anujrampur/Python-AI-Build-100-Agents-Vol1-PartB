def greet(name):
    if not name or not name.strip():
        raise ValueError("Name cannot be empty")
    return f"Hello, {name.strip()}!"

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
