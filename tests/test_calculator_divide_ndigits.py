import pytest

from calculator import divide


def test_divide_ndigits_none_unchanged_tail():
    # Python's float repr shows the typical tail; ensure we preserve existing behavior when ndigits is not provided.
    assert divide(10, 3) == 10 / 3


def test_divide_ndigits_rounding():
    assert divide(10, 3, ndigits=2) == 3.33


def test_divide_ndigits_zero():
    assert divide(10, 3, ndigits=0) == round(10 / 3, 0)


def test_divide_ndigits_negative():
    assert divide(10, 3, ndigits=-1) == round(10 / 3, -1)


def test_divide_by_zero_unchanged():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0, ndigits=2)
