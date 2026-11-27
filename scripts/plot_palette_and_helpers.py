#!/usr/bin/env python3
"""
Publication-grade color palettes, physical sizing helpers, and annotation utilities
for COMAP MCM/ICM & APMCM mathematical modeling papers.
"""

from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt

# Curated colorblind-safe Nature NPG / Science AAAS / Contest palettes
PALETTES = {
    "npg_classic": [
        "#1B365D",  # Deep Navy (Primary / Ours)
        "#E64B35",  # Vermilion Coral (Highlight / Shock)
        "#00A087",  # Emerald Teal (Secondary Model)
        "#3C5488",  # Royal Slate
        "#F39B7F",  # Warm Salmon
        "#8491B4",  # Muted Periwinkle
        "#7E6148",  # Earth Umber
        "#595959",  # Neutral Baseline Grey
    ],
    "modern_contest": [
        "#1E3A8A",  # Indigo Blue
        "#0D9488",  # Teal
        "#D97706",  # Warm Amber
        "#DC2626",  # Crimson Alert
        "#7C3AED",  # Violet
        "#475569",  # Slate Grey
    ],
}

TEXTWIDTH_IN = 6.5  # Standard 1.0-inch margin textwidth on A4/Letter


def apply_mcm_style(palette: str = "npg_classic") -> list[str]:
    """Apply the MCM publication style sheet and return the active hex color list."""
    style_path = (
        Path(__file__).resolve().parent.parent
        / "resources"
        / "plot-styles"
        / "mcm_publication.mplstyle"
    )
    if style_path.exists():
        plt.style.use(str(style_path))
    colors = PALETTES.get(palette, PALETTES["npg_classic"])
    plt.rcParams["axes.prop_cycle"] = plt.cycler(color=colors)
    return colors


def add_panel_label(ax, label: str, x: float = -0.12, y: float = 1.08) -> None:
    """Add crisp '(a)', '(b)', '(c)' panel index in upper-left of subplot."""
    ax.text(
        x,
        y,
        label,
        transform=ax.transAxes,
        fontsize=9.8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color="#0F172A",
    )


def annotate_callout(
    ax,
    text: str,
    xy: tuple[float, float],
    xytext: tuple[float, float],
    accent_color: str = "#1B365D",
) -> None:
    """Draw a clean publication callout pill with a curved arrow."""
    ax.annotate(
        text,
        xy=xy,
        xytext=xytext,
        fontsize=7.6,
        color="#1E293B",
        bbox=dict(
            boxstyle="round,pad=0.28",
            facecolor="white",
            edgecolor=accent_color,
            linewidth=0.8,
            alpha=0.95,
        ),
        arrowprops=dict(
            arrowstyle="-|>,head_width=0.22,head_length=0.38",
            color=accent_color,
            lw=0.9,
            connectionstyle="arc3,rad=0.15",
        ),
    )


def save_pub_figure(fig, stem_path: str | Path, dpi: int = 300) -> tuple[Path, Path]:
    """Export both sharp vector PDF (for LaTeX) and 300-DPI PNG (for visual QA)."""
    stem = Path(stem_path)
    stem.parent.mkdir(parents=True, exist_ok=True)
    pdf_path = stem.with_suffix(".pdf")
    png_path = stem.with_suffix(".png")
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(png_path, format="png", dpi=dpi, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)
    return pdf_path, png_path
