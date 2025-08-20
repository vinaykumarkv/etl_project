import pandas as pd

def transform_sales(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    # Standardize column names
    df = df.rename(columns=lambda x: x.strip().lower().replace(" ", "_"))

    # Drop nulls
    # Normalize column names (remove extra spaces, make consistent)
    df.columns = df.columns.str.strip()
    #
    # # Only drop NaNs for columns that exist
    # subset_cols = [col for col in ['MSRP', 'SALES', 'POSTALCODE'] if col in df.columns]
    # df = df.dropna(subset=subset_cols)
    # print(df['MSRP'].head())
    #
    # # Ensure numeric
    # df['MSRP'] = pd.to_numeric(df['MSRP'], errors="coerce")
    # df['SALES'] = pd.to_numeric(df['SALES'], errors="coerce")
    #
    # # Add calculated column
    # df['total_sales'] = df['MSRP'] * df['SALES']
    #
    # print(f"[INFO] Transformed data with {len(df)} rows")
    print(df.head())
    return df

