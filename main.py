import os
import pandas as pd
from src.data_loader import load_datasets
from src.matcher import match_companies
from src.metrics import get_metrics


def main():
    # 1. Load data
    df1, df2 = load_datasets()

    # 2. Process matching
    merged, d1_g, d2_g = match_companies(df1, df2)

    # 3. Calculate metrics
    stats = get_metrics(merged, d1_g, d2_g)
    print("\n--- Matching Metrics ---")
    for key, val in stats.items():
        print(f"{key}: {val}")

    # 4. Prepare and save final output
    output = merged[[
        'custname_d1', 'custnmbr_d1', 'display_loc_d1',
        'custname_d2', 'custnmbr_d2', 'display_loc_d2',
        'overlapping_locations'
    ]].copy()

    # Stringify lists for CSV compatibility
    list_cols = ['display_loc_d1', 'display_loc_d2', 'overlapping_locations']
    for col in list_cols:
        output[col] = output[col].apply(lambda x: " | ".join(x) if isinstance(x, list) else "")

    output.columns = [
        'D1_Company_Name', 'D1_ID', 'D1_Locations',
        'D2_Matched_Name', 'D2_ID', 'D2_Locations', 'Overlapping_Locations'
    ]

    output_path = os.getenv('OUTPUT_PATH', 'output/merged_result.csv')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    output.to_csv(output_path, index=False)
    print(f"\nSuccess: Merged data saved to {output_path}")


if __name__ == "__main__":
    main()