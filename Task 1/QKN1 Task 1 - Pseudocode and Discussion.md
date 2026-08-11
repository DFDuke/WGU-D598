# QKN1 Task 1: Program Planning (Part 1)

**Analytics Programming — D598**

---

## Part A: Flowchart

The flowchart is provided as a separate file, created in draw.io (diagrams.net):

- `QKN1 Task 1 Flowchart.drawio` — editable source (open at app.diagrams.net)
- `QKN1 Task 1 Flowchart.svg` — rendered image for embedding

> **When submitting:** open the `.drawio` file in draw.io, then use **File → Export as → PNG/PDF** and paste the exported image into your Word document under this heading. Standard flowchart symbols are used throughout: rounded terminators (Start/End), rectangles (processes), diamonds (decisions), and parallelograms (input/output).

---

## Part B: Pseudocode

```text
BEGIN ProgramPlanning

    // ---------- 1. Input ----------
    READ data set from source file into dataFrame
        (156 businesses; fields: Business ID, Business State,
         Total Long-term Debt, Total Equity, Debt to Equity,
         Total Liabilities, Total Revenue)

    // ---------- 2. Identify and handle duplicate rows ----------
    duplicateRows <- FIND rows in dataFrame that are exact duplicates
    IF count(duplicateRows) > 0 THEN
        REMOVE duplicate rows from dataFrame, keeping the first occurrence
    END IF

    // ---------- 3. Descriptive statistics by state ----------
    numericVariables <- [Total Long-term Debt, Total Equity,
                         Debt to Equity, Total Liabilities, Total Revenue]
        // Business ID is an identifier, not a numeric analysis variable

    grouped <- GROUP dataFrame BY Business State
    statsByState <- empty table

    FOR EACH state IN grouped DO
        FOR EACH variable IN numericVariables DO
            statsByState[state][variable].mean   <- MEAN(state[variable])
            statsByState[state][variable].median <- MEDIAN(state[variable])
            statsByState[state][variable].min    <- MIN(state[variable])
            statsByState[state][variable].max    <- MAX(state[variable])
        END FOR
    END FOR

    STORE statsByState   // saved/output for later use

    // ---------- 4. Identify negative Debt to Equity ----------
    negativeDebtToEquity <- SELECT rows FROM dataFrame
                            WHERE Debt to Equity < 0
    STORE negativeDebtToEquity

    // ---------- 5. Debt-to-income ratio (handle divide-by-zero) ----------
    FOR EACH business IN dataFrame DO
        IF business.Total Revenue = 0 THEN
            business.DebtToIncome <- NOT DEFINED   // avoid division by zero
        ELSE
            business.DebtToIncome <-
                business.Total Long-term Debt / business.Total Revenue
        END IF
    END FOR

    // ---------- 6. Combine results with original data set ----------
    combinedData <- dataFrame WITH new column DebtToIncome appended

    // ---------- 7. Output ----------
    OUTPUT combinedData
    OUTPUT statsByState
    OUTPUT negativeDebtToEquity

END ProgramPlanning
```

---

## Part C: Relationship Between the Flowchart and Pseudocode

### C1. Logic behind the flowchart and pseudocode

The program is designed as a single, linear data-processing pipeline that moves the fund
data from **input** to **output** through six analytical stages, in the exact order the
scenario requires. Both artifacts describe the same logic; the flowchart shows it visually
and the pseudocode expresses it in structured, language-neutral statements.

The logic proceeds as follows:

1. **Input.** The program begins at the Start terminator and reads the equity-fund data
   set (156 businesses and seven fields) into memory. This is the single source of data
   for every downstream step, so it must occur first.

2. **Data cleaning (decision).** Before any calculation, the program scans for duplicate
   rows. A **decision symbol** ("Duplicate rows found?") controls the flow: if duplicates
   exist, they are removed (keeping the first occurrence) so that no business is
   double-counted in the statistics; if none exist, the flow continues directly. Both
   branches merge before the next step, which keeps the remaining logic identical
   regardless of the outcome.

