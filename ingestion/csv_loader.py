import pandas as pd
import os

def load_csv(filepath):
    """
    Reads a CSV file and returns it as a pandas DataFrame.
    Also prints basic info about the dataset.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"No file found at: {filepath}")

    # Read the CSV into a DataFrame
    df = pd.read_csv(filepath)

    print(f"Dataset loaded: {filepath}")
    print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
    print(f"Column names: {list(df.columns)}")

    return df