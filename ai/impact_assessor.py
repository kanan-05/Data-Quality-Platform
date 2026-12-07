import ollama

def assess_business_impact(duplicates, missing_values, outliers, quality_score, dataset_name):
    """
    Uses LLaMA 3 to assess the business impact of data quality issues.
    Translates technical problems into business consequences.
    """

    findings = f"""
    Dataset: {dataset_name}
    Overall Data Quality Score: {quality_score}/100
    
    ISSUES FOUND:
    
    1. DUPLICATES:
    - {duplicates['total_duplicate_rows']} duplicate rows
    - {duplicates['duplicate_ids_count']} duplicate customer IDs
    
    2. MISSING VALUES:
    {chr(10).join([f"- Column '{m['column']}': {m['missing_count']} missing ({m['missing_percent']}%) - {m['severity']} severity" for m in missing_values])}
    
    3. OUTLIERS:
    {chr(10).join([f"- Column '{o['column']}': {o['outlier_count']} outliers like {o['outlier_values'][:3]}" for o in outliers])}
    """

    prompt = f"""
    You are a data quality consultant presenting findings to a business team.
    
    Here are the technical data quality issues found:
    {findings}
    
    Assess the BUSINESS IMPACT of each issue:
    1. What business operations are at risk if this is not fixed?
    2. What is the severity — Critical, High, Medium, or Low?
    3. What is the estimated impact on any AI or ML models trained on this data?
    4. What is the recommended priority order for fixing these issues?
    
    Use clear business language. Avoid overly technical terms.
    Be specific about consequences — billing errors, wrong reports, model failures etc.
    Format with clear sections and priority labels.
    """

    print("\nAsking LLaMA 3 to assess business impact...")

    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}]
    )

    result = response['message']['content']
    print("Business impact assessment complete.")
    return result