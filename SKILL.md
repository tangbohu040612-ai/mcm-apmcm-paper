---
name: mcm-apmcm-paper
description: >-
  Comprehensive academic writing, full-dimensional LaTeX typesetting, scientific
  plotting, vector diagramming, and visual QA workflow for English mathematical
  modeling contests (COMAP MCM/ICM, APMCM, HiMCM, IMMC). Activate this skill
  whenever the user asks to write, polish, typeset, format equations/tables/references,
  draw figures/flowcharts, or compile an English math modeling paper at
  Outstanding Winner (O-Prize) or Grand Prize quality.
---

# MCM/ICM & APMCM Award-Grade Paper Engineering Skill

Use this skill to write, format, illustrate, compile, and visually inspect **Outstanding Winner (O-Prize) / Grand Prize** English mathematical modeling papers for **COMAP MCM/ICM** and **APMCM**.

## Aesthetic Modes (Dual Switchable Presets)

The LaTeX template (`./resources/latex-template/mcm_apmcm_style.sty`) supports two switchable visual modes via package option:
1. **`style=classic` (Default — Classic Journal Minimalist + High-Density Figures)**:
   - Restrained *SIAM / IEEE / Nature*-inspired black-and-slate body typography (`newtxtext` + `newtxmath` 12pt), pure `booktabs` three-line tables, zero gaudy colored boxes in standard prose, reserving rich *Nature NPG / Science AAAS* palettes strictly for multi-panel data figures and vector architecture diagrams. Best for **MCM A/B/C** and physics/optimization/engineering tracks.
2. **`style=modern` (Modern Theme-Accented Contest Style)**:
   - Cohesive deep-navy & slate-teal accent system across section headers, subtle `tcolorbox` assumption/takeaway callouts, softly tinted table headers, and framed executive Memos. Best for **ICM D/E/F** and data/policy/evaluation tracks.

Switch modes in `main.tex` with a single option:
`\usepackage[style=classic,contest=APMCM]{mcm_apmcm_style}` or `\usepackage[style=modern,contest=MCM]{mcm_apmcm_style}`.

---

## Progressive Reference Manuals (Load On-Demand)

Before drafting or editing specific elements, read the corresponding specialist manual in `./references/`:

1. **Macro Structure, Page Budget & Summary Sheet**:
   [01-structure-and-summary-sheet.md](./references/01-structure-and-summary-sheet.md) — 25-page allocation, COMAP first-round judging mechanics, the 4-part Summary Sheet formula, model-driven heading taxonomy.
2. **Mathematical Formula Typography (Exhaustive Rules)**:
   [02-math-formula-typography.md](./references/02-math-formula-typography.md) — Upright differentials/operators/subscripts, `align`/`split`/`dcases`, `aligned`/`optidef` optimization models, `\underbrace` self-documenting equations, grammatical punctuation after display math, Higham's prose-math rules.
3. **Three-Line Tables, Grouped Notations & Algorithms**:
   [03-tables-notation-and-algorithms.md](./references/03-tables-notation-and-algorithms.md) — `booktabs` + `siunitx` decimal alignment, grouped 3-column Notation tables, `threeparttable` footnotes, bold/underline metric comparison tables, `algorithm2e` pseudocode blocks.
4. **Bibliography, BibTeX Hygiene & Inline Citations**:
   [04-bibliography-and-citations.md](./references/04-bibliography-and-citations.md) — IEEE/`unsrt` BibTeX formatting across articles/datasets/websites/reports, `{}` capitalization protection, chemical/math formulas in titles, `xurl` URL/DOI line breaking, narrative vs parenthetical `\cite{}`.
5. **Special Contest Blocks (Assumptions, Sensitivity, Memo & AI Report)**:
   [05-special-blocks-memo-and-ai.md](./references/05-special-blocks-memo-and-ai.md) — Assumption–Justification pairs, dedicated Sensitivity & Limiting-Case chapters, 1–2 page stakeholder Memo/Letter layouts, COMAP/APMCM *Report on Use of AI* (exempt from the 25-page cap).
6. **Publication-Grade Scientific Plotting & Vector Schematics**:
   [06-scientific-plotting-and-diagrams.md](./references/06-scientific-plotting-and-diagrams.md) — Python Matplotlib/Seaborn multi-panel dashboards, exact 1:1 physical `figsize` scaling, colorblind-safe NPG/AAAS palettes, and HTML/SVG/TikZ "Our Work" workflow diagrams.
7. **O-Prize Academic English & Phrasebank**:
   [07-academic-english-phrasebank.md](./references/07-academic-english-phrasebank.md) — Active `We` vs passive voice balance, Chinglish elimination table, section-by-section academic transitions, takeaway figure captions.

---

## Standard Operating Workflow (SOP)

Follow this closed-loop workflow whenever generating or polishing a modeling paper:

### Phase 1: Project Scaffold & Style Setup
1. Copy `./resources/latex-template/mcm_apmcm_style.sty`, `main.tex`, and `references.bib` into the target paper directory.
2. Set `\teamnumber{...}`, `\problemchosen{...}`, `\contestyear{...}`, and choose `contest=MCM` (or `ICM` / `APMCM`) and `style=classic` (default) or `style=modern`.
3. Verify anonymity: **NEVER** include student names, advisor names, university names, or institutional logos anywhere in text, figures, metadata, or code comments.

