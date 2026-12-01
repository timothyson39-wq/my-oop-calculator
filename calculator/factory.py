from math import inf

from calculator.calculation import Calculation
from calculator.operations import Operations
from calculator.validation import numeric_values


class CalculationFactory:
    operations = {
        "add": (Operations.add, 2, 2, ()),
        "subtract": (Operations.subtract, 2, 2, ()),
        "multiply": (Operations.multiply, 2, 2, ()),
        "divide": (Operations.divide, 2, 2, ()),
        "square": (Operations.square, 1, 1, ()),
        "sqrt": (Operations.sqrt, 1, 1, ()),
        "power": (Operations.power, 1, 1, ("exponent",)),
        "sum": (Operations.sum, 1, inf, ()),
        "mean": (Operations.mean, 1, inf, ()),
        "stddev": (Operations.stddev, 2, inf, ("ddof",)),
    }

    @classmethod
    def create(cls, name, *values, **options):
        name = name.strip().lower()
        try:
            operation, minimum, maximum, supported_options = cls.operations[name]
        except KeyError:
            raise ValueError(f"Unknown operation: {name}") from None
        if not minimum <= len(values) <= maximum:
            raise ValueError(f"Invalid operand count for {name}.")
        unknown = options.keys() - set(supported_options)
        if unknown:
            raise ValueError(f"Unsupported setting: {min(unknown)}.")
        settings = dict(zip(options, numeric_values(options.values()), strict=True))
        if "ddof" in settings:
            if settings["ddof"] not in (0, 1):
                raise ValueError("ddof must be 0 or 1.")
            settings["ddof"] = int(settings["ddof"])
        return Calculation(values, operation, **settings)
