# calculator.py

def add(a, b):
    """This function adds two numbers and returns the result."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return a + b

def subtract(a, b):
    """This function subtracts the second number from the first and returns the result."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b  # <-- Correctly indented

def divide(a, b):
    """Divide a by b"""
    return a / b  # <-- Correctly indented