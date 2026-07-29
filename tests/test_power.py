import pytest

from calculator.calculator import power


def test_power_exp_0():
    assert power(3, 0) == 1


def test_power_exp_1():
    assert power(3, 1) == 3


def test_power_exp_2():
    assert power(3, 2) == 9


def test_power_negative_exp_matches_python():
    assert power(2, -1) == 2 ** -1
