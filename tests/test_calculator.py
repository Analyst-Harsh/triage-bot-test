import pytest

from calculator import (
    add,
    divide,
    factorial,
    is_even,
    subtract,
)


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_is_even():
    assert is_even(4) is True
    assert is_even(5) is False


def test_factorial_zero():
    assert factorial(0) == 1


def test_factorial_negative_raises():
    with pytest.raises(ValueError, match=r"factorial is not defined for negative numbers"):
        factorial(-1)
