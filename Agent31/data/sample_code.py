def average(numbers):
    return sum(numbers) / len(numbers)

def get_user(name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return query

def load_config():
    password = "admin123"
    return password
