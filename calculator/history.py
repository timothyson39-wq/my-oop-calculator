from calculator.calculation import Calculation


class History:
    def __init__(self):
        self._entries = []

    def add(self, calculation, result):
        if not isinstance(calculation, Calculation):
            raise TypeError("History accepts Calculation objects only.")
        self._entries.append((calculation, result))

    def get_history(self):
        return self._entries.copy()

    def remove(self, index):
        if index < 0 or index >= len(self._entries):
            raise IndexError("Calculation does not exist.")
        return self._entries.pop(index)
