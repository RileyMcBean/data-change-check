import argparse
import pandas as pd
from .utils import read_csv
from .report import generate_html_report

def compare_datasets(left_path, right_path, output_path):
    # Load datasets
    left_df = read_csv(left_path)
    right_df = read_csv(right_path)

    # Row count difference
    row_diff = len(right_df) - len(left_df)

    # Schema differences
    left_cols = set(left_df.columns)
    right_cols = set(right_df.columns)
    added_cols = list(right_cols - left_cols)
    removed_cols = list(left_cols - right_cols)

    # Value differences for matching columns
    common_cols = list(left_cols & right_cols)
    merged = left_df.merge(right_df, on="id", suffixes=("_before", "_after"), how="outer", indicator=True)

    changed_rows = []
    for _, row in merged.iterrows():
        if row["_merge"] == "both":
            changes = {}
            for col in common_cols:
                if col == 'id':
                    continue
                before_val = row.get(f'{col}_before')
                after_val = row.get(f'{col}_after')
                # Handle NaN values properly
                if (pd.isna(before_val) and pd.isna(after_val)) or (before_val == after_val):
                    continue
                changes[col] = (before_val, after_val)
            if changes:
                changed_rows.append({"id": row["id"], "changes": changes})
        elif row["_merge"] == "right_only":
            changed_rows.append({"id": row["id"], "changes": "New row"})
        elif row["_merge"] == "left_only":
            changed_rows.append({"id": row["id"], "changes": "Row removed"})

    # Create HTML report
    report_data = {
        "row_diff": row_diff,
        "added_cols": added_cols,
        "removed_cols": removed_cols,
        "changed_rows": changed_rows
    }

    generate_html_report(report_data, output_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare two datasets and generate an HTML diff report.")
    parser.add_argument("--left", required=True, help="Path to the first (before) CSV file.")
    parser.add_argument("--right", required=True, help="Path to the second (after) CSV file.")
    parser.add_argument("--out", required=True, help="Path to save the HTML report.")

    args = parser.parse_args()
    compare_datasets(args.left, args.right, args.out)
