"""
QKN1 Task 3 — customized visualizations from Task 2 program outputs.

Reads the three CSV files written by the implemented program and saves four
figures used in the fund-manager report.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
OUTPUT_DIR = REPO_ROOT / "Task 2" / "output"
FIGURE_DIR = SCRIPT_DIR / "figures"

# ---------------------------------------------------------------------------
# Shared style
# ---------------------------------------------------------------------------
NAVY = "#1B4F72"
STEEL = "#2874A6"
CRIMSON = "#922B21"
AMBER = "#B9770E"
SLATE = "#2C3E50"
LIGHT = "#F4F6F7"
GRID = "#D5D8DC"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.labelcolor": SLATE,
        "axes.edgecolor": SLATE,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "xtick.color": SLATE,
        "ytick.color": SLATE,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.bbox": "tight",
        "savefig.dpi": 180,
    }
)


def _color_de(value: float) -> str:
    if value < 0:
        return CRIMSON
    if value >= 1:
        return AMBER
    return NAVY


def load_program_results() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    combined = pd.read_csv(OUTPUT_DIR / "combined_data.csv")
    negative = pd.read_csv(OUTPUT_DIR / "negative_debt_to_equity.csv")
    stats = (
        combined.groupby("Business State", sort=True)
        .agg(
            n=("Business ID", "count"),
            mean_de=("Debt to Equity", "mean"),
            median_de=("Debt to Equity", "median"),
            min_de=("Debt to Equity", "min"),
            max_de=("Debt to Equity", "max"),
            mean_dti=("DebtToIncome", "mean"),
            median_dti=("DebtToIncome", "median"),
        )
        .reset_index()
    )
    return combined, negative, stats


def figure_1_mean_de_by_state(stats: pd.DataFrame, dest: Path) -> None:
    """Highest and lowest state-level mean Debt-to-Equity (from stats_by_state)."""
    ordered = stats.sort_values("mean_de")
    low = ordered.head(12)
    high = ordered.tail(12)

    fig, axes = plt.subplots(1, 2, figsize=(10.6, 6.4), sharex=False)
    fig.suptitle(
        "Mean Debt-to-Equity by State: Lowest and Highest Averages",
        color=SLATE,
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )

    panels = [
        (axes[0], low, "Twelve states with the lowest mean Debt to Equity"),
        (axes[1], high, "Twelve states with the highest mean Debt to Equity"),
    ]

    for ax, frame, title in panels:
        frame = frame.sort_values("mean_de")
        colors = [_color_de(v) for v in frame["mean_de"]]
        ax.barh(
            frame["Business State"],
            frame["mean_de"],
            color=colors,
            edgecolor="white",
            height=0.72,
        )
        ax.axvline(0, color=SLATE, linewidth=0.8, linestyle="-")
        ax.set_title(title, fontsize=9.5, fontweight="regular", loc="left", pad=8)
        ax.set_xlabel("Mean Debt to Equity")
        ax.grid(axis="x", color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        values = frame["mean_de"].to_numpy()
        left_pad = max(1.15, abs(values.min()) * 0.22)
        right_pad = max(1.6, abs(values.max()) * 0.22)
        ax.set_xlim(min(0.0, values.min()) - left_pad, max(0.0, values.max()) + right_pad)

        for y, value, n in zip(
            range(len(frame)), frame["mean_de"], frame["n"], strict=True
        ):
            label = f"{value:.2f}  (n={int(n)})"
            if value < 0:
                ax.text(
                    value - 0.08,
                    y,
                    label,
                    va="center",
                    ha="right",
                    fontsize=7.5,
                    color=SLATE,
                )
            else:
                ax.text(
                    value + 0.08,
                    y,
                    label,
                    va="center",
                    ha="left",
                    fontsize=7.5,
                    color=SLATE,
                )

    legend = [
        Patch(facecolor=CRIMSON, edgecolor="none", label="Mean below 0"),
        Patch(facecolor=NAVY, edgecolor="none", label="Mean between 0 and 1"),
        Patch(facecolor=AMBER, edgecolor="none", label="Mean at or above 1"),
    ]
    fig.legend(
        handles=legend,
        loc="lower center",
        ncol=3,
        frameon=False,
        fontsize=8.5,
        bbox_to_anchor=(0.5, -0.02),
    )
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    fig.savefig(dest)
    plt.close(fig)


def figure_2_negative_de(negative: pd.DataFrame, dest: Path) -> None:
    """The seven businesses selected by the negative Debt-to-Equity filter."""
    frame = negative.copy()
    frame["label"] = (
        frame["Business State"].astype(str)
        + "  ·  "
        + frame["Business ID"].astype(str)
    )
    # Most negative at the top of the chart.
    frame = frame.sort_values("Debt to Equity", ascending=False)

    fig, ax = plt.subplots(figsize=(10.6, 5.4))
    ax.barh(
        frame["label"],
        frame["Debt to Equity"],
        color=CRIMSON,
        edgecolor="white",
        height=0.62,
    )
    ax.axvline(0, color=SLATE, linewidth=0.9)
    ax.set_title(
        "Businesses with Negative Debt to Equity",
        color=SLATE,
        pad=10,
    )
    ax.set_xlabel("Debt to Equity")
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xlim(frame["Debt to Equity"].min() - 0.95, 0.12)

    for y, value in enumerate(frame["Debt to Equity"]):
        ax.text(
            value - 0.06,
            y,
            f"{value:.2f}",
            va="center",
            ha="right",
            fontsize=8.5,
            color=SLATE,
            fontweight="bold",
        )

    fig.text(
        0.99,
        0.01,
        "Source: negative_debt_to_equity.csv  ·  7 of 156 businesses",
        ha="right",
        va="bottom",
        fontsize=8,
        color=SLATE,
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(dest)
    plt.close(fig)


def figure_3_dti_distribution(combined: pd.DataFrame, dest: Path) -> None:
    """Histogram of the calculated Debt-to-Income ratio."""
    defined = combined["DebtToIncome"].dropna()
    undefined_count = int(combined["DebtToIncome"].isna().sum())
    mean_dti = float(defined.mean())
    median_dti = float(defined.median())

    fig, ax = plt.subplots(figsize=(10.6, 5.4))
    bins = np.linspace(0, max(defined.max(), 1.0), 19)
    ax.hist(defined, bins=bins, color=STEEL, edgecolor="white", linewidth=0.6)
    ax.axvline(median_dti, color=AMBER, linewidth=1.8, linestyle="--", label=f"Median = {median_dti:.2f}")
    ax.axvline(mean_dti, color=CRIMSON, linewidth=1.8, linestyle="-", label=f"Mean = {mean_dti:.2f}")

    ax.set_title("Distribution of Calculated Debt-to-Income Ratios", color=SLATE, pad=10)
    ax.set_xlabel("Debt-to-Income  (Total Long-term Debt ÷ Total Revenue)")
    ax.set_ylabel("Number of businesses")
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, loc="upper right")

    note = (
        f"Defined ratios: {len(defined)}\n"
        f"Not Defined (revenue = 0): {undefined_count}\n"
        f"Highest defined ratio: {defined.max():.2f}"
    )
    ax.text(
        0.98,
        0.62,
        note,
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=8.5,
        color=SLATE,
        bbox={"boxstyle": "round,pad=0.45", "facecolor": LIGHT, "edgecolor": GRID},
    )
    fig.tight_layout()
    fig.savefig(dest)
    plt.close(fig)


def figure_4_de_vs_dti(
    combined: pd.DataFrame, negative: pd.DataFrame, dest: Path
) -> None:
    """Scatter of original Debt to Equity versus calculated Debt-to-Income."""
    plot_df = combined.dropna(subset=["DebtToIncome"]).copy()
    neg_ids = set(negative["Business ID"])
    is_neg = plot_df["Business ID"].isin(neg_ids)
    typical = plot_df.loc[~is_neg]
    flagged = plot_df.loc[is_neg]

    fig, ax = plt.subplots(figsize=(10.6, 6.0))
    ax.scatter(
        typical["Debt to Equity"],
        typical["DebtToIncome"],
        s=36,
        c=NAVY,
        alpha=0.75,
        edgecolors="white",
        linewidths=0.4,
        label="Businesses with Debt to Equity ≥ 0",
        zorder=2,
    )
    ax.scatter(
        flagged["Debt to Equity"],
        flagged["DebtToIncome"],
        s=70,
        c=CRIMSON,
        marker="D",
        edgecolors="white",
        linewidths=0.5,
        label="Negative Debt to Equity (program filter)",
        zorder=3,
    )
    ax.axvline(0, color=SLATE, linewidth=0.8, linestyle=":")
    ax.axhline(0, color=SLATE, linewidth=0.8, linestyle=":")
    ax.set_xlim(
        plot_df["Debt to Equity"].min() - 2.4,
        plot_df["Debt to Equity"].max() + 2.6,
    )

    # Label a few points that drive the story without crowding the plot.
    far_right = plot_df.nlargest(2, "Debt to Equity")
    extra = [
        (int(row["Business ID"]), (6, 12 if i == 0 else -16))
        for i, (_, row) in enumerate(far_right.iterrows())
    ]
    annotations = [
        (13752052013, (10, 8)),
        (14535932013, (10, 16)),
        (12826482013, (12, 8)),
        *extra,
    ]
    id_to_row = plot_df.set_index("Business ID")
    for biz_id, xytext in annotations:
        if biz_id not in id_to_row.index:
            continue
        row = id_to_row.loc[biz_id]
        ax.annotate(
            f"{row['Business State']}\n{biz_id}",
            xy=(row["Debt to Equity"], row["DebtToIncome"]),
            xytext=xytext,
            textcoords="offset points",
            fontsize=7,
            color=SLATE,
            ha="left",
            arrowprops={"arrowstyle": "-", "color": GRID, "lw": 0.8},
        )

    ax.set_title(
        "Debt to Equity Compared with Calculated Debt-to-Income",
        color=SLATE,
        pad=10,
    )
    ax.set_xlabel("Debt to Equity  (original field)")
    ax.set_ylabel("Debt-to-Income  (calculated by the program)")
    ax.grid(color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(
        loc="upper right",
        frameon=False,
        fontsize=8.5,
        handles=[
            Line2D(
                [0],
                [0],
                marker="o",
                color="none",
                markerfacecolor=NAVY,
                markeredgecolor="white",
                markersize=7,
                label="Businesses with Debt to Equity ≥ 0",
            ),
            Line2D(
                [0],
                [0],
                marker="D",
                color="none",
                markerfacecolor=CRIMSON,
                markeredgecolor="white",
                markersize=8,
                label="Negative Debt to Equity (program filter)",
            ),
        ],
    )
    fig.tight_layout()
    fig.savefig(dest)
    plt.close(fig)


def main() -> None:
    FIGURE_DIR.mkdir(exist_ok=True)
    combined, negative, stats = load_program_results()

    print(f"combined_data: {combined.shape[0]} rows, {combined['Business State'].nunique()} states")
    print(f"negative Debt to Equity: {len(negative)} businesses")
    print(f"DebtToIncome defined: {combined['DebtToIncome'].notna().sum()}")
    print(f"DebtToIncome Not Defined: {combined['DebtToIncome'].isna().sum()}")
    print(f"DebtToIncome mean={combined['DebtToIncome'].mean():.4f}  median={combined['DebtToIncome'].median():.4f}")

    dests = {
        "fig1": FIGURE_DIR / "fig1_mean_debt_to_equity_by_state.png",
        "fig2": FIGURE_DIR / "fig2_negative_debt_to_equity.png",
        "fig3": FIGURE_DIR / "fig3_debt_to_income_distribution.png",
        "fig4": FIGURE_DIR / "fig4_debt_to_equity_vs_debt_to_income.png",
    }
    figure_1_mean_de_by_state(stats, dests["fig1"])
    figure_2_negative_de(negative, dests["fig2"])
    figure_3_dti_distribution(combined, dests["fig3"])
    figure_4_de_vs_dti(combined, negative, dests["fig4"])

    for name, path in dests.items():
        print(f"wrote {name}: {path}")


if __name__ == "__main__":
    main()
