"""
Build the QKN1 Task 3 Word report from the program explanation and figures.
"""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
FIGURE_DIR = SCRIPT_DIR / "figures"
OUT_GROK = SCRIPT_DIR / "QKN1_Task3_Program_Analysis_and_Communication.docx"
OUT_SUBMIT = SCRIPT_DIR.parent / "QKN1 Task 3 Program Analysis and Communication.docx"

NAVY = RGBColor(0x1B, 0x4F, 0x72)
SLATE = RGBColor(0x2C, 0x3E, 0x50)
BLACK = RGBColor(0x00, 0x00, 0x00)
MUTED = RGBColor(0x5D, 0x6D, 0x7E)

CONTENT_WIDTH_IN = 6.5
FIGURES = {
    "fig1": FIGURE_DIR / "fig1_mean_debt_to_equity_by_state.png",
    "fig2": FIGURE_DIR / "fig2_negative_debt_to_equity.png",
    "fig3": FIGURE_DIR / "fig3_debt_to_income_distribution.png",
    "fig4": FIGURE_DIR / "fig4_debt_to_equity_vs_debt_to_income.png",
}


def set_run_font(run, *, name="Arial", size=12, bold=False, italic=False, color=BLACK):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color


def add_bottom_border(paragraph, color="1B4F72", size="12"):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")

    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "

    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_char_begin)
    run._r.append(instr)
    run._r.append(fld_char_end)
    set_run_font(run, size=9, color=MUTED)


