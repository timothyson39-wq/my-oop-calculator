import runpy

import pytest

from calculator.cli import run


def session(monkeypatch, capsys, answers):
    scripted = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(scripted))
    run()
    return capsys.readouterr().out


def test_arithmetic_history_and_clear(monkeypatch, capsys):
    output = session(monkeypatch, capsys, [
        " ADD 10 5 ", "subtract 20 7", "power 3 exponent=4",
        "history", "clear", "history", " EXIT ",
    ])
    assert "Result: 15.0000" in output
    assert "Result: 13.0000" in output
    assert "Result: 81.0000" in output
    assert "1. add 10 5 = 15.0000" in output
    assert "2. subtract 20 7 = 13.0000" in output
    assert "3. power 3 exponent=4 = 81.0000" in output
    assert output.endswith("History cleared.\nHistory is empty.\nGoodbye!\n")


def test_help_lists_commands(monkeypatch, capsys):
    output = session(monkeypatch, capsys, ["help", "exit"])
    assert "Commands:" in output
    for command in ("add", "subtract", "square", "power", "sum", "history", "clear", "exit"):
        assert command in output


@pytest.mark.parametrize("command_line", [
    "", "unknown", "add wrong 2", "add 1 wrong", "add NaN 2", "add 1 inf",
    "multiply 1e308 1e308", "divide 1 0", "add 1", "sqrt -1",
    "power 3 exponent=3 exponent=4", "power 3 exponent=", "power 3 =4",
    "power 3 exponent=2=4", "history nonsense", "exit nonsense",
])
def test_invalid_request_does_not_enter_history(monkeypatch, capsys, command_line):
    output = session(monkeypatch, capsys, [command_line, "history", "add 1 2", "exit"])
    assert output.startswith("Error:")
    assert "History is empty.\nResult: 3.0000\nGoodbye!" in output


@pytest.mark.parametrize("interrupt", [EOFError, KeyboardInterrupt])
def test_interrupted_input_exits_cleanly(monkeypatch, capsys, interrupt):
    def interrupted_input(prompt):
        raise interrupt

    monkeypatch.setattr("builtins.input", interrupted_input)
    run()
    assert capsys.readouterr().out.endswith("Goodbye!\n")


def test_module_entrypoint(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "exit")
    runpy.run_module("calculator", run_name="__main__")
    assert capsys.readouterr().out.endswith("Goodbye!\n")

def test_csv_requests_and_recovery(monkeypatch, capsys, tmp_path):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "valid.csv").write_text("value\n2\n4\n6\n", encoding="utf-8")
    (tmp_path / "broken.csv").write_text('value\n"2\n', encoding="utf-8")
    output = session(monkeypatch, capsys, [
        "csv", "csv add valid.csv", "csv mean valid.csv extra",
        "csv mean missing.csv", "csv mean broken.csv", "history",
        "csv mean valid.csv", "csv stddev valid.csv ddof=0", "exit",
    ])
    assert output.count("Error:") == 5
    assert "History is empty." in output
    assert "Result: 4.0000\nResult: 1.6330\nGoodbye!" in output
