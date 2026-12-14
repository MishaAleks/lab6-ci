import pytest

from src.calculator import add, div, mul


def test_add():
    assert add(2, 3) == 5


def test_div():
    assert div(10, 2) == 5


def test_div_zero():
    with pytest.raises(ValueError):
        div(1, 0)


def test_mul():
    assert mul(4, 5) == 20


@pytest.mark.parametrize("a, b, expected", [(0, 7, 0), (-2, 3, -6), (1.5, 2, 3.0)])
def test_mul_edge_cases(a, b, expected):
    assert mul(a, b) == expected
