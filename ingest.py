import pandas as pd
import os
import requests
from typing import List

def load_excel_files(folder_path: str, extensions: List[str] = [".xlsx", ".xls"]) -> List[pd.DataFrame]:
    """Read all Excel files in *folder_path* and return a list of DataFrames."""
    dfs = []
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        return dfs
        
    for file_name in os.listdir(folder_path):
        if any(file_name.lower().endswith(ext) for ext in extensions):
            file_path = os.path.join(folder_path, file_name)
            try:
                df = pd.read_excel(file_path)
                dfs.append(df)
            except Exception as e:
                print(f"Error reading {file_path}: {e}")
    return dfs

def fetch_api_data(url: str, params: dict = None) -> pd.DataFrame:
    """Fetch JSON data from an API and return as a DataFrame."""
    try:
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        return pd.json_normalize(resp.json())
    except Exception as e:
        print(f"Error fetching API data: {e}")
        return pd.DataFrame()
