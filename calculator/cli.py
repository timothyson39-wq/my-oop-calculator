from calculator.commands import CalculateCommand, ClearHistoryCommand, HelpCommand, HistoryCommand
from calculator.factory import CalculationFactory
from calculator.session import CalculatorSession


HELP = """Commands:
  add A B, subtract A B, multiply A B, divide A B
  square A, sqrt A, power A [exponent=N]
  sum A [B ...]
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


def make_command(session, name, arguments):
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
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print(f"Error: {error}")
    print("Goodbye!")
