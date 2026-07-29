import pytest

from calculator.calculator import square_root


def test_square_root_square_root_of_9():
    assert square_root(9) == 3.0
