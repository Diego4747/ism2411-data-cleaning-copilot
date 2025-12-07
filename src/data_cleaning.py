import pandas as pd

def load_data(file_path: str):
    """
    Load data from a CSV file into a DataFrame.
    
    Args:
        file_path: Path to the CSV file
    Returns:
        DataFrame containing the loaded data
    """
    return pd.read_csv(file_path)

# Data cleaning utilities for e-commerce transaction data
def clean_column_names(df):
    """
    Standardize column names by converting to lowercase and replacing spaces/special chars with underscores.
    
    Args:
        df: DataFrame with columns to standardize
        
    Returns:
        DataFrame with standardized column names
    """
    df.columns = (
        df.columns.str.lower()
        .str.replace(r'[^a-z0-9_]', '_', regex=True)
        .str.replace(r'_+', '_', regex=True)
        .str.strip('_')
    )
    return df


def handle_missing_values(df):
    """
    Handle missing values and strip whitespace from string columns.
    
    Args:
        df: DataFrame to clean
        
    Returns:
        DataFrame with missing values handled
    """
    df = df.dropna()          # FIX: df was returning None before

    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()

    return df                 # FIX: removed duplicate return


def remove_invalid_rows(df):
    """
    Remove rows with invalid data, such as negative quantities or prices.
    
    Args:
        df: DataFrame to clean
        
    Returns:
        DataFrame with invalid rows removed
    """

    # FIX: only filter columns that ACTUALLY exist
    if "quantity" in df.columns and "price" in df.columns:
        df = df[(df['quantity'] >= 0) & (df['price'] >= 0)]

    return df


if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
    print(f"Total rows processed: {len(df_clean)}")
    print(f"Saved to: {cleaned_path}")
