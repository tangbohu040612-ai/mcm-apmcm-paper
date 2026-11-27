# 05. Special Contest Blocks: Assumptions, Sensitivity, Stakeholder Memo & AI Report

## 1. Assumption–Justification Pairs (Never State Naked Assumptions)

COMAP judges repeatedly note that weak papers list arbitrary simplifying assumptions without defending why the simplification does not invalidate the real-world conclusion. Every assumption MUST pair a **concise named premise** with an **empirical, physical, or literature-backed Justification**:

```latex
\begin{assumptionblock}
\begin{itemize}[leftmargin=1.5em, itemsep=0.45em]
  \item \textbf{Assumption 1 (Quasi-Static Thermal Equilibrium):} Within each discrete 15-minute dispatch interval $\Delta t$, transient electromagnetic waves decay several orders of magnitude faster than thermal storage dynamics ($\tau_{\mathrm{elec}} \ll \tau_{\mathrm{therm}}$). \\
  \textit{Justification:} Standard IEEE power system stability benchmarks~\cite{iea2024grid} show line transients settle within $< \qty{0.5}{\second}$, bounding steady-state approximation error below $0.4\%$.

  \item \textbf{Assumption 2 (Partial-Equilibrium Sectoral Isolation):} Short-run tariff shocks in a targeted HS-4 commodity category do not instantaneously alter aggregate macroeconomic wage indices (*ceteris paribus*). \\
  \textit{Justification:} Sectoral imports represent $< 1.2\%$ of U.S. GDP in UN Comtrade records~\cite{uncomtrade2025}; second-order general-equilibrium spillovers are subsequently relaxed in Section~7.
\end{itemize}
\end{assumptionblock}
```
*(In `style=classic`, `assumptionblock` renders cleanly without background clutter; in `style=modern`, it renders with a refined left accent bar and subtle tint.)*

---

## 2. Dedicated Sensitivity, Perturbation & Limiting-Case Analysis

Never treat your model as a black box. Dedicate **1.5–2 pages** to systematic validation across three dimensions:
1. **Univariate & Bivariate Parametric Sensitivity**:
   - Perturb 3–5 key exogenous parameters by $\pm 5\%, \pm 10\%, \pm 20\%$ (or sweep across a 2D grid).
   - Quantify elasticity $E_p = \frac{\Delta J / J_0}{\Delta p / p_0}$ so you can distinguish **insensitive buffer parameters** ($|E_p| < 0.2$) from **critical leverage thresholds** ($|E_p| > 1.0$).
2. **Structural / Noise Robustness**:
   - Inject Gaussian/Poisson measurement noise ($\sigma \in \{1\%, 5\%, 10\%\}$) or drop $5\%$ of observations at random to verify graceful degradation.
