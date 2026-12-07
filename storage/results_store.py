from datetime import datetime
from storage.db_connection import get_connection

def save_scan_results(dataset_name, total_rows, total_columns, quality_score):
    """
    Saves the overall scan summary to the scans table.
    Returns the scan_id so other functions can link to it.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scans (dataset_name, scanned_at, total_rows, total_columns, quality_score)
        VALUES (%s, %s, %s, %s, %s)
    """, (dataset_name, datetime.now(), total_rows, total_columns, quality_score))

    conn.commit()
    scan_id = cursor.lastrowid

    print(f"\nScan saved to MySQL with ID: {scan_id}")
    cursor.close()
    conn.close()
    return scan_id


def save_issues(scan_id, duplicates, missing_values, outliers):
    """
    Saves every issue found during the scan to the issues table.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Save duplicate issues
    if duplicates['total_duplicate_rows'] > 0:
        cursor.execute("""
            INSERT INTO issues (scan_id, column_name, issue_type, affected_rows, severity)
            VALUES (%s, %s, %s, %s, %s)
        """, (scan_id, 'customer_id', 'duplicate', duplicates['affected_rows'], 'high'))

    # Save missing value issues
    for issue in missing_values:
        cursor.execute("""
            INSERT INTO issues (scan_id, column_name, issue_type, affected_rows, severity)
            VALUES (%s, %s, %s, %s, %s)
        """, (scan_id, issue['column'], 'missing_value', issue['missing_count'], issue['severity']))

    # Save outlier issues
    for issue in outliers:
        cursor.execute("""
            INSERT INTO issues (scan_id, column_name, issue_type, affected_rows, severity)
            VALUES (%s, %s, %s, %s, %s)
        """, (scan_id, issue['column'], 'outlier', issue['outlier_count'], issue['severity']))

    conn.commit()
    print(f"Issues saved to MySQL for scan ID: {scan_id}")
    cursor.close()
    conn.close()


def save_recommendations(scan_id, root_causes, fix_code, business_impact):
    """
    Saves the LLM generated recommendations to the recommendations table.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Save each LLM output as a separate recommendation
    recommendations = [
        ('root_cause', root_causes),
        ('fix_code', fix_code),
        ('business_impact', business_impact)
    ]

    for issue_type, recommendation in recommendations:
        cursor.execute("""
            INSERT INTO recommendations (scan_id, issue_type, recommendation)
            VALUES (%s, %s, %s)
        """, (scan_id, issue_type, recommendation))

    conn.commit()
    print(f"Recommendations saved to MySQL for scan ID: {scan_id}")
    cursor.close()
    conn.close()