import pandas as pd

def detect_missing_values(df):
    """
    Detects missing/null values in each column.
    Returns a summary of what was found.
    """
    # Count missing values per column
    missing_count = df.isnull().sum()

    # Calculate percentage of missing values per column
    missing_percent = (df.isnull().sum() / len(df)) * 100

    # Build results only for columns that actually have missing values
    results = []
    for column in df.columns:
        if missing_count[column] > 0:
            results.append({
                'column': column,
                'missing_count': int(missing_count[column]),
                'missing_percent': round(float(missing_percent[column]), 2),
                'severity': get_severity(missing_percent[column])
            })

    print(f"\nColumns with missing values: {len(results)}")
    for r in results:
        print(f"  {r['column']}: {r['missing_count']} missing ({r['missing_percent']}%) - Severity: {r['severity']}")

    return results


def get_severity(percent):
    """
    Assigns severity based on how much data is missing.
    """
    if percent < 5:
        return 'low'
    elif percent < 20:
        return 'medium'
    else:
        return 'high'