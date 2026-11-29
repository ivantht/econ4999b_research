"""Reproduce the paper's country-level correlation plots with larger labels."""

from pathlib import Path
import runpy

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as patheffects
import numpy as np
import pandas as pd
from matplotlib.transforms import Bbox

ROOT = Path(__file__).resolve().parent.parent
PANEL = ROOT / "cleaned" / "replication_cleaned" / "country_month.csv"
OUTPUT = ROOT / "doc" / "paper_figures"
ASPECTS = [
    ("wgi_va", "Voice and accountability", "va"),
    ("wgi_pv", "Political stability", "pv"),
    ("wgi_ge", "Government effectiveness", "ge"),
    ("wgi_rq", "Regulatory quality", "rq"),
    ("wgi_rl", "Rule of law", "rl"),
    ("wgi_cc", "Control of corruption", "cc"),
]
EXPECTED = {
    "reer": [0.484, 0.407, 0.260, 0.360, 0.381, 0.331],
    "inflow": [-0.633, -0.321, -0.401, -0.546, -0.478, -0.416],
}


def main():
    monthly = pd.read_csv(PANEL, parse_dates=["date"])
    monthly["year"] = monthly["date"].dt.year
    columns = [column for column, _, _ in ASPECTS]
    wgi = monthly[monthly["year"].isin([2000, *range(2002, 2024)])]
    wgi = wgi.groupby(["country", "year"])[columns].mean()
    averages = wgi.groupby("country").mean()

    sample = monthly[(monthly["group"] == "Emerging") & monthly["year"].between(2001, 2023)]
    annual = sample.groupby(["country", "year"]).agg(
        gpr=("gpr_z", "mean"),
        gpr_count=("gpr_z", "count"),
        reer=("d_log_reer", "sum"),
        reer_count=("d_log_reer", "count"),
    )
    annual = annual[(annual["gpr_count"] == 12) & (annual["reer_count"] == 12)]
    if not (annual.groupby("country").size() == 23).all():
        raise ValueError("REER correlations require 23 complete years per country")
    reer = annual.groupby("country").apply(lambda rows: rows["gpr"].corr(rows["reer"]))

    source = runpy.run_path(str(ROOT / "output" / "plot_portfolio_inflow_gpr_wgi_correlation.py"))
    portfolio_correlations = source["portfolio_correlations"]
    portfolio_correlations.__globals__["PANEL"] = PANEL
    inflow = pd.Series({country: item["r"] for country, item in portfolio_correlations().items()})

    for kind, values, expected_count in [("reer", reer, 15), ("inflow", inflow, 14)]:
        if len(values) != expected_count or values.isna().any():
            raise ValueError(f"{kind}: unexpected country coverage")
        for (column, label, slug), expected in zip(ASPECTS, EXPECTED[kind]):
            x = averages.loc[values.index, column]
            correlation = x.corr(values)
            if not np.isclose(correlation, expected, atol=0.0005):
                raise ValueError(f"{kind} {label}: correlation {correlation} differs from {expected}")
            OUTPUT.mkdir(parents=True, exist_ok=True)
            plot(x, values, label, kind, correlation, OUTPUT / f"{kind}_{slug}.png")
            print(f"{kind} {label}: {correlation:.3f}")


def plot(x, y, label, kind, correlation, destination):
    fig, ax = plt.subplots(figsize=(6.5, 3.5), dpi=220)
    ax.update_datalim(np.column_stack((x, y)))
    slope, intercept = np.polyfit(x, y, 1)
    line = np.linspace(x.min(), x.max(), 100)
    ax.plot(line, intercept + slope * line, color="#888888", linewidth=1)
    ax.axhline(0, color="#dddddd", linewidth=0.7)
    ax.grid(True, color="#eeeeee")
    ax.margins(x=0.20, y=0.30)
    ax.set_title(f"{label} (r = {correlation:.3f})", fontsize=13)
    ax.set_xlabel("Country average WGI", fontsize=12)
    ax.set_ylabel("Annual GPR–REER correlation" if kind == "reer" else
                  "Annual GPR–inflow correlation", fontsize=12)
    ax.tick_params(labelsize=11)
    fig.tight_layout()
    fig.canvas.draw()

    renderer = fig.canvas.get_renderer()
    points = ax.transData.transform(np.column_stack((x, y)))
    point_boxes = [Bbox.from_extents(px - 3, py - 3, px + 3, py + 3) for px, py in points]
    occupied = []
    offsets = [(dx, dy) for dx in (0, -6, 6, -12, 12, -18, 18, -24, 24, -30, 30, -36, 36, -42, 42, -48, 48)
               for dy in (0, -6, 6, -12, 12, -18, 18, -24, 24, -30, 30, -36, 36, -42, 42, -48, 48)]
    for index, (country, x_value, y_value) in enumerate(zip(x.index, x, y)):
        text = ax.annotate(country, (x_value, y_value), xytext=(0, 0),
                           textcoords="offset points", fontsize=8.5,
                           ha="center", va="center",
                           color="#c64609" if kind == "reer" else "#1f4e79")
        best = None
        for dx, dy in offsets:
            text.set_position((dx, dy))
            box = text.get_window_extent(renderer).expanded(1.05, 1.1)
            outside = not (ax.bbox.contains(box.x0, box.y0) and ax.bbox.contains(box.x1, box.y1))
            overlap = sum(box.overlaps(other) for other in occupied)
            overlap += sum(box.overlaps(other) for i, other in enumerate(point_boxes) if i != index)
            score = (outside, overlap, dx * dx + dy * dy)
            if best is None or score < best[0]:
                best = (score, dx, dy, box)
        _, dx, dy, box = best
        text.set_position((dx, dy))
        occupied.append(box)
        text.set_path_effects([patheffects.withStroke(linewidth=2.5, foreground="white")])
    fig.savefig(destination)
    plt.close(fig)


if __name__ == "__main__":
    main()