3. **Descriptive statistics by state.** The program isolates the five numeric variables
   (Business ID is excluded because it is an identifier), groups the records by
   Business State, and computes the mean, median, minimum, and maximum for each variable
   within each state. These results are stored so they can be reported in Task 2.

4. **Negative Debt-to-Equity check.** The program flags every business whose
   Debt to Equity value is below zero and stores that subset, giving the fund managers a
   quick view of businesses with unusual capital structures.

5. **Debt-to-income ratio with divide-by-zero handling (decision).** For each business,
   a second **decision symbol** tests whether Total Revenue equals zero. This is the
   required guard condition: dividing by zero is undefined, so when revenue is zero the
   ratio is set to "Not Defined" rather than being calculated; otherwise the program
   computes Total Long-term Debt ÷ Total Revenue. A loop repeats this test for every
   business in the data set.

6. **Combine and output.** The newly calculated Debt-to-Income values are appended as a
   column to the original data set, and the program outputs the combined data set, the
   per-state statistics, and the negative Debt-to-Equity list before reaching the End
   terminator.

Together, the two artifacts represent the program's logic at complementary levels of
detail. The flowchart communicates *sequence and control flow* — where the program
branches, where a loop repeats, and where paths merge — using standard flowchart symbols
(ISO, 1985). The pseudocode communicates the *operations and conditions* in a form that
maps almost line-for-line to real code, making the same logic precise and unambiguous.
Reading them side by side, a developer can see both the shape of the algorithm and the
exact steps it performs.

### C2. How the pseudocode relates to the flowchart and supports the program's logic

The pseudocode is a direct textual translation of the flowchart, and each is organized so
that the two can be followed together:

- **Same sequence.** The seven numbered comment blocks in the pseudocode
  (Input → Duplicates → Statistics → Negative check → Debt-to-Income → Combine → Output)
  correspond one-to-one, top to bottom, with the symbols in the flowchart. Following the
  arrows in the flowchart traces the same path as reading the pseudocode from `BEGIN` to
  `END`.

- **Decisions become conditionals.** Each diamond in the flowchart appears as an
  `IF … THEN … ELSE` in the pseudocode. The "Duplicate rows found?" diamond becomes the
  `IF count(duplicateRows) > 0` block, and the "Total Revenue = 0?" diamond becomes the
  `IF business.Total Revenue = 0` guard that prevents division by zero.

- **Loops become iteration.** The "For each business" loop and its return arrow in the
  flowchart are expressed as the `FOR EACH business IN dataFrame` construct, and the
  per-state statistics loop is expressed as nested `FOR EACH` blocks.

- **Input/output symbols become read/store/output statements.** The parallelograms map to
  the `READ`, `STORE`, and `OUTPUT` lines, so the data entering and leaving the program is
  explicit in both artifacts.

Because every symbol in the flowchart has a matching statement in the pseudocode, the two
artifacts reinforce each other and reduce the chance of a logic gap. The flowchart makes
the control flow easy to verify at a glance, while the pseudocode makes each operation and
condition concrete. This alignment is what allows the plan to guide the actual program in
Task 2: a developer can implement the pseudocode step by step and use the flowchart to
confirm that the branching, looping, and divide-by-zero handling behave as intended.

---

## Part D: Sources

International Organization for Standardization. (1985). *ISO 5807:1985 — Information
processing — Documentation symbols and conventions for data, program and system
flowcharts, program network charts and system resources charts.* International
Organization for Standardization.

JGraph Ltd. (n.d.). *draw.io (diagrams.net) [Computer software].* https://www.drawio.com

> *Note:* The program logic, flowchart, and pseudocode in this submission are the
> learner's original work. Per the task instructions, citations are provided only for the
> external material that is referenced — the standard flowchart-symbol conventions
> (ISO, 1985) and the diagramming tool used to produce Part A.
