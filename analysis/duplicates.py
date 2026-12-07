import pandas as pd

def detect_duplicates(df):
    """
    Detects duplicate rows in the DataFrame.
    Automatically finds the ID column — works with any dataset.
    """
    # Find rows where ALL columns are identical
    full_duplicates = df[df.duplicated()]

    # Automatically detect the ID column
    # Looks for any column with 'id' in the name
    id_column = None
    for col in df.columns:
        if 'id' in col.lower():
            id_column = col
            break

    # If no ID column found, just use full duplicates
    if id_column:
        id_duplicates = df[df.duplicated(subset=[id_column], keep=False)]
        duplicate_id_values = id_duplicates[id_column].unique().tolist()
        duplicate_ids_count = len(id_duplicates)
    else:
        id_duplicates = full_duplicates
        duplicate_id_values = []
        duplicate_ids_count = len(full_duplicates)

    results = {
        'total_duplicate_rows': len(full_duplicates),
        'duplicate_ids_count': duplicate_ids_count,
        'duplicate_id_values': duplicate_id_values[:10],
        'affected_rows': duplicate_ids_count
    }

    print(f"Full duplicate rows found: {results['total_duplicate_rows']}")
    print(f"Duplicate IDs found: {results['duplicate_ids_count']}")
    if duplicate_id_values:
        print(f"Duplicate ID values: {duplicate_id_values[:5]}")

    return results