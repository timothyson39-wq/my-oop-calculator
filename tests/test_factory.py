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

@pytest.mark.parametrize("name,values,options,expected", [
    ("square", (3,), {}, 9),
    ("sqrt", (9,), {}, 3),
    ("power", (3,), {}, 9),
    ("power", (3,), {"exponent": "4"}, 81),
    ("sum", (2, 3, 4), {}, 9),
])
def test_flexible_inputs(name, values, options, expected):
    assert CalculationFactory.create(name, *values, **options).get_result() == expected


@pytest.mark.parametrize("name,values", [("add", (2,)), ("square", (2, 3)), ("sum", ())])
def test_operand_count(name, values):
    with pytest.raises(ValueError, match="operand count"):
        CalculationFactory.create(name, *values)


def test_unsupported_option():
    with pytest.raises(ValueError, match="Unsupported"):
        CalculationFactory.create("add", 2, 3, exponent=2)


def test_negative_root_fails_during_execution():
    calculation = CalculationFactory.create("sqrt", -9)
    with pytest.raises(ValueError):
        calculation.get_result()
