# 01. Macro Structure, Page Budget & Summary Sheet Mastery

## 1. Judging Mechanics & Page Budget (25-Page Standard)

In COMAP MCM/ICM and recent APMCM contests:
- **Strict Core Cap**: **25 pages maximum** for COMAP (including Summary Sheet, Table of Contents, Main Body, Memo/Letter, References, and any traditional Appendices). The dedicated **Report on Use of AI** placed at the very end is **exempt** from the 25-page limit. In APMCM, keeping the core paper (excluding raw source code listings if required) within **22–25 pages** hits the exact sweet spot favored by judges.
- **Triage Reality**: First-round judges spend **10–15 minutes** per paper and eliminate or tier-cap nearly **50% of submissions on the Summary Sheet alone**. Every visual anchor (Summary Sheet, TOC, "Our Work" diagram, Notation Table, Multi-panel Plots, Sensitivity Plots, Memo) must communicate value within seconds of skimming.

### Recommended 25-Page Budget
| Section | Pages | Essential Elements |
| :--- | :--- | :--- |
| **Summary Sheet** | Page 1 (Exact) | Header box, Optional Title, 4-part Executive Pitch, Bold Quantitative Results, 5–6 Semicolon-Separated Keywords |
| **Table of Contents** | Page 2 (0.5–1p) | Model-oriented hierarchy (2–3 levels deep; never boring *"4.1 Problem 1"*) |
| **1. Introduction** | 1.5–2p | 1.1 Context & Motivation, 1.2 Problem Restatement (synthesized, never copy-pasted), 1.3 Our Work (with **Vector Framework Diagram**) |
| **2. Assumptions & Notations** | 1–1.5p | 3–5 Assumption + Justification pairs; Grouped 3-Column Notation Table |
| **3. Data / Physical Preliminaries** | 1–2p | Data provenance & preprocessing visuals (C/D/E/F) OR governing laws & coordinate geometry (A/B) |
| **4–6. Core Models I–III** | 11–13p | Motivation $\to$ Formulation $\to$ Solution Algorithm $\to$ Multi-panel Visuals $\to$ Domain Insights |
| **7. Sensitivity & Robustness** | 1.5–2p | Parametric perturbation ($\pm 10\%\text{--}20\%$), 2D sensitivity heatmaps/tornado charts, limiting/extreme case checks |
| **8. Model Evaluation** | 1p | Objective Strengths (3–4 bullets), Honest Limitations & Error Bounds (2–3 bullets), Concrete Extensions |
| **9. Memo / Policy Brief** | 1–2p | *(When requested by prompt)* Framed stakeholder executive memo with actionable cost-benefit roadmap |
| **10. References** | 0.5–1p | 10–18 peer-reviewed papers, authoritative datasets, and technical standards |
| **Report on Use of AI** | 1–2p (Post-25) | Placed after References on a new uncounted page: Tool Registry Table + Prompt & Human Verification Audit |

---

## 2. The "One-Page Decider" Summary Sheet Formula

### What Judges Penalize Immediately
1. **Chronological Diary**: *"First we cleaned the data, then we built an AHP model, next we used TOPSIS..."*
2. **Suspense / Vague Claims**: *"We obtained optimal parameters and verified that our model has high accuracy."* (Zero numbers!)
3. **Copy-Pasting the Prompt**: Wasting 120 words repeating background facts the judges already know.
4. **Overflow or Sparse Layout**: Spilling 3 lines onto Page 2, or leaving 40% of Page 1 blank.

### Two Proven O-Prize Summary Sheet Archetypes

#### Archetype A: Structured Paragraph Pitch (Universal — Best for Physics, Optimization, Engineering)
1. **Paragraph 1 — Framing & Unified Architecture (55–75 words)**:
   State the core real-world bottleneck in 1 sentence, then name your overarching modeling framework (e.g., *"To resolve this trade-off, we develop a **Physics-Informed Hierarchical Dispatch Framework (PIHDF)** coupling spectral radiative transfer with mixed-integer stochastic optimization."*).
2. **Paragraphs 2–4 — Task-by-Task Method + Hard Numbers (250–310 words total)**:
   Start each paragraph with a clear bold signpost (`\textbf{For Task 1 ( Thermal Equilibrium Modeling),}`), name the exact mathematical formulation and solver, and **bold 2–3 concrete numerical outputs, thresholds, error metrics, or percentage gains**.
3. **Final Paragraph — Robustness & Impact (45–60 words)**:
   Report explicit sensitivity stability (e.g., *"Global sensitivity analysis confirms that objective variance remains below **2.1\%** under $\pm 15\%$ parameter perturbations..."*) and real-world deployment value.
4. **Keywords Line**:
   `\noindent\textbf{Keywords:} Mixed-Integer Linear Programming; Radiative Cooling; Pareto Frontier; Monte Carlo Simulation; Sensitivity Analysis`

#### Archetype B: Thematic Executive Bullets (High Impact — Best for Multi-Part Policy/Economics/ICM Prompts)
- **Opening Synthesis Paragraph** (50–65 words) introducing the unified framework.
- **2 Thematic Sub-headers** (e.g., `\textbf{Micro-Level Dynamics: Supply Chain Restructuring}` and `\textbf{Macro-Level Insights: Fiscal Limits \& Systemic Risk}`), each containing 2–3 tight bullet items structured as:
  - `\textbf{Sector / Phenomenon Name (Q1):}` Model name + tipping point / % shift + strategic insight.
- **Closing Synthesis Paragraph** (45–60 words) + semicolon-separated **Keywords**.

---

## 3. Model-Driven Section Heading Taxonomy

Never title main sections *"4. Model for Problem 1"*, *"5. Model for Problem 2"*. Judges want titles that announce **what the model IS and what phenomenon it captures**:

| Weak Generic Heading | O-Prize Model-Driven Heading |
| :--- | :--- |
| `4. Solution to Question 1` | `4. Spatio-Temporal Heat Diffusion Model under Crop-Free Regimes (Task 1)` |
| `5. Question 2: Adding Constraints` | `5. Security-Constrained MILP Dispatch under N-1 Contingencies (Task 2)` |
| `6. Question 3: Policy Analysis` | `6. Dynamic Stackelberg Game for Tariff Tipping-Point Identification (Task 3)` |
| `7. Sensitivity Analysis` | `7. Parametric Sensitivity, Perturbation Bounds, and Limiting-Case Verification` |

Keep heading depth to **at most 3 levels** (`1` $\to$ `1.1` $\to$ `1.1.1`). For deeper breakdowns inside a subsection, use bold run-in paragraph headers (`\paragraph{Step 1: Spectral Discretization.}` or itemized bold leads) instead of `1.1.1.1`.
