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


class TestMultiplyDivideWithValidation:
    """Test suite for multiplication and division, including input validation."""

    # Note: We can add tests for correct multiplication/division if needed,
    # but here we focus on the validation tests from your errors.

    def test_multiply_input_validation(self):
        """Test that multiply rejects non-numeric inputs."""
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            multiply("5", 3)
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            multiply(5, "3")

    def test_divide_input_validation(self):
        """Test that divide rejects non-numeric inputs."""
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            divide(10, "2")
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            divide("10", 2)

    def test_divide_by_zero(self):
        """Test that divide correctly raises an error when dividing by zero."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)