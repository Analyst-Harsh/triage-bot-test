import pytest

from calculator import (
    add,
    average,
    divide,
    factorial,
    is_even,
    multiply,
    power,
    square_root,
    subtract,
)


@pytest.mark.parametrize(
    "func,args,name",
    [
        (add, (2, "3"), "b"),
        (subtract, (5, "3"), "b"),
        (multiply, (2, "3"), "b"),
        (divide, (10, "2"), "b"),
        (power, (2, "3"), "exp"),
        (is_even, ("4",), "n"),
        (factorial, ("4",), "n"),
        (square_root, ("9",), "n"),
    ],
)
def test_non_numeric_input_has_clear_error_message(func, args, name):
    with pytest.raises(TypeError) as excinfo:
        func(*args)
    assert excinfo.value.args[0] == f"{name} must be a number, got str"


def test_average_non_numeric_has_clear_error_message():
    with pytest.raises(TypeError) as excinfo:
        average([1, "2"])
    assert excinfo.value.args[0] == "numbers[1] must be a number, got str"


def test_bool_edge_case_rejected_or_accepted_explicitly():
    # bool is a subclass of int; this project currently treats it as numeric.
    # If the implementation changes, this test should be updated accordingly.
    assert add(True, 2) == 3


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
