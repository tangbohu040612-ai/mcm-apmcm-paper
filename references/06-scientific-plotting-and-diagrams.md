# 06. Publication-Grade Scientific Plotting & Vector Schematics

## 1. The 1:1 Physical Canvas Scaling Law (Zero Blurry or Microscopic Text)

The most common visual flaw in student modeling papers is generating a huge figure (`figsize=(14, 9)` with `10pt` font) and shrinking it to `\textwidth` (`6.5 in`), which crushes axis text down to an unreadable `4.5pt`!

**Mandatory Sizing Table** (assuming standard `1.0 in` margins on Letter/A4, giving `\textwidth` $\approx 6.3\text{--}6.5\text{ in}$):

| Layout Target in LaTeX | Matplotlib `figsize` (inches) | LaTeX `\includegraphics` Width | Axis Label / Title `pt` | Tick / Legend `pt` |
| :--- | :--- | :--- | :--- | :--- |
| **Full-Width 1×3 Dashboard** | `(6.5, 2.35)` to `(6.5, 2.7)` | `width=\textwidth` | `9.0 pt` | `8.0 pt` |
| **Full-Width 1×2 Comparison** | `(6.5, 2.6)` to `(6.5, 3.0)` | `width=\textwidth` | `9.5 pt` | `8.5 pt` |
| **Full-Width 2×2 Grid** | `(6.5, 4.6)` to `(6.5, 5.0)` | `width=\textwidth` | `9.5 pt` | `8.5 pt` |
| **Single Focused Plot (Centered)** | `(4.8, 3.0)` | `width=0.75\textwidth` | `9.5 pt` | `8.5 pt` |
| **Side-by-Side Subfigure** | `(3.15, 2.4)` each | `width=0.48\textwidth` | `9.0 pt` | `8.0 pt` |

Always export **vector `.pdf`** for line/bar/scatter/area charts (`plt.savefig("fig.pdf")`) so curves and math labels stay razor-sharp at 800% zoom, plus a `300 DPI` `.png` copy for quick multimodal visual inspection.

---

## 2. Ten Visual Design Rules (*Nature* / Rougier et al. Standard)

1. **Despine Top & Right Axes** on standard 2D line/bar/scatter plots (`ax.spines[['top', 'right']].set_visible(False)`), or use a crisp `0.6pt` light-charcoal full frame (`#444444`) with inward/subtle ticks for heatmaps and phase portraits.
2. **Subtle Background Grid**: `ax.grid(True, linestyle='--', linewidth=0.45, alpha=0.35, color='#B0B0B0')` behind data (`ax.set_axisbelow(True)`). Never use heavy dark gridlines.
3. **Panel Indexing**: Label multi-panel subplots consistently in the upper-left corner outside the data collision zone: **`(a)`**, **`(b)`**, **`(c)`** in `10pt Bold` sans-serif or serif matching caption sub-references.
4. **Direct In-Plot Annotations Beat Distant Legends**:
   - Shade structural breaks or policy shock windows with `ax.axvspan(t0, t1, color='#FCE8E6', alpha=0.55, label='Shock Regime')`.
   - Call out tipping points, Pareto knee points, or optima directly with a clean arrow and white rounded pill (`bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='#CBD5E1', lw=0.7)`).
5. **Colorblind-Safe Curated Palettes** (built into `./scripts/plot_palette_and_helpers.py`):
   - **Primary Categorical (`NPG_CLASSIC`)**: Deep Navy `#1F4E78`, Vermilion Coral `#E64B35`, Teal `#00A087`, Royal Slate `#3C5488`, Warm Amber `#F39B7F`, Muted Purple `#8491B4`, Neutral Baseline Grey `#595959`.
   - **Continuous Sequential**: `viridis`, `cividis`, `YlGnBu`, `mako` (**NEVER `jet` or `rainbow`!**).
   - **Diverging (Correlations /Residuals / Sensitivity)**: `RdBu_r` or `coolwarm` centered strictly at `vmin=-1, vmax=1` (or `TwoSlopeNorm(vcenter=0)`).
6. **Every Axis Needs Explicit Physical Units**: Write `Dispatch Power (MW)`, `Wavelength ($\mu$m)`, `Tariff Rate (%)`—never bare variable names like `P` or `x`.

---

## 3. High-Impact Chart Portfolio for Modeling Contests

Aim for **5–7 distinct chart archetypes** across the paper (visual variety prevents judge fatigue):
1. **"Our Work" 3-Layer Vector Architecture Roadmap** (Section 1.3):
   - Top horizontal bar: *Data Ingestion / Physical Principles*;
   - Middle 3 parallel pastel tracks: *Model I (Task 1)*, *Model II (Task 2)*, *Model III (Task 3)* with internal mini-equations or module pills;
   - Bottom synthesis bar: *Validation, Sensitivity & Policy Decision Matrix*;
   - Right-side vertical feedback arrow: *Closed-Loop Calibration / Systemic Feedback*.
2. **Time-Series Forecast with Dual Confidence Fan** (`80%` + `95%` shaded bands + vertical train/test split line).
3. **Stacked Regime / Dispatch Area or Multi-Scenario Small Multiples** (`1×3` side-by-side comparison under Conservative / Baseline / Aggressive scenarios).
4. **Pareto Frontier with Knee-Point Identification** (scatter/curve colored by third objective + utopia point & knee annotation).
5. **Lower-Triangular Annotated Correlation / Risk Matrix** or **2D Contour Sensitivity Surface** (sweeping two key parameters simultaneously with iso-cost contours).
6. **Tornado Perturbation Chart** or **Multi-Policy Radar Small Multiples** (comparing 3–4 policy regimes across 5–6 normalized dimensions).

---

## 4. Generating Crisp Vector Schematics ("Our Work" & System Diagrams)

Avoid messy hand-positioned Matplotlib boxes or low-res screenshots. Choose one of two clean vector paths:

### Path A: HTML + CSS + Inline SVG $\to$ Vector PDF via `render_svg_diagram.py` (Recommended for Complex Roadmaps)
Modern CSS Flexbox/Grid + SVG arrows produce *Nature Reviews*-quality rounded cards, pastel headers, crisp badges, and zero text-box collisions!
1. Write a self-contained HTML file sized to `width: 960px` (clean white background, system Helvetica/Inter or Georgia/Times typography, SVG `<marker>` arrowheads).
2. Convert directly to cropped vector PDF + 300-DPI PNG for visual verification:
   ```bash
   python3 ~/.gemini/config/skills/mcm-apmcm-paper/scripts/render_svg_diagram.py our_work.html our_work.pdf --png our_work.png
   ```
3. Visually inspect `our_work.png` with `read_file` to verify zero text clipping or arrow misalignment before including `our_work.pdf` in LaTeX!

### Path B: Native LaTeX TikZ (Best for Compact Mathematical Graphs, Markov Chains & Optical/Geometric Schematics)
Keep TikZ diagrams modular (`\usetikzlibrary{arrows.meta, positioning, calc, shapes.geometric, fit, backgrounds}`), use `relative positioning` (`right=1.4cm of nodeA`) rather than hardcoded coordinates where possible, and wrap inside `\begin{figure}[htbp]\centering ... \caption{...}\end{figure}`.
