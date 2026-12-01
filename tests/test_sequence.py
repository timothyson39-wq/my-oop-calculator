from calculator.factory import CalculationFactory
from calculator.sequence import execute_requests, execute_sequence
from calculator.session import CalculatorSession


def test_sequence_continues_after_failure_and_saves_only_successes():
    session = CalculatorSession()
    first = CalculationFactory.create("add", 2, 3)
    failed = CalculationFactory.create("divide", 1, 0)
    last = CalculationFactory.create("power", 3, exponent=4)

    assert execute_sequence(session, [first, failed, last]) == (
        [5, 81], ["float division by zero"],
    )
    assert session.get_history() == [(first, 5), (last, 81)]


def test_request_sequence_handles_preparation_and_execution_failures():
    session = CalculatorSession()
    requests = [
        ("square", (), {}),
        ("mean", (4, 8), {}),
        ("divide", (1, 0), {}),
        ("power", (3,), {"exponent": 4}),
    ]
    results, errors = execute_requests(session, requests)
    assert results == [6, 81]
    assert errors == ["Invalid operand count for square.", "float division by zero"]
    assert [result for _, result in session.get_history()] == results


def test_empty_sequence_leaves_history_untouched():
    session = CalculatorSession()
    calculation = CalculationFactory.create("add", 2, 3)
    session.calculate(calculation)
    assert execute_sequence(session, []) == ([], [])
    assert session.get_history() == [(calculation, 5)]
