# QKN1 Task 2 — Program Implementation (Part 2)

**Analytics Programming — D598**

Python implementation of the data analysis pipeline planned in Task 1 (flowchart and pseudocode).

## What the program does

1. **Input** — Loads `QKN1 Program Implementation Data Set.xlsx` into a pandas data frame  
2. **Duplicates** — Identifies exact duplicate rows and removes them (keeps first occurrence)  
3. **Descriptive statistics** — Groups by `Business State` and computes mean, median, min, and max for the five numeric variables; stores results as a new data frame  
4. **Negative Debt to Equity** — Selects businesses where `Debt to Equity < 0`  
5. **Debt-to-Income** — Calculates `Total Long-term Debt / Total Revenue`, setting the ratio to Not Defined (`NaN`) when revenue is zero  
6. **Combine** — Appends `DebtToIncome` to the original data frame  
7. **Output** — Prints summaries and writes CSV files to `output/`

## Requirements

Managed from the **repository root** with [uv](https://docs.astral.sh/uv/) and **Python 3.11.7**.

```powershell
# From repo root (C:\WGU\WGU-D598)
uv sync
```

Dependencies are declared in `pyproject.toml` and locked in `uv.lock` (not this folder’s old `requirements.txt`).

## How to run

From the repository root:

```powershell
uv run python "Task 2/qkn1_task2_program_implementation.py"
```

Or with the project venv activated:

```powershell
.venv\Scripts\Activate.ps1
python "Task 2/qkn1_task2_program_implementation.py"
```

The Excel data file must remain in the same directory as the script.

## Output files

| File | Description |
|------|-------------|
| `output/combined_data.csv` | Original data plus `DebtToIncome` column |
| `output/stats_by_state.csv` | Grouped mean / median / min / max by state |
| `output/negative_debt_to_equity.csv` | Rows with negative Debt to Equity |

## Submission notes (WGU)

- Upload this complete program (script + data set, or script with data path as used in your lab) to the **WGU GitLab Repository**.  
- Submit the **repository link** in the Assessments area of the Student Portal.  
- Screenshots alone are not sufficient.  
- Cite third-party sources in code comments only if material is quoted, paraphrased, or adapted; original learner code does not require citation.

## Sources

No external code templates or third-party sources were adapted for this program. Analysis uses the pandas and NumPy libraries as standard tools.
