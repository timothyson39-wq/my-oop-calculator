# Statistics Calculator Learning Log

Working notes for review. The predictions below describe the behavior each checkpoint tests. Add your own observations and any prediction you corrected after running the examples.

| Part | Course reference | Design change and evidence |
| --- | --- | --- |
| 1 | [Callable composition](https://github.com/kaw393939/is218-command-factory-statistics/tree/learn/01-refactoring) | The earlier `Add` subclass overrode `get_result()`. A calculation now stores a function such as `Operations.add` and calls it later. A spy sees zero calls at construction and one call at execution. |
| 2 | [Simple Factory](https://github.com/kaw393939/is218-command-factory-statistics/tree/learn/02-factory) | The factory normalizes a name and selects a function. A division by zero can be constructed successfully, then raises when executed. An unregistered name fails during construction. |
| 3 | [Flexible operands](https://github.com/kaw393939/is218-command-factory-statistics/tree/learn/03-flexible-inputs) | `[3]` and `{"exponent": 4}` unpack into `create("power", 3, exponent=4)`. The operand supplies the value and the named setting controls the formula. The resulting calculation returns `81`. |
| 4 | [Commands](https://github.com/kaw393939/is218-command-factory-statistics/tree/learn/04-commands) | `CalculateCommand.execute()` asks the session to run a calculation. For `add 2 3`, the session records the pair before the command formats it. For `divide 1 0`, execution raises before recording. A session test checks the saved entries after both. |
| 5 | [Statistics and CSV](https://github.com/kaw393939/is218-command-factory-statistics/tree/learn/05-statistics-csv) | pandas reads the `value` series into a list. The factory uses the same validation and calculation for typed input. Tests compare the outcomes and reject missing values. |
| 6 | [Transfer](https://github.com/kaw393939/is218-command-factory-statistics/tree/learn/06-transfer) | The prepared sequence uses a session for each calculation. The adaptation accepts named requests and moves factory construction inside each item's error boundary. A mixed sequence checks that invalid counts and zero division are reported and later success still reaches history. |

## Design explanations

- `Operations.add` is static and needs only its operands. `calculation.get_result()` is an instance method and uses that instance's arguments and stored callable. A reference such as `Operations.add` can be stored for later execution. Command subclasses share an abstract `execute()` contract because their application actions use different behavior and return display text.
- The session owns its history. The shallow list copy protects membership while the contained calculation objects are still shared. Saving the result makes history display independent of another call to the operation.
- The factory checks operand counts and option names before constructing a calculation. Numeric conversion, division, and CSV loading are attempted and their expected failures are handled at the relevant boundary. Both standard-deviation modes require two observations, with `ddof=1` for sample and `ddof=0` for population.
- The request sequence test covers structured requests with invalid calculation data. It does not establish how a future network or file adapter should validate the outer request format.

## Revision checks

- I installed the dependencies and ran the tests in WSL. All 74 tests passed locally with 100% coverage. GitHub Actions showed that Python 3.14 used different wording for division by zero. I updated the calculator to use a consistent message, and all four Python versions passed on GitHub Actions for commit da54f4b.

The prerequisite source tree matches GitHub commit `f60a200ef16fca8f484ce195bf5209ae599cf7a8`. Verify the submitted revision with `git rev-parse HEAD` and compare it with the workflow run in GitHub Actions. Record that run alongside your submission.
