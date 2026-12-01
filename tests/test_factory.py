import pytest

from calculator.factory import CalculationFactory


def test_factory_selects_and_normalizes_operation():
    calculation = CalculationFactory.create(" ADD ", "2", "3")
    assert calculation.get_result() == 5


def test_factory_defers_zero_division():
    calculation = CalculationFactory.create("divide", 1, 0)
    with pytest.raises(ZeroDivisionError):
        calculation.get_result()


def test_factory_rejects_unknown_operation():
    with pytest.raises(ValueError, match="Unknown operation: missing"):
        CalculationFactory.create("missing", 2, 3)
