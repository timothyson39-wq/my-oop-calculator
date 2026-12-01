from calculator.commands import CalculateCommand, ClearHistoryCommand, HelpCommand, HistoryCommand
from calculator.factory import CalculationFactory
from calculator.inputs import read_csv_values
from calculator.session import CalculatorSession


HELP = """Commands:
  add A B, subtract A B, multiply A B, divide A B
  square A, sqrt A, power A [exponent=N]
  sum A [B ...], mean A [B ...], stddev A B [...] [ddof=0|1]
  csv mean PATH, csv stddev PATH [ddof=0|1]
  history, clear, help, exit"""


def parse_arguments(tokens):
    values = []
    options = {}
    for token in tokens:
        key, equals, value = token.partition("=")
        if not equals:
            values.append(token)
            continue
        if not key or not value or "=" in value:
            raise ValueError(f"Invalid setting: {token}.")
        if key in options:
            raise ValueError(f"Duplicate setting: {key}.")
        options[key] = value
    return values, options


def make_csv_calculation(arguments):
    if len(arguments) < 2:
        raise ValueError("Use csv mean PATH or csv stddev PATH [ddof=0|1].")
    name, path, *settings = arguments
    if name.lower() not in ("mean", "stddev"):
        raise ValueError("CSV supports mean and stddev.")
    values, options = parse_arguments(settings)
    if values:
        raise ValueError("Use a single CSV path without spaces.")
    return CalculationFactory.create(name, *read_csv_values(path), **options)


def make_command(session, name, arguments):
    if name == "csv":
        return CalculateCommand(session, make_csv_calculation(arguments))
    actions = {
        "history": lambda: HistoryCommand(session),
        "clear": lambda: ClearHistoryCommand(session),
        "help": lambda: HelpCommand(HELP),
    }
    if name in actions:
        if arguments:
            raise ValueError(f"{name} does not accept arguments.")
        return actions[name]()
    values, options = parse_arguments(arguments)
    calculation = CalculationFactory.create(name, *values, **options)
    return CalculateCommand(session, calculation)


def run():
    session = CalculatorSession()
    while True:
        try:
            tokens = input("> ").split()
            if not tokens:
                raise ValueError("Enter a command.")
            name, *arguments = tokens
            name = name.lower()
            if name == "exit":
                if arguments:
                    raise ValueError("exit does not accept arguments.")
                break
            print(make_command(session, name, arguments).execute())
        except (EOFError, KeyboardInterrupt):
            print()
            break
        except (OSError, ValueError, ZeroDivisionError, OverflowError) as error:
            print(f"Error: {error}")
    print("Goodbye!")
