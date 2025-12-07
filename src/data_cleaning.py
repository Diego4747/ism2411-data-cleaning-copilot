import pandas as pd
import re
# Data cleaning utilities for e-commerce transaction data
def standardize_column_names(df: pd.DataFrame) -> pd.DataFrame:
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
# Main data cleaning function
    def strip_whitespace(df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """
        Strip leading/trailing whitespace from specified string columns.
        
        Args:
            df: DataFrame with columns to clean
            columns: List of column names to strip whitespace from
            
        Returns:
            DataFrame with whitespace stripped from specified columns
        """
        for col in columns:
            if col in df.columns:
                df[col] = df[col].str.strip()
        return df
    df = strip_whitespace(df, ['product_name', 'category'])
    df = df[(df['quantity'] >= 0) & (df['price'] >= 0)]
    return df
