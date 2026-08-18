# /// script
# requires-python = ">=3.11.7"
# dependencies = [
#     "numpy>=2.4.6",
#     "openpyxl>=3.1.5",
#     "pandas>=3.0.5",
# ]
# ///
"""
QKN1 Task 2: Program Implementation (Part 2)
Analytics Programming — D598
PRFA - QKN1

INPUT: 
    QKN1 Program Implementation Data Set.xlsx

OUTPUT:
    stats_by_state.csv
    negative_debt_to_equity.csv
    combined_data.csv

In your implementation, make sure your program:
- imports the data set into a data frame,
- removes duplicate rows from the data frame,
- stores the grouped descriptive statistics results as a new data frame,
- calculates the debt-to-income ratio with logic to address division by zero when revenue is zero, and
- combines the debt-to-income ratio results with the original data frame.
"""

import pandas as pd
import numpy as np

# ===================================================================.
# 1. Import data set into a data frame
# ===================================================================.

file_name = "QKN1 Program Implementation Data Set.xlsx"
# Added Duplicates
# file_name = "QKN1 Program Implementation Data Set2.xlsx" 

df = pd.read_excel(file_name)

print("1.) Dataset loaded into dataframe")

# ===================================================================.
# 2. Remove duplicate rows from the data frame
# ===================================================================.

dup_row_count = df.duplicated().sum()

if dup_row_count > 0:
    df = df.drop_duplicates(keep='first').reset_index(drop=True)
    print(f"2.) {dup_row_count} duplicate rows identified and removed")
else:
    print("2.) No duplicates identified or removed")

# ===================================================================.
# 3. Store grouped descriptive statistics results as a new data frame
# ===================================================================.

vars = [
    'Total Long-term Debt',
    'Total Equity',
    'Debt to Equity',
    'Total Liabilities', 
    'Total Revenue']

stats_by_state = (df
    .groupby("Business State")[vars]
    .agg(["mean", "median", "min", "max"])
)

stats_by_state.to_csv('stats_by_state.csv')

print("3.) Grouped descriptive statistics by state stored in stats_by_state.csv")

# ===================================================================.
# 4. Identify businesses with negative value in the debt-to-equity column
# ===================================================================.

negative_debt_to_equity = df[df['Debt to Equity'] < 0].copy()

negative_debt_to_equity.to_csv('negative_debt_to_equity.csv', index=False)

print(f"4.) {len(negative_debt_to_equity)} negative Debt To Equity rows identified and stored in negative_debt_to_equity.csv")

# ===================================================================.
# 5. Calculate the debt-to-income ratio
#  with logic to address division by zero when revenue is zero
# ===================================================================.

debt_to_income_calc = np.where(
# IF 
    # NOTE: Flowchart and Pseudocode submitted in Task 1 conflict 
    #       with use of == and <=. I used == here as the intention is to
    #       prevent divide by zero errors
    df['Total Revenue'] == 0,
# THEN
    np.nan,
# ELSE
    df['Total Long-term Debt'] / df['Total Revenue'])

debt_to_income = pd.DataFrame({'Debt to Income': debt_to_income_calc})

print(f"5.) {int((df['Total Revenue'] == 0).sum())} rows identified with zero Total Revenue and assigned nan")

# =================================================================.
# 6. Combine the debt-to-income ratio results 
#  with the original data frame
# =================================================================.

df = pd.concat([df, debt_to_income], axis=1)

df.to_csv('combined_data.csv', index=False)

print('6.) Debt to Income ratio added to original data frame and saved as combined_data.csv')