import pytest

from calculator.calculation import Calculation
from calculator.operations import Operations


@pytest.mark.parametrize("operation,a,b,expected", [
    (Operations.add, 10, 5, 15),
    (Operations.add, -10, 5, -5),
    (Operations.add, 0, 0, 0),
    (Operations.add, 0.1, 0.2, 0.3),
    (Operations.subtract, 20, 7, 13),
    (Operations.subtract, 5, 10, -5),
    (Operations.subtract, 1.5, 0.25, 1.25),
    (Operations.subtract, -10, -5, -5),
    (Operations.subtract, 0, 0, 0),
    (Operations.multiply, 3, 4, 12),
    (Operations.divide, 7, 2, 3.5),
])
def test_arithmetic(operation, a, b, expected):
    assert Calculation((a, b), operation).get_result() == pytest.approx(expected)


def test_construction_defers_operation():
    calls = []

    def record(a, b):
        calls.append((a, b))
        return a + b

    calculation = Calculation(("2", "3"), record)
    other = Calculation((7, 1), Operations.subtract)
    assert calls == []
    assert other.get_result() == 6
    assert calculation.get_result() == 5
    assert calls == [(2.0, 3.0)]


def test_division_fails_during_execution():
    calculation = Calculation((1, 0), Operations.divide)
    with pytest.raises(ZeroDivisionError):
        calculation.get_result()


@pytest.mark.parametrize("value", ["NaN", "inf", None, "word", 10 ** 400])
def test_invalid_operand(value):
    with pytest.raises(ValueError, match="finite"):
        Calculation((value, 1), Operations.add)


def test_nonfinite_result():
    with pytest.raises(ValueError, match="range"):
        Calculation((1e308, 1e308), Operations.multiply).get_result()
