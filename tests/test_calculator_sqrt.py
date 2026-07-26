import pytest

from calculator import square_root


def test_square_root_positive():
    assert square_root(9) == 3


def test_square_root_zero():
    assert square_root(0) == 0


def test_square_root_negative_raises():
    with pytest.raises(ValueError, match="square root of negative"):
        square_root(-1)
