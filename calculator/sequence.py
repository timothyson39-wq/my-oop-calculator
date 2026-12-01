from calculator.factory import CalculationFactory


def _execute_items(items, execute):
    results = []
    errors = []
    for item in items:
        try:
            result = execute(item)
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            errors.append(str(error))
        else:
            results.append(result)
    return results, errors


def execute_sequence(session, calculations):
    """Run prepared calculations in order, even after a calculation fails."""
    return _execute_items(calculations, session.calculate)


def execute_requests(session, requests):
    """Run (name, operands, settings) requests and report preparation failures too."""
    def execute(request):
        name, values, options = request
        return session.calculate(CalculationFactory.create(name, *values, **options))

    return _execute_items(requests, execute)
