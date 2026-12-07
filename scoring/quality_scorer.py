def calculate_quality_score(df, duplicates, missing_values, outliers):
    """
    Calculates an overall data quality score out of 100.
    Deducts points based on severity of issues found.
    """
    score = 100
    total_rows = len(df)

    # ── Deduct for duplicates
    # Each duplicate row costs 0.5 points
    duplicate_rows = duplicates['total_duplicate_rows']
    duplicate_penalty = min((duplicate_rows / total_rows) * 100 * 0.5, 25)
    score -= duplicate_penalty

    # ── Deduct for missing values
    # Each column's penalty depends on how much data is missing
    for issue in missing_values:
        if issue['severity'] == 'high':
            score -= 10
        elif issue['severity'] == 'medium':
            score -= 5
        else:
            score -= 2

    # ── Deduct for outliers
    # Each column with confirmed outliers costs points
    for issue in outliers:
        outlier_percent = (issue['outlier_count'] / total_rows) * 100
        penalty = min(outlier_percent * 2, 15)
        score -= penalty

    # Make sure score never goes below 0
    score = max(0, round(score, 2))

    print(f"\nData Quality Score: {score}/100")
    print(f"Duplicate penalty: -{round(duplicate_penalty, 2)}")
    print(f"Missing value penalties: -{5 * len(missing_values)}")
    print(f"Outlier penalties applied for {len(outliers)} columns")

    return score