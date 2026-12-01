# Statistics Calculator

An IS218 sequel to the [OOP calculator](https://github.com/timothyson39-wq/my-oop-calculator). The baseline is commit `f60a200ef16fca8f484ce195bf5209ae599cf7a8`. The extension progresses through callable composition, a simple factory, flexible arguments, application commands, pandas statistics, and a sequence of requests.

## Setup

Use Python 3.11–3.14. From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m calculator
.\.venv\Scripts\python.exe -m pytest
```

On Linux, macOS, or WSL:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m calculator
.venv/bin/python -m pytest
```

## Example session

```text
> add 2 3
Result: 5.0000
> power 3 exponent=4
Result: 81.0000
> divide 1 0
Error: float division by zero
> stddev 10 20 30 40 50
Result: 15.8114
> csv mean values.csv
Result: 30.0000
> history
Calculation History
1. add 2 3 = 5.0000
2. power 3 exponent=4 = 81.0000
3. stddev 10 20 30 40 50 = 15.8114
4. mean 10 20 30 40 50 = 30.0000
> clear
History cleared.
> exit
Goodbye!
```

Use `help` to see all commands. Numbers must be finite. Standard deviation defaults to the sample calculation (`ddof=1`). Use `ddof=0` for population standard deviation. Both require at least two observations. CSV requests read the `value` column. Blank lines are skipped, and missing cells raise an error. Use CSV paths without spaces.

## Design and evidence

The factory selects a static operation and builds a calculation. The session computes the result and saves it after success. Commands use the session to calculate, display, or clear history. Typed and CSV values enter the same factory, so they use the same numeric checks and statistical operations.

Parts 1–3 retain the original calculator prompts while the model changes. Part 4 introduces inline arguments and `clear` as required by the sequel. History assertions that depended on the earlier removal behavior were updated for the new contract. Tests still cover arithmetic, invalid input recovery, independent history state, interrupts, and the normal module entry point. The GitHub Actions workflow checks Python 3.11–3.14 and enforces 100% line and branch coverage.

See [the learning log](LEARNING_LOG.md) for design traces and what each test establishes.
