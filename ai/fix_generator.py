import ollama

def generate_fix_code(duplicates, missing_values, outliers, dataset_name):
    """
    Uses LLaMA 3 to generate actual Python and SQL fix code
    for every data quality issue found.
    """

    findings = f"""
    Dataset: {dataset_name}
    
    ISSUES TO FIX:
    
    1. DUPLICATES:
    - {duplicates['total_duplicate_rows']} fully duplicate rows
    - {duplicates['duplicate_ids_count']} duplicate customer IDs
    
    2. MISSING VALUES:
    {chr(10).join([f"- Column '{m['column']}': {m['missing_count']} missing values ({m['missing_percent']}%)" for m in missing_values])}
    
    3. OUTLIERS:
    {chr(10).join([f"- Column '{o['column']}': {o['outlier_count']} outliers with values like {o['outlier_values'][:3]}" for o in outliers])}
    """

    prompt = f"""
    You are a senior data engineer. Here are data quality issues found in a pandas DataFrame called 'df':
    {findings}
    
    For each issue, generate:
    1. Python/pandas code to fix it
    2. SQL query to identify or fix it in a MySQL database
    
    Make the code specific, practical, and copy-pasteable.
    Add a short comment above each code block explaining what it does.
    Format clearly with sections for each issue.
    """

    print("\nAsking LLaMA 3 to generate fix code...")

    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}]
    )

    result = response['message']['content']
    print("Fix code generation complete.")
    return result