"""
QKN1 Task 2: Program Implementation (Part 2)
Analytics Programming — D598
PRFA - QKN1

Implements the program logic planned in Task 1 (flowchart and pseudocode)
using the provided equity-fund data set.

Steps:
  1. Input — read the data set into a data frame
  2. Identify and remove duplicate rows (keep first occurrence)
  3. Compute and store descriptive statistics by Business State
  4. Identify businesses with negative Debt to Equity
  5. Calculate Debt-to-Income ratio (guard against division by zero)
  6. Combine Debt-to-Income with the original data frame
  7. Output results
"""

from pathlib import Path

import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Paths (resolve relative to this script so the program runs from any cwd)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / "QKN1 Program Implementation Data Set.xlsx"
OUTPUT_DIR = SCRIPT_DIR / "output"


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    # ===================================================================
    # 1. Input — read data set into a data frame
    # ===================================================================
    data_frame = pd.read_excel(DATA_FILE)
    print("=" * 70)
    print("STEP 1: Input")
    print("=" * 70)
    print(f"Loaded data set: {DATA_FILE.name}")
    print(f"Rows: {len(data_frame)} | Columns: {list(data_frame.columns)}")
    print()

    # ===================================================================
    # 2. Identify and handle duplicate rows
    # ===================================================================
    print("=" * 70)
    print("STEP 2: Identify and handle duplicate rows")
    print("=" * 70)
    duplicate_rows = data_frame[data_frame.duplicated(keep=False)]
    duplicate_count = int(data_frame.duplicated().sum())
    print(f"Exact duplicate rows found: {duplicate_count}")

    if duplicate_count > 0:
        # Remove duplicates, keeping the first occurrence
        data_frame = data_frame.drop_duplicates(keep="first").reset_index(drop=True)
        print(f"Duplicates removed. Rows remaining: {len(data_frame)}")
    else:
        print("No duplicate rows to remove. Data frame unchanged.")
    print()

    # ===================================================================
    # 3. Descriptive statistics by state
    # ===================================================================
    print("=" * 70)
    print("STEP 3: Descriptive statistics by Business State")
    print("=" * 70)
    # Business ID is an identifier, not a numeric analysis variable
    numeric_variables = [
        "Total Long-term Debt",
        "Total Equity",
        "Debt to Equity",
        "Total Liabilities",
        "Total Revenue",
    ]

    # Group by Business State; mean, median, min, max for each numeric variable
    stats_by_state = (
        data_frame.groupby("Business State", sort=True)[numeric_variables]
        .agg(["mean", "median", "min", "max"])
    )
    # Store results for later use (Task 2 requirement + Task 1 plan)
    stats_by_state.to_csv(OUTPUT_DIR / "stats_by_state.csv")
    print(f"Grouped descriptive statistics computed for {stats_by_state.shape[0]} states.")
    print(f"Stored as data frame 'stats_by_state' and saved to output/stats_by_state.csv")
    print()
    print(stats_by_state.round(4).to_string())
    print()

    # ===================================================================
    # 4. Identify negative Debt to Equity
    # ===================================================================
    print("=" * 70)
    print("STEP 4: Identify negative Debt to Equity")
    print("=" * 70)
    negative_debt_to_equity = data_frame.loc[
        data_frame["Debt to Equity"] < 0
    ].copy()
    negative_debt_to_equity.to_csv(
        OUTPUT_DIR / "negative_debt_to_equity.csv", index=False
    )
    print(f"Businesses with Debt to Equity < 0: {len(negative_debt_to_equity)}")
    if len(negative_debt_to_equity) > 0:
        print(
            negative_debt_to_equity[
                ["Business ID", "Business State", "Debt to Equity"]
            ].to_string(index=False)
        )
    print(f"Stored and saved to output/negative_debt_to_equity.csv")
    print()

    # ===================================================================
    # 5. Debt-to-income ratio (handle divide-by-zero)
    # ===================================================================
    print("=" * 70)
    print("STEP 5: Debt-to-Income ratio (division-by-zero guard)")
    print("=" * 70)
    # For each business:
    #   IF Total Revenue = 0 THEN DebtToIncome is Not Defined (NaN)
    #   ELSE DebtToIncome = Total Long-term Debt / Total Revenue
    zero_revenue_mask = data_frame["Total Revenue"] == 0
    zero_revenue_count = int(zero_revenue_mask.sum())

    data_frame = data_frame.copy()
    data_frame["DebtToIncome"] = np.where(
        zero_revenue_mask,
        np.nan,  # Not Defined — avoid division by zero
        data_frame["Total Long-term Debt"] / data_frame["Total Revenue"],
    )

    print(f"Businesses with Total Revenue = 0 (DebtToIncome = Not Defined/NaN): {zero_revenue_count}")
    if zero_revenue_count > 0:
        print(
            data_frame.loc[
                zero_revenue_mask,
                ["Business ID", "Business State", "Total Long-term Debt", "Total Revenue", "DebtToIncome"],
            ].to_string(index=False)
        )
    print()
    print("DebtToIncome summary (excluding Not Defined):")
    print(data_frame["DebtToIncome"].describe().to_string())
    print()

    # ===================================================================
    # 6. Combine results with original data set
    # ===================================================================
    print("=" * 70)
    print("STEP 6: Combine Debt-to-Income with the original data frame")
    print("=" * 70)
    # DebtToIncome was appended as a new column in step 5; combined_data is that frame
    combined_data = data_frame
    print(f"Combined data frame shape: {combined_data.shape}")
    print(f"Columns: {list(combined_data.columns)}")
    print()
    print("First 5 rows of combined data:")
    print(combined_data.head().to_string(index=False))
    print()

    # ===================================================================
    # 7. Output
    # ===================================================================
    print("=" * 70)
    print("STEP 7: Output")
    print("=" * 70)
    combined_path = OUTPUT_DIR / "combined_data.csv"
    combined_data.to_csv(combined_path, index=False)

    print("Outputs written:")
    print(f"  - {combined_path.name}  ({len(combined_data)} rows)")
    print(f"  - stats_by_state.csv  ({stats_by_state.shape[0]} states)")
    print(f"  - negative_debt_to_equity.csv  ({len(negative_debt_to_equity)} rows)")
    print()
    print("Program completed successfully.")

    return combined_data, stats_by_state, negative_debt_to_equity


if __name__ == "__main__":
    main()
