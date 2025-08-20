import pandas as pd


def values_to_dataframe(values: list) -> pd.DataFrame:
    if not values:
        return pd.DataFrame()
    cols = [str(c).strip().lower().replace(" ", "_") for c in values[0]]
    rows = values[1:]
    return pd.DataFrame(rows, columns=cols)
