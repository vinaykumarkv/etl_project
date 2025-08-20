import pandas as pd
import requests


def extract_csv(path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(path, encoding="ISO-8859-1", sep=",")
        print(f"[INFO] Extracted {len(df)} rows from CSV")
        print(df.columns.tolist())
        return df
    except Exception as e:
        print(f"[ERROR] Failed to read CSV: {e}")
        return pd.DataFrame()

def extract_api(url: str) -> pd.DataFrame:
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        df = pd.DataFrame(data)
        print(f"[INFO] Extracted {len(df)} rows from API")
        return df
    except Exception as e:
        print(f"[ERROR] API extraction failed: {e}")
        return pd.DataFrame()
