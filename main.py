import sys
import os

# Makes sure Python can find all our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ingestion.csv_loader import load_csv
from analysis.duplicates import detect_duplicates
from analysis.missing_values import detect_missing_values
from analysis.outlier_detector import detect_outliers
from scoring.quality_scorer import calculate_quality_score
from ai.root_cause import diagnose_root_causes
from ai.fix_generator import generate_fix_code
from ai.impact_assessor import assess_business_impact
from ai.report_writer import write_full_report
from storage.results_store import save_scan_results, save_issues, save_recommendations

def run_pipeline(filepath):
    """
    Runs the full data quality pipeline on a given CSV file.
    """
    dataset_name = os.path.basename(filepath)
    print(f"\n{'='*60}")
    print(f"Starting Data Quality Scan: {dataset_name}")
    print(f"{'='*60}")

    # ── Step 1: Load data
    print("\n[1/8] Loading dataset...")
    df = load_csv(filepath)

    # ── Step 2: Detect duplicates
    print("\n[2/8] Detecting duplicates...")
    duplicates = detect_duplicates(df)

    # ── Step 3: Detect missing values
    print("\n[3/8] Detecting missing values...")
    missing_values = detect_missing_values(df)

    # ── Step 4: Detect outliers
    print("\n[4/8] Detecting outliers (ML)...")
    outliers = detect_outliers(df)

    # ── Step 5: Calculate quality score
    print("\n[5/8] Calculating quality score...")
    quality_score = calculate_quality_score(df, duplicates, missing_values, outliers)

    # ── Step 6: LLM analysis
    print("\n[6/8] Running LLM analysis (this may take a minute)...")
    root_causes = diagnose_root_causes(duplicates, missing_values, outliers, dataset_name)
    fix_code = generate_fix_code(duplicates, missing_values, outliers, dataset_name)
    business_impact = assess_business_impact(duplicates, missing_values, outliers, quality_score, dataset_name)

    # ── Step 7: Write full report
    print("\n[7/8] Writing full report...")
    report, report_filename = write_full_report(
        dataset_name, quality_score,
        duplicates, missing_values, outliers,
        root_causes, fix_code, business_impact
    )

    # ── Step 8: Save everything to MySQL
    print("\n[8/8] Saving results to MySQL...")
    scan_id = save_scan_results(dataset_name, len(df), len(df.columns), quality_score)
    save_issues(scan_id, duplicates, missing_values, outliers)
    save_recommendations(scan_id, root_causes, fix_code, business_impact)

    print(f"\n{'='*60}")
    print(f"Scan Complete!")
    print(f"Quality Score: {quality_score}/100")
    print(f"Report saved to: {report_filename}")
    print(f"Results saved to MySQL with scan ID: {scan_id}")
    print(f"{'='*60}")
    print("\nRun the dashboard with: streamlit run dashboard/app.py")

if __name__ == "__main__":
    run_pipeline("titanic.csv")