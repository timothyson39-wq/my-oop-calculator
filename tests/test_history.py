import pytest

from calculator.calculation import Calculation
from calculator.history import History
from calculator.operations import Operations


def test_history_keeps_saved_results_and_returns_a_copy():
    history = History()
    other = History()
    first = Calculation((2, 3), Operations.add)
    second = Calculation((8, 1), Operations.subtract)
    history.add(first, 5)
    history.add(second, 7)
    history.get_history().clear()
    assert history.get_history() == [(first, 5), (second, 7)]
    assert other.get_history() == []


def test_history_does_not_recalculate_when_recording():
    def fail(a, b):
        pytest.fail("History executed the stored operation")

    history = History()
    calculation = Calculation((1, 2), fail)
    history.add(calculation, 3)
    assert history.get_history() == [(calculation, 3)]


def test_remove_preserves_order_and_rejects_invalid_indexes():
    history = History()
    first = Calculation((2, 3), Operations.add)
    second = Calculation((8, 1), Operations.subtract)
    history.add(first, 5)
    history.add(second, 7)
    for index in (-1, 2):
        with pytest.raises(IndexError):
            history.remove(index)
        assert history.get_history() == [(first, 5), (second, 7)]
    assert history.remove(0) == (first, 5)
    assert history.get_history() == [(second, 7)]


def test_reject_non_calculation():
    history = History()
    with pytest.raises(TypeError):
        history.add("invalid", 0)
    assert history.get_history() == []
