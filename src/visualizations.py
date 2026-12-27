"""Save charts based on the aggregated PySpark results."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_bar_chart(labels, values, title, xlabel, ylabel, filename, colors, precision=0):
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, values, color=colors, width=0.6)
    ax.set_title(title, fontsize=15, pad=15)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(values, default=1) * 1.15)
    ax.bar_label(bars, fmt=f"%.{precision}f", padding=4)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)


def save_charts(distribution, by_type, high_alcohol, low_alcohol, img_dir="img"):
    """Create the three charts from the computed averages and counts."""
    folder = Path(img_dir)
    folder.mkdir(parents=True, exist_ok=True)

    distribution = sorted(distribution)
    save_bar_chart(
        [str(score) for score, _ in distribution],
        [count for _, count in distribution],
        "Wine quality score distribution", "Quality score", "Number of samples",
        folder / "quality_distribution.png", "#4377a8",
    )

    type_values = dict(by_type)
    save_bar_chart(
        ["Red", "White"], [type_values["red"], type_values["white"]],
        "Average alcohol content by wine type", "Wine type", "Alcohol (% vol.)",
        folder / "alcohol_by_type.png", ["#a04458", "#d0ad64"], 2,
    )

    save_bar_chart(
        ["Low (≤ 4)", "High (≥ 7)"], [low_alcohol, high_alcohol],
        "Average alcohol content by quality group", "Quality group", "Alcohol (% vol.)",
        folder / "alcohol_by_quality.png", ["#8796a5", "#4377a8"], 2,
    )
