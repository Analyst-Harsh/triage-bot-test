import pytest

from calculator.calculator import average


def test_average_four_numbers():
    assert average([2, 4, 6, 8]) == 5.0


def test_average_single_element():
    assert average([5]) == 5.0


def test_average_empty_list_raises():
    with pytest.raises(ZeroDivisionError):
        average([])
