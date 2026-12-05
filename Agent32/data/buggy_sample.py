def greet(name):
    if name is None:
        name = ""
    return "Hello, " + name.strip()

def average(values):
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
