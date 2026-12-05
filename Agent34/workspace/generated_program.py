def calculate(a, b, operation):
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
