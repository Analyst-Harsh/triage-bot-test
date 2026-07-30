import pytest

from calculator import percentage


def test_percentage_basic():
    assert percentage(50, 10) == 5


def test_percentage_fractional():
    assert percentage(200, 12.5) == 25
