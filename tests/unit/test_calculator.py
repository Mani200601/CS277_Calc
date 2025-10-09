# tests/unit/test_calculator.py

import pytest

# Import all the functions from your calculator.py file
from calculator import add, subtract, multiply, divide

class TestBasicOperations:
    """Test suite for basic arithmetic operations (add and subtract)."""

    def test_add_positive_numbers(self):
        """Test adding positive numbers."""
        assert add(2, 3) == 5
        assert add(100, 200) == 300

    def test_add_negative_numbers(self):
        """Test adding negative numbers."""
        assert add(-1, -1) == -2
        assert add(-5, 3) == -2

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        assert subtract(5, 2) == 3
        assert subtract(10, 5) == 5

    def test_subtract_negative_numbers(self):
        """Test subtracting negative numbers."""
        assert subtract(-1, -1) == 0
        assert subtract(-5, -3) == -2
        assert subtract(5, -3) == 8


class TestMultiplyDivide:
    """Test multiplication and division operations."""

    # FIX: All methods below are now indented to belong to the class.
    # FIX: The code inside each method is also indented.

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        assert multiply(3, 4) == 12
        assert multiply(7, 8) == 56

    def test_multiply_by_zero(self):
        """Test multiplying by zero."""
        assert multiply(5, 0) == 0
        assert multiply(0, 10) == 0

    def test_multiply_negative_numbers(self):
        """Test multiplying negative numbers."""
        assert multiply(-2, 3) == -6
        assert multiply(-4, -5) == 20

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        assert divide(10, 2) == 5
        assert divide(15, 3) == 5

    def test_divide_negative_numbers(self):
        """Test dividing negative numbers."""
        assert divide(-10, 2) == -5
        assert divide(-12, -3) == 4