3. **Limiting & Boundary Case Sanity Checks (O-Prize Secret Weapon)**:
   - Explicitly test analytical extremes: What happens in your formula as $\tau \to 0$, $t \to \infty$, $\eta \to 1$, or capacity $C_{\mathrm{max}} \to \infty$? Showing that Eq.~\eqref{...} reduces to a known physical law (e.g., Newton's cooling law or classical competitive equilibrium) delights mathematician judges.

---

## 3. Stakeholder Memorandum / Policy Letter (1–2 Pages)

Many ICM (D/E/F) and applied MCM (C) prompts require a **1–2 page Memorandum, Letter, or Policy Brief** addressed to a non-technical decision-maker (Mayor, Agency Director, UN Panel, Corporate Board).

### Essential Design & Tone Rules
- **Start on a clean visual boundary** using `\begin{ policybrief }{To}{From}{Date}{Subject}` (provided by `mcm_apmcm_style.sty`).
- **Zero Raw PDEs or Matrix Algebra**: Translate mathematical variables into concrete **dollars, megawatts, tons of $\mathrm{CO}_2$, jobs, and implementation timelines**.
- **Include One Compact Visual/Table Inside the Memo**: A phased **Action Roadmap Table** (Short-Term 0–6 mo / Medium-Term 1–2 yr / Long-Term 3–5 yr with Target Metric & Expected ROI) makes the memo look genuinely executive-ready.
- **Strict Anonymity**: Sign off strictly as `Team #\theteamnumber` (never invent a university name or real city location tied to your school).

```latex
\begin{policybrief}
  {Director-General, International Trade \& Industrial Resilience Council}
  {Research Consulting Group (Team \#\theteamnumber)}
  {November 27, 2026}
  {Actionable Tariff Calibration \& Supply-Chain Resilience Roadmap}

\noindent\textbf{Executive Summary.} Our quantitative stress-testing of reciprocal tariff regimes reveals a sharp \textbf{Laffer-type fiscal ceiling near 28\%--30\%} and an automotive \textbf{localization tipping point at 11.1\%}. Blanket tariffs exceeding 45\% trigger stagflationary input bottlenecks that erode net domestic manufacturing output by \textbf{4.2\%}.

\vspace{0.4em}
\noindent\textbf{Three-Pillar Policy Recommendations:}
\begin{enumerate}[leftmargin=1.5em, itemsep=0.3em]
  \item \textbf{Tiered Tariff Guardrails (Immediate):} Cap baseline industrial tariffs within the \textbf{15\%--25\%} optimal band to preserve fiscal revenue without triggering retaliatory mineral embargoes.
  \item \textbf{Targeted CapEx Co-Investment (Years 1--3):} Redirect 35\% of collected tariff revenue into domestic fab equipment tax credits to close the \textbf{40\% unit-cost gap} where tariffs alone fail.
  \item \textbf{Critical Mineral Buffer Stockpiles (Pre-Implementation):} Establish a 180-day strategic reserve of battery-grade lithium and gallium prior to enacting high-tech export controls.
\end{enumerate}

\vspace{0.4em}
\noindent Respectfully submitted,\\
\textbf{Team \#\theteamnumber}
\end{policybrief}
```

---

## 4. Report on Use of AI (COMAP & APMCM Compliant, Post-Core)

### Key Compliance Rules
1. **Placement & Page Cap**:
   - Call `\markendofcorepaper` right after References so your core paper's `Page X of Y` counter stops cleanly at $\le 25$.
   - Start `\begin{aireport}` on a **new page** (`\newpage`) with unnumbered/separate pagination so it **never consumes your 25-page core budget**.
2. **No Raw Markdown**: Never paste raw `**bold**`, `### headings`, or `Output4:**` artifacts from chat logs!
3. **Two-Part Audit Structure**:
   - **Part A: AI Tool Registry Table** (`Tool & Model Version` | `Task Category` | `Sections Assisted` | `Verification Method`).
   - **Part B: Representative Prompt & Human Verification Log** — explicitly document how human team members **derived the core models, verified mathematical proofs independently, audited code against analytical test cases, and rewrote prose**.

```latex
\markendofcorepaper
\begin{aireport}
\noindent In strict accordance with contest integrity policies, our team utilized generative AI tools solely as auxiliary productivity assistants for literature syntax checking, boilerplate plotting code acceleration, and English grammatical refinement. \textbf{All mathematical formulations, model architectures, parameter calibrations, numerical experiments, and scientific conclusions were conceived and independently verified by human team members.}

\subsection*{1. Overview of AI Tools Utilized}
\begin{table}[h!]
  \centering
  \small
  \begin{tabularx}{\textwidth}{@{} l l l X @{}}
    \toprule
    \textbf{AI Tool \& Version} & \textbf{Usage Role} & \textbf{Sections} & \textbf{Human Verification Protocol} \\
    \midrule
    Gemini / LLM Assistant & Python Matplotlib layout \& styling & Sec.~4--7 & Cross-checked plotted arrays against raw CSV solver outputs \\
    LLM Grammar Polisher   & Academic English phrasing review    & Summary, Sec.~1, 9 & Verified zero alteration to numerical values or math symbols \\
    Code Autocomplete      & Boilerplate MILP constraint loops   & Sec.~5 & Validated against hand-calculated 3-bus toy network benchmark \\
    \bottomrule
  \end{tabularx}
\end{table}

\subsection*{2. Representative Interaction \& Verification Audit}
\begin{aiquerybox}{Audit Log 1: Multi-Panel Sensitivity Visualization Script}
  \textbf{Prompt:} \textit{``Write a Python Matplotlib function to plot a 1x3 horizontal panel showing (a) dispatch stack, (b) 95\% confidence fan forecast, and (c) lower-triangular correlation heatmap using a colorblind-safe palette.''} \\[0.3em]
  \textbf{AI Output Summary:} Generated a template script using \texttt{gridspec} and \texttt{seaborn.heatmap} with a triangular mask. \\[0.3em]
  \textbf{Human Modification \& Verification:} Replaced synthetic placeholders with validated Gurobi optimization outputs, adjusted figure physical dimensions to $6.5 \times 2.6\text{ in}$ for exact 1:1 LaTeX scaling, and manually verified every annotated threshold value.
\end{aiquerybox}
\end{aireport}
```
