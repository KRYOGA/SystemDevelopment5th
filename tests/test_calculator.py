"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    # Added to verify that both range endpoints are accepted.
    def test_add_range_endpoints(self):
        """Both ends of the input range are valid."""
        calc = Calculator()

        result = calc.add(-1_000_000, 1_000_000)

        assert result == 0

    # Added to catch a missing upper bound check on the second argument.
    def test_add_second_input_above_upper_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.add(-1, 1_000_001)

    def test_add_above_upper_limit(self):
        """Reject an input above the upper limit."""
        # Arrange
        calc = Calculator()
        a = 1_000_001
        b = 0

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_add_below_lower_limit(self):
        """Reject an input below the lower limit."""
        # Arrange
        calc = Calculator()
        a = -1_000_001
        b = 0

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    # Added to catch a missing upper bound check on the first argument.
    def test_subtract_first_input_above_upper_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.subtract(1_000_001, 1)

    # Added to catch a missing lower bound check on the second argument.
    def test_subtract_second_input_below_lower_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.subtract(-1, -1_000_001)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    # Added to catch a missing lower bound check on the first argument.
    def test_multiply_first_input_below_lower_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.multiply(-1_000_001, 0)

    # Added to catch a missing upper bound check on the second argument.
    def test_multiply_second_input_above_upper_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.multiply(0, 1_000_001)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 2
        expected = 2.5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    # Added to catch a missing upper bound check on the first argument.
    def test_divide_first_input_above_upper_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.divide(1_000_001, 2)

    # Added to catch a missing lower bound check on the second argument.
    def test_divide_second_input_below_lower_limit(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.divide(1, -1_000_001)

    def test_divide_by_zero(self):
        """Reject a zero denominator."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0

        # Act & Assert
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(a, b)
