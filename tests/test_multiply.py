import pytest

from calculator import multiply


def test_multiply_4_3():
    assert multiply(4, 3) == 12
