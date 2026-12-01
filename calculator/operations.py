from math import pow, sqrt

from calculator import statistics


class Operations:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("float division by zero")
        return a / b

    @staticmethod
    def square(value):
        return value * value

    @staticmethod
    def sqrt(value):
        return sqrt(value)

    @staticmethod
    def power(value, *, exponent=2):
        return pow(value, exponent)

    @staticmethod
    def sum(*values):
        return sum(values)

    @staticmethod
    def mean(*values):
        return statistics.mean(values)

    @staticmethod
    def stddev(*values, ddof=1):
        return statistics.standard_deviation(values, ddof=ddof)
