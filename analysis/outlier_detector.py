import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from scipy import stats

def detect_outliers(df):
    """
    Detects outliers in numerical columns using Z-score and Isolation Forest.
    Returns a summary of what was found.
    """
    # Only analyze numerical columns
    numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    results = []

    for column in numerical_cols:
        # Drop missing values before analyzing
        col_data = df[column].dropna()

        # ── Method 1: Z-score
        # A Z-score tells you how many standard deviations a value is from the mean
        # Values beyond 3 standard deviations are considered outliers
        z_scores = np.abs(stats.zscore(col_data))
        zscore_outliers = col_data[z_scores > 3]

        # ── Method 2: Isolation Forest
        # ML algorithm that isolates anomalies by randomly partitioning data
        # contamination=0.05 means we expect ~5% of data to be outliers
        iso_forest = IsolationForest(contamination=0.05, random_state=42)
        col_array = col_data.values.reshape(-1, 1)
        predictions = iso_forest.fit_predict(col_array)
        iso_outliers = col_data[predictions == -1]  # -1 means outlier

        # ── Combine both methods
        # Only flag as outlier if BOTH methods agree
        combined_outliers = col_data[
            (z_scores > 3) & (predictions == -1)
        ]

        if len(combined_outliers) > 0:
            results.append({
                'column': column,
                'outlier_count': len(combined_outliers),
                'outlier_values': combined_outliers.tolist()[:10],  # show max 10
                'zscore_outliers': len(zscore_outliers),
                'isolation_forest_outliers': len(iso_outliers),
                'severity': 'high' if len(combined_outliers) > 10 else 'medium'
            })

            print(f"\nOutliers in '{column}':")
            print(f"  Z-score flagged: {len(zscore_outliers)}")
            print(f"  Isolation Forest flagged: {len(iso_outliers)}")
            print(f"  Both agreed (confirmed outliers): {len(combined_outliers)}")
            print(f"  Values: {combined_outliers.tolist()[:10]}")

    print(f"\nTotal columns with outliers: {len(results)}")
    return results