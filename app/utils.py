import pandas as pd

def revenue_per_user(df: pd.DataFrame) -> float:
    return float(df["revenue"].sum() / max(df["user_id"].nunique(), 1))

def conversion_rate(df: pd.DataFrame) -> float:
    return float(df["converted"].mean())
