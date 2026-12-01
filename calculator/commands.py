from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self) -> str:
        """Perform an action and return its display text."""


class CalculateCommand(Command):
    def __init__(self, session, calculation):
        self.session = session
        self.calculation = calculation

    def execute(self):
        result = self.session.calculate(self.calculation)
        return f"Result: {result:.4f}"


class HistoryCommand(Command):
    def __init__(self, session):
        self.session = session

    def execute(self):
        entries = self.session.get_history()
        if not entries:
            return "History is empty."
        lines = ["Calculation History"]
        for index, (calculation, result) in enumerate(entries, start=1):
            arguments = [f"{value:g}" for value in calculation.values]
            arguments.extend(f"{key}={value:g}" for key, value in calculation.options.items())
            request = " ".join([calculation.operation.__name__, *arguments])
            lines.append(f"{index}. {request} = {result:.4f}")
        return "\n".join(lines)


class ClearHistoryCommand(Command):
    def __init__(self, session):
        self.session = session

    def execute(self):
        self.session.clear()
        return "History cleared."


class HelpCommand(Command):
    def __init__(self, text):
        self.text = text

    def execute(self):
        return self.text
