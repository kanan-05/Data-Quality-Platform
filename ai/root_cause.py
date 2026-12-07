import ollama

def diagnose_root_causes(duplicates, missing_values, outliers, dataset_name):
    missing_summary = "\n".join([f"- {m['column']}: {m['missing_count']} missing" for m in missing_values])
    outlier_summary = "\n".join([f"- {o['column']}: {o['outlier_count']} outliers like {o['outlier_values'][:3]}" for o in outliers])

    prompt = f"""You are a senior data engineer. Analyze these data quality issues in dataset '{dataset_name}':

DUPLICATES: {duplicates['total_duplicate_rows']} duplicate rows, {duplicates['duplicate_ids_count']} duplicate IDs

MISSING VALUES:
{missing_summary}

OUTLIERS:
{outlier_summary}

For each issue type, explain:
1. The most likely root cause
2. Whether it is systemic or random
3. Which process likely caused it"""

    print("\nAsking LLaMA 3 to diagnose root causes...")
    response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
    print("Root cause analysis complete.")
    return response['message']['content']