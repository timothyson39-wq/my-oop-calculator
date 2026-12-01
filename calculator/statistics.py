import pandas as pd


def mean(values):
    return pd.Series(values, dtype=float).mean()


def standard_deviation(values, *, ddof):
    return pd.Series(values, dtype=float).std(ddof=ddof)