def configure_styles(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(12)
    normal.font.color.rgb = BLACK
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE

    for style_name, size, before, after in (
        ("Heading 1", 16, 18, 8),
        ("Heading 2", 13, 14, 6),
        ("Heading 3", 12, 10, 4),
    ):
        style = doc.styles[style_name]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = NAVY
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.15


def add_body(doc: Document, text: str, *, first_line_indent=True, space_after=8):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    if first_line_indent:
        p.paragraph_format.first_line_indent = Inches(0.3)
    run = p.add_run(text)
    set_run_font(run, size=12)
    return p


def add_mixed(doc: Document, parts, *, first_line_indent=True, space_after=8):
    """parts: list of (text, kwargs for set_run_font / italic)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    if first_line_indent:
        p.paragraph_format.first_line_indent = Inches(0.3)
    for text, opts in parts:
        run = p.add_run(text)
        set_run_font(run, **opts)
    return p


def add_caption(doc: Document, text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.first_line_indent = Inches(0)
    run = p.add_run(text)
    set_run_font(run, size=10, italic=True, color=SLATE)
    return p


def add_image(doc: Document, path: Path, max_width=CONTENT_WIDTH_IN, max_height=7.4):
    with Image.open(path) as img:
        width_px, height_px = img.size
    aspect = height_px / width_px
    width = max_width
    height = width * aspect
    if height > max_height:
        height = max_height
        width = height / aspect

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.first_line_indent = Inches(0)
    run = p.add_run()
    run.add_picture(str(path), width=Inches(width), height=Inches(height))
    return p


def add_reference(doc: Document, text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    set_run_font(run, size=12)
    return p


def setup_header_footer(doc: Document) -> None:
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.header_distance = Inches(0.5)
    section.footer_distance = Inches(0.5)

    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hp.paragraph_format.space_after = Pt(4)
    run = hp.add_run("QKN1 Task 3: Program Analysis and Communication")
    set_run_font(run, size=9, color=NAVY)
    run2 = hp.add_run("    |    Analytics Programming \u2014 D598")
    set_run_font(run2, size=9, color=MUTED)
    add_bottom_border(hp, color="1B4F72", size="8")

    footer = section.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp.paragraph_format.space_before = Pt(4)
    run = fp.add_run("Page ")
    set_run_font(run, size=9, color=MUTED)
    add_page_number(fp)


def build() -> Path:
    for path in FIGURES.values():
        if not path.exists():
            raise FileNotFoundError(f"Missing figure: {path}")

    doc = Document()
    configure_styles(doc)
    setup_header_footer(doc)

    # Title block
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title.paragraph_format.space_after = Pt(2)
    title.paragraph_format.space_before = Pt(0)
    run = title.add_run("QKN1 Task 3: Program Analysis and Communication")
    set_run_font(run, size=20, bold=True, color=NAVY)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.LEFT
    subtitle.paragraph_format.space_after = Pt(2)
    run = subtitle.add_run("Report for Fund Managers")
    set_run_font(run, size=13, italic=True, color=SLATE)

    course = doc.add_paragraph()
    course.alignment = WD_ALIGN_PARAGRAPH.LEFT
    course.paragraph_format.space_after = Pt(10)
    run = course.add_run("Analytics Programming \u2014 D598  |  PRFA \u2014 QKN1")
    set_run_font(run, size=11, color=MUTED)
    add_bottom_border(course, color="1B4F72", size="12")

    # Introduction
    add_body(
        doc,
        (
            "This report explains how the implemented analysis program processes the "
            "equity-fund data set and presents four visualizations drawn from the "
            "program\u2019s results. The audience is the fund managers who requested "
            "both a clear account of the processing steps and a readable summary of "
            "what those steps reveal about the 156 businesses in the portfolio. The "
            "explanation in Section A follows the program that was planned in Task 1 "
            "and implemented in Task 2. The figures in Section B are built from the "
            "three files that program writes when it finishes."
        ),
        first_line_indent=False,
    )

    # ------------------------------------------------------------------
    # A. Program explanation
    # ------------------------------------------------------------------
    doc.add_heading("A. Program Explanation", level=1)
    add_body(
        doc,
        (
            "The implemented program is a Python script that follows the flowchart "
            "and pseudocode from Task 1. It uses pandas and NumPy to load the "
            "company data set, clean it, calculate the required statistics and "
            "ratios, and write three output files. The subsections below describe "
            "the major blocks of code, how those blocks carry out the Task 1 "
            "analysis, and how records move from the Excel input file to the "
            "finished outputs. The same program is available in the WGU GitLab "
            "repository submitted for Task 2."
        ),
        first_line_indent=False,
    )

    doc.add_heading("Major Sections of Code and Their Purposes", level=2)
    add_body(
        doc,
        (
            "The script is organized as seven numbered steps that match the Task 1 "
            "plan. Each step has a single purpose, so a reviewer can read the file "
            "from top to bottom and see the same sequence that appears in the "
            "flowchart."
        ),
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Input. ", {"size": 12, "bold": True}),
            (
                "The program locates QKN1 Program Implementation Data Set.xlsx and "
                "reads it into a pandas data frame with read_excel. After this step "
                "the working table contains 156 business records and the seven "
                "source fields: Business ID, Business State, Total Long-term Debt, "
                "Total Equity, Debt to Equity, Total Liabilities, and Total Revenue.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Data cleaning. ", {"size": 12, "bold": True}),
            (
                "The program counts exact duplicate rows with duplicated() and, if "
                "any exist, removes them with drop_duplicates(keep=\u201cfirst\u201d). "
                "The first copy of a repeated row is retained so that no business is "
                "counted twice in later calculations. On the official data set this "
                "check found no duplicates, so the frame was left unchanged.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Grouping and descriptive statistics. ", {"size": 12, "bold": True}),
            (
                "Five numeric fields are selected. Business ID is excluded because "
                "it is an identifier, not a financial measure. The program groups "
                "the remaining records by Business State and calculates the mean, "
                "median, minimum, and maximum of each field. The result is stored "
                "as a new data frame, stats_by_state, and written to CSV.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Filtering for negative Debt to Equity. ", {"size": 12, "bold": True}),
            (
                "The program selects every row where Debt to Equity is less than "
                "zero and stores that subset as negative_debt_to_equity. This list "
                "gives managers a direct view of businesses whose equity is negative "
                "or whose capital structure produces a negative ratio.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Debt-to-Income calculation. ", {"size": 12, "bold": True}),
            (
                "For each business the program computes Total Long-term Debt "
                "divided by Total Revenue. Before dividing, it tests whether Total "
                "Revenue equals zero. When revenue is zero, the ratio is set to Not "
                "Defined (a missing value, NaN) so the program never divides by "
                "zero. Otherwise the quotient is stored.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Combining results. ", {"size": 12, "bold": True}),
            (
                "The new Debt-to-Income values are appended to the working data "
                "frame as a column named DebtToIncome. The combined table keeps "
                "every original field and adds the calculated ratio.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("Output. ", {"size": 12, "bold": True}),
            (
                "The program prints a step-by-step summary to the console and "
                "writes three files: combined_data.csv (156 rows with the new "
                "ratio), stats_by_state.csv (one row of statistics for each of 40 "
                "states), and negative_debt_to_equity.csv (the seven businesses "
                "with a negative ratio).",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )

    doc.add_heading("How the Code Performs the Required Data Analysis", level=2)
    add_body(
        doc,
        (
            "Task 1 specified six analytical actions after input: handle "
            "duplicates, compute state-level descriptive statistics, identify "
            "businesses with negative Debt to Equity, calculate Debt-to-Income "
            "with a zero-revenue guard, combine the new ratio with the original "
            "data, and output the three result sets. The implemented program "
            "performs each of those actions in the same order."
        ),
        first_line_indent=False,
    )
    add_body(
        doc,
        (
            "Duplicate handling is the first decision in both the flowchart and "
            "the code. The branch that runs only when the duplicate count is "
            "greater than zero is the coded form of the flowchart diamond labeled "
            "\u201cDuplicate rows found?\u201d Because the official file contains "
            "no exact duplicates, the program reports that finding and continues "
            "with all 156 rows."
        ),
    )
    add_body(
        doc,
        (
            "The statistics step implements the nested \u201cfor each state / for "
            "each variable\u201d loop from the pseudocode with a single grouped "
            "aggregation: groupby(\u201cBusiness State\u201d) followed by "
            "mean, median, min, and max. The result is the stored table the plan "
            "required. That table is the source of Figure 1 in Section B."
        ),
    )
    add_body(
        doc,
        (
            "The negative Debt-to-Equity step is a direct filter: keep the row if "
            "Debt to Equity is less than zero. That condition is the same test "
            "written in the Task 1 pseudocode. Seven businesses meet it. That "
            "subset is the source of Figure 2."
        ),
    )
    add_body(
        doc,
        (
            "The Debt-to-Income step is the second flowchart decision. The code "
            "builds a Boolean mask for Total Revenue equal to zero and uses "
            "NumPy\u2019s where function to assign NaN on the true branch and the "
            "division on the false branch. Six businesses in the official file "
            "have zero revenue and therefore receive a Not Defined ratio. The "
            "remaining 150 ratios are the source of Figures 3 and 4."
        ),
    )
    add_body(
        doc,
        (
            "The combine and output steps match the last two blocks of the plan. "
            "The ratio column is attached to the original fields, and the three "
            "stored objects are written to disk. Nothing in the later steps "
            "overwrites the earlier stored results, so the state statistics, the "
            "negative-ratio list, and the combined business table can be used "
            "together."
        ),
    )

    doc.add_heading("How the Program Processes the Data from Input to Output", level=2)
    add_body(
        doc,
        (
            "Processing is linear. Every later step uses the data frame produced "
            "by the previous step, and the Excel file is read only once."
        ),
        first_line_indent=False,
    )
    add_body(
        doc,
        (
            "After the duplicate check, the cleaned frame is the only source used "
            "for statistics, filtering, and the ratio. State-level statistics are "
            "calculated on that cleaned frame and saved; they do not alter the "
            "business-level rows. The negative-ratio filter copies a subset of "
            "those same rows into a second table. The Debt-to-Income calculation "
            "adds one column to the cleaned business-level frame. The program then "
            "writes the combined business-level table, the state statistics table, "
            "and the negative-ratio list."
        ),
    )
    add_body(
        doc,
        (
            "In short, one input file becomes three coordinated outputs: a "
            "complete business table with the new ratio, a state summary of the "
            "five original numeric fields, and a watch list of businesses with "
            "negative Debt to Equity. Those three files are the source of the "
            "visualizations in Section B."
        ),
    )

    # ------------------------------------------------------------------
    # B. Visualizations
    # ------------------------------------------------------------------
    break_p = doc.add_paragraph()
    break_p.paragraph_format.space_before = Pt(0)
    break_p.paragraph_format.space_after = Pt(0)
    run = break_p.add_run()
    run.add_break(WD_BREAK.PAGE)

    doc.add_heading("B. Data Visualizations", level=1)
    add_mixed(
        doc,
        [
            (
                "The four figures below were created from the program\u2019s output "
                "files. They were produced digitally in Python. The output files "
                "were read with pandas (The pandas development team, 2024), and the "
                "charts were drawn with matplotlib (Hunter, 2007). These figures "
                "are digital charts; hand-drawn visualizations are not used. Each "
                "figure is followed by an explanation of how it was created and how "
                "it represents the program results.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )

    # Figure 1
    doc.add_heading("Figure 1. Mean Debt-to-Equity by State", level=2)
    add_image(doc, FIGURES["fig1"], max_height=4.6)
    add_caption(
        doc,
        "Figure 1. Twelve lowest and twelve highest state means from stats_by_state.",
    )
    add_mixed(
        doc,
        [
            ("How this visualization was created. ", {"size": 12, "bold": True}),
            (
                "The program\u2019s stats_by_state table already contains the mean "
                "Debt-to-Equity value for each of the 40 states. Those means were "
                "sorted, and the 12 lowest and 12 highest states were plotted as "
                "two horizontal bar panels so that the extremes are readable on "
                "one page. Bars below zero are shown in crimson, bars at or above "
                "1.0 in amber, and the remaining bars in navy. A vertical reference "
                "line marks a ratio of zero. Each bar is labeled with the mean and "
                "with the number of businesses in that state. Titles, axis labels, "
                "and a color legend were added so the chart can be read without "
                "returning to the spreadsheet.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("How it represents the program results. ", {"size": 12, "bold": True}),
            (
                "Figure 1 is a direct view of the grouped descriptive statistics "
                "required in Task 1 and stored by the program. Mean leverage is "
                "not uniform across the portfolio. Montana (\u22122.10), Washington "
                "(\u22120.22), and Utah (\u22120.15) have negative state means "
                "because one or more businesses in those states have negative "
                "equity. At the other end, South Carolina (10.18) and Pennsylvania "
                "(5.32) are pulled upward by individual businesses with very high "
                "Debt-to-Equity values. Most other states in the high group still "
                "sit between about 0.63 and 2.30. The sample sizes printed on the "
                "bars matter: South Carolina\u2019s mean is based on two businesses, "
                "while Texas (0.63) is based on 15. For fund managers, the chart "
                "flags states where average capital structure is unusual and where "
                "a single company may be dominating the state mean.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )

    # Figure 2
    doc.add_heading("Figure 2. Businesses with Negative Debt to Equity", level=2)
    add_image(doc, FIGURES["fig2"], max_height=3.9)
    add_caption(
        doc,
        "Figure 2. The seven businesses written to negative_debt_to_equity.csv.",
    )
    add_mixed(
        doc,
        [
            ("How this visualization was created. ", {"size": 12, "bold": True}),
            (
                "The program\u2019s negative_debt_to_equity.csv file lists the seven "
                "businesses that failed the Debt-to-Equity < 0 test. Each business "
                "is plotted as a horizontal bar. The label combines Business State "
                "and Business ID so a manager can find the same row in the output "
                "file. Bars are ordered from the most negative ratio at the top to "
                "the least negative at the bottom, and the numeric value is printed "
                "beside each bar.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("How it represents the program results. ", {"size": 12, "bold": True}),
            (
                "Figure 2 is the filtered watch list from Step 4 of the program. "
                "It does not summarize a state average; it shows the actual "
                "businesses the filter selected. Montana business 14535932013 has "
                "the most negative ratio (\u22124.28). Ohio business 934562013 "
                "combines a large negative ratio (\u22122.37) with a large balance "
                "sheet, including about $264 million in long-term debt and about "
                "\u2212$111 million in equity. California appears twice. New York "
                "business 14639722013 is only slightly below zero (\u22120.01) but "
                "is still captured because the program applies the stated rule "
                "without a further materiality cutoff. These seven records are the "
                "ones fund managers would review first if the concern is negative "
                "equity or an inverted capital structure.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )

    # Figure 3
    doc.add_heading("Figure 3. Distribution of Debt-to-Income", level=2)
    add_image(doc, FIGURES["fig3"], max_height=3.9)
    add_caption(
        doc,
        "Figure 3. Histogram of DebtToIncome from combined_data.csv, excluding Not Defined values.",
    )
    add_mixed(
        doc,
        [
            ("How this visualization was created. ", {"size": 12, "bold": True}),
            (
                "The program\u2019s combined_data.csv file includes the new "
                "DebtToIncome column. The six businesses with zero revenue have a "
                "missing (Not Defined) ratio and were excluded from the histogram, "
                "leaving 150 values. The histogram uses fixed-width bins from 0 to "
                "just above the largest defined ratio. Vertical lines mark the "
                "mean (0.32) and the median (0.15). An annotation box reports the "
                "count of defined ratios, the count of Not Defined ratios, and the "
                "highest defined value.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("How it represents the program results. ", {"size": 12, "bold": True}),
            (
                "Figure 3 shows the output of the Debt-to-Income calculation, "
                "including the effect of the zero-revenue rule. Most businesses "
                "cluster well below 0.50, so typical long-term debt is less than "
                "half of annual revenue. The mean (0.32) is higher than the median "
                "(0.15) because a small number of businesses have much larger "
                "ratios. The highest defined value is 4.46, which belongs to a "
                "Colorado business whose long-term debt is more than four times "
                "revenue. The six Not Defined cases are called out in the "
                "annotation rather than plotted as zero. That choice preserves the "
                "program\u2019s decision not to divide by zero and keeps those "
                "records from looking like they have no debt.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )

    # Figure 4
    doc.add_heading("Figure 4. Debt to Equity Compared with Debt-to-Income", level=2)
    add_image(doc, FIGURES["fig4"], max_height=4.4)
    add_caption(
        doc,
        "Figure 4. Each point is one business from combined_data.csv. Diamonds mark the negative-ratio filter.",
    )
    add_mixed(
        doc,
        [
            ("How this visualization was created. ", {"size": 12, "bold": True}),
            (
                "Figure 4 is a scatter plot built from combined_data.csv. Each "
                "point is one business with a defined Debt-to-Income value. The "
                "horizontal axis is the original Debt to Equity field. The vertical "
                "axis is the calculated Debt-to-Income ratio. Businesses that also "
                "appear in negative_debt_to_equity.csv are drawn as crimson "
                "diamonds; all other businesses are navy circles. A few extreme "
                "points are labeled with state and Business ID so they can be "
                "traced back to the output files.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )
    add_mixed(
        doc,
        [
            ("How it represents the program results. ", {"size": 12, "bold": True}),
            (
                "The scatter plot puts two program products on the same figure: "
                "the original leverage ratio and the newly calculated "
                "Debt-to-Income ratio. The two measures do not move in lockstep. "
                "Several businesses have modest Debt-to-Income values even when "
                "Debt to Equity is high. The seven negative-equity businesses sit "
                "to the left of zero on the horizontal axis. The far-right points "
                "are a Pennsylvania business (Debt to Equity about 15.5) and a "
                "South Carolina business (about 19.7). Those are the same outliers "
                "that raised those states\u2019 means in Figure 1, yet both have "
                "Debt-to-Income values below 0.40. The Colorado point at the top "
                "of the chart is the 4.46 Debt-to-Income case from Figure 3. "
                "Together with Figures 1 through 3, this chart lets managers see "
                "both the state-level summary and the individual businesses that "
                "drive it.",
                {"size": 12},
            ),
        ],
        first_line_indent=False,
    )

    # ------------------------------------------------------------------
    # C. Sources
    # ------------------------------------------------------------------
    doc.add_heading("C. Sources", level=1)
    add_body(
        doc,
        (
            "The program explanation and the interpretation of the four figures "
            "are original work based on the Task 1 plan, the Task 2 "
            "implementation, and the program output files. pandas (The pandas "
            "development team, 2024) was used to read those output files, and "
            "matplotlib (Hunter, 2007) was used to draw the figures. No other "
            "external content was quoted, paraphrased, or summarized."
        ),
        first_line_indent=False,
    )

    doc.add_heading("References", level=2)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run("Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. ")
    set_run_font(run, size=12)
    run = p.add_run("Computing in Science & Engineering, 9")
    set_run_font(run, size=12, italic=True)
    run = p.add_run("(3), 90\u201395. https://doi.org/10.1109/MCSE.2007.55")
    set_run_font(run, size=12)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(
        "The pandas development team. (2024). pandas-dev/pandas: Pandas "
        "[Computer software]. Zenodo. https://doi.org/10.5281/zenodo.3509134"
    )
    set_run_font(run, size=12)

    OUT_GROK.parent.mkdir(exist_ok=True)
    doc.save(OUT_GROK)
    doc.save(OUT_SUBMIT)
    return OUT_SUBMIT


if __name__ == "__main__":
    dest = build()
    print(f"wrote {dest}")
    print(f"wrote {OUT_GROK}")
