import pytest

from calculator.factory import CalculationFactory
from calculator.session import CalculatorSession


def test_calculate_records_only_successes_and_clear_is_local():
    session = CalculatorSession()
    other = CalculatorSession()
    first = CalculationFactory.create("add", 2, 3)
    broken = CalculationFactory.create("divide", 1, 0)

    assert session.calculate(first) == 5
    with pytest.raises(ZeroDivisionError):
        session.calculate(broken)
    session.get_history().clear()
    assert session.get_history() == [(first, 5)]
    assert other.get_history() == []
    other.calculate(first)
    session.clear()
    assert session.get_history() == []
    assert other.get_history() == [(first, 5)]
