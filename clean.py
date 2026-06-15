import pandas as pd
import numpy as np

def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:

    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
    
    """Standard cleaning steps:
    - Strip whitespace from strings
    - Convert potential date columns
    - Fill numeric NaNs with 0
    - Fill other NaNs with 'N/A'
    """
    if df.empty:
        return df

    # Trim whitespace from string columns
    str_cols = df.select_dtypes(include="object").columns
    df[str_cols] = df[str_cols].apply(lambda s: s.str.strip() if hasattr(s, 'str') else s)

    # Attempt to convert columns with 'date' in their name to datetime
    for col in df.columns:
        if "date" in col.lower():
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Fill numeric NaNs with 0
    num_cols = df.select_dtypes(include=["number"]).columns
    df[num_cols] = df[num_cols].fillna(0)

    # Fill remaining NaNs with 'N/A'
    df = df.fillna("N/A")

    return df