### Phase 2: Visual Assets First ("Figures Anchor the Narrative")
1. **"Our Work" Architecture Diagram**: Design a crisp 3-layer or 3-track vector roadmap (see Manual `06`). Either write clean TikZ or author an HTML/SVG schematic and render it to vector PDF + 300-DPI PNG via [render_svg_diagram.py](./scripts/render_svg_diagram.py).
2. **Data & Simulation Figures**: Import [plot_palette_and_helpers.py](./scripts/plot_palette_and_helpers.py) and apply `./resources/plot-styles/mcm_publication.mplstyle`.
   - Always size canvases to exact LaTeX physical column width (`6.5 in` full width; `3.2 in` half width) with `8.5–10 pt` fonts so `width=\textwidth` requires **zero font rescaling**.
   - Prefer **1×2 or 1×3 multi-panel composite figures** (`(a)`, `(b)`, `(c)`), shaded regime bands, confidence fans, annotated heatmaps, and Pareto frontiers over repetitive single-line plots.
   - Export **`.pdf` vector files** (and `.png` at 300 DPI for raster-heavy heatmaps).

### Phase 3: Section-by-Section Academic Drafting & Precision Typesetting
1. Draft the main body following Manuals `01`–`05` and `07`:
   - Define every symbol upon first appearance and group key global symbols in the grouped 3-column Notation table.
   - Format every display equation with proper terminal punctuation (`,` or `.`), `\noindent where ...`, upright `\diff x`, upright descriptive subscripts (`P_i^{\mathrm{max}}`), and `aligned` optimization blocks.
   - Place **Table captions ABOVE** tables (`booktabs` only, zero vertical lines) and **Figure captions BELOW** figures (descriptive takeaway captions; never raw filenames like `img_1.png`).
   - Cite every dataset, physical constant, and benchmark method in `references.bib` with `{}` case protection and `xurl` breakable links.
2. **Write the Summary Sheet LAST** once all numerical findings, tipping points, improvements (`%`), and sensitivity bounds are finalized. Keep it strictly on **Page 1** (`400–480` words, strategic bolding on model names and quantitative metrics, semicolon-separated Keywords).

### Phase 4: Local Compilation & Page-by-Page Visual QA (Mandatory Gate)
Never deliver uncompiled LaTeX or uninspected PDFs. Run [compile_and_visual_qa.py](./scripts/compile_and_visual_qa.py):
```bash
python3 ~/.gemini/config/skills/mcm-apmcm-paper/scripts/compile_and_visual_qa.py main.tex --out-dir ./qa_pages
```
1. **Automated Log Audit**: Fix **100%** of LaTeX errors, undefined citations (`[?]`), undefined references (`??`), wrong `Page X of Y` counters, and `Overfull \hbox` > `3pt` (wide equations or long table rows/URLs).
2. **Multimodal Page Inspection**: Use `read_file` to visually inspect rendered page PNGs in `./qa_pages/`:
   - Confirm Summary Sheet fills `85%–92%` of Page 1 without spilling onto Page 2.
   - Confirm core report (Summary + TOC + Body + Memo + References) stays strictly within **25 pages** (with *Report on Use of AI* placed cleanly after the 25-page core).
   - Eliminate orphan headings at page bottoms, awkward half-page whitespace gaps around floats (`[htbp]`), cramped subfigure labels, or clipped plot legends.

---

## 12-Point Red-Line Checklist (Zero Tolerance)

- [ ] **No `ulem` without `[normalem]`** (prevents underlined journal titles in References).
- [ ] **No multi-letter italic words in math mode** (`\mathrm{Var}`, `T_{\mathrm{amb}}`, `P_i^{\mathrm{max}}`, `\diff t`).
- [ ] **No unaligned equation stacks or `cases` for optimization problems** (use `align` / `aligned`).
- [ ] **No sentences starting with a bare math symbol** (`The weight $w_i$...`, never `$w_i$...`).
- [ ] **No vertical rules `|` or `\hline` in data tables** (`\toprule`, `\midrule`, `\bottomrule` only).
- [ ] **Table captions ALWAYS on top; Figure captions ALWAYS at bottom**.
- [ ] **No Chinese bibliography tags (`[J]`, `[M]`, `[EB/OL]`) or `and et al.` in English References**.
- [ ] **No full-width CJK punctuation (`’`, `，`, `：`, `（`) anywhere in `.tex` or figure labels**.
- [ ] **No raw Markdown tokens (`**`, `###`, backticks) leaked into `.tex` prose or AI Use Reports**.
- [ ] **Accurate `Page X of Y` running header** (Summary Sheet unnumbered or frontmatter; main body accurately tracking core pages via two-pass compile).
- [ ] **Figure fonts legible at 100% print scale** (no microscopic 4pt shrunk labels).
- [ ] **100% bidirectional citation integrity** (every `\cite` resolves; every `.bib` entry is cited).
