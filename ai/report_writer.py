import ollama
from datetime import datetime

def write_full_report(
    dataset_name,
    quality_score,
    duplicates,
    missing_values,
    outliers,
    root_causes,
    fix_code,
    business_impact
):
    """
    Uses LLaMA 3 to write a complete professional data quality report
    combining all findings, root causes, fix code and business impact.
    """

    prompt = f"""
    You are a senior data engineer writing a formal Data Quality Report.
    
    Write a complete, professional report using the following information:
    
    ─────────────────────────────────
    REPORT DETAILS:
    Dataset Name: {dataset_name}
    Scan Date: {datetime.now().strftime("%d %B %Y")}
    Overall Quality Score: {quality_score}/100
    
    ─────────────────────────────────
    ISSUES FOUND:
    
    Duplicates:
    - Total duplicate rows: {duplicates['total_duplicate_rows']}
    - Duplicate IDs: {duplicates['duplicate_ids_count']}
    
    Missing Values:
    {chr(10).join([f"- {m['column']}: {m['missing_count']} missing ({m['missing_percent']}%) - {m['severity']} severity" for m in missing_values])}
    
    Outliers:
    {chr(10).join([f"- {o['column']}: {o['outlier_count']} outliers - values like {o['outlier_values'][:3]}" for o in outliers])}
    
    ─────────────────────────────────
    ROOT CAUSE ANALYSIS:
    {root_causes}
    
    ─────────────────────────────────
    RECOMMENDED FIX CODE:
    {fix_code}
    
    ─────────────────────────────────
    BUSINESS IMPACT:
    {business_impact}
    
    ─────────────────────────────────
    
    Write the report with these exact sections:
    1. Executive Summary (3-4 sentences, non-technical)
    2. Quality Score Breakdown (explain what the score means)
    3. Issues Found (clear summary of all problems)
    4. Root Cause Analysis (why these problems exist)
    5. Business Impact (what happens if not fixed)
    6. Recommended Fixes with Code (Python and SQL)
    7. Next Steps (prioritized action list)
    
    Make it professional, clear, and actionable.
    Someone who receives this report should know exactly what to do next.
    """

    print("\nAsking LLaMA 3 to write the full report...")

    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}]
    )

    result = response['message']['content']

    # Save the report to a text file
    report_filename = f"report_{dataset_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(report_filename, 'w') as f:
        f.write(result)

    print(f"Full report written and saved to: {report_filename}")
    return result, report_filename