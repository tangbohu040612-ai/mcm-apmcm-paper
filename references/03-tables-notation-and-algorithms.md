# 03. Tables, Grouped Notations & Algorithm Pseudocode

## 1. Golden Rules of Publication Tables (`booktabs`)

1. **Caption Placement**: **ALWAYS place `\caption{...}` ABOVE the table** (never below!). Leave `4–6pt` breathing room between the caption and `\toprule` (handled automatically if `\usepackage[tableposition=top]{caption}` is loaded).
2. **Zero Vertical Lines & Zero `\hline`**:
   - Never draw vertical bars (`|`) or double horizontal rules (`\hline\hline`).
   - Use strictly `\toprule`, `\midrule`, `\bottomrule`, and trimmed group rules `\cmidrule(lr){2-4}`.
3. **Never Overflow `\textwidth`**:
   - Avoid wrapping `tabular` in `\resizebox{\textwidth}{!}{...}` whenever possible, because `\resizebox` shrinks table font size inconsistently (creating tiny 6pt text on wide tables and huge 14pt text on narrow tables!).
   - Instead, set `\small` or `\footnotesize` (`9–10pt`), tighten `@{\extracolsep{\fill}}` or `\tabcolsep`, and use `tabularx` (`\begin{tabularx}{\textwidth}{... X ...}`) so columns wrap cleanly at consistent font size!
4. **Decimal Alignment & Consistent Precision**:
   - Report metrics in the same column to a uniform number of decimal places (e.g., `0.942`, `0.880`, not `0.942`, `0.88`).
   - Use `siunitx` `S[table-format=3.2]` columns (wrapping non-numeric headers in `{Header}`) or right-aligned numeric columns.
   - Highlight **best performance in bold (`\textbf{...}`)** and **second-best underlined (`\underline{...}`)** in model comparison tables.

---

## 2. Canonical Table Templates

### A. Grouped 3-Column Notation Table (Prevents Orphan Word Wrapping)
Instead of a flat 25-row wall or a cramped 4-column table that wraps single words awkwardly, group symbols by functional role in a clean `tabularx` spanning `0.96\textwidth`:

```latex
\begin{table}[htbp]
  \centering
  \caption{Summary of primary mathematical notations and physical units.}
  \label{tab:notations}
  \small
  \renewcommand{\arraystretch}{1.18}
  \begin{tabularx}{0.96\textwidth}{@{} c X l @{}}
    \toprule
    \textbf{Symbol} & \textbf{Definition} & \textbf{Unit / Domain} \\
    \midrule
    \multicolumn{3}{@{}l}{\textit{Sets and Indices}} \\
    $\mathcal{G},\ i$ & Set of thermal and renewable generation units, indexed by $i$ & $i \in \{1,\dots,N_g\}$ \\
    $\mathcal{T},\ t$ & Discrete scheduling horizon over a 24-hour cycle & $\unit{\hour}$, $t \in \{1,\dots,24\}$ \\
    \midrule
    \multicolumn{3}{@{}l}{\textit{Decision Variables}} \\
    $P_{i,t}$ & Continuous active power dispatch of unit $i$ in period $t$ & $\unit{\mega\watt}$ \\
    $u_{i,t},\ v_{i,t}$ & Binary commitment status and start-up indicator of unit $i$ & $\{0, 1\}$ \\
    \midrule
    \multicolumn{3}{@{}l}{\textit{System Parameters}} \\
    $D_t$ & Aggregate nodal system load demand at period $t$ & $\unit{\mega\watt}$ \\
    $R_i^{\mathrm{up}},\ R_i^{\mathrm{dn}}$ & Maximum upward and downward ramping limits of unit $i$ & $\unit{\mega\watt\per\hour}$ \\
    $\tau_{\mathrm{opt}}$ & Welfare-maximizing reciprocal tariff threshold & $\%$ ($[0, 1]$) \\
    \bottomrule
  \end{tabularx}
\end{table}
```

### B. Multi-Criteria Model Comparison Table with `threeparttable` Notes
```latex
\begin{table}[htbp]
  \centering
  \begin{threeparttable}
    \caption{Out-of-sample forecasting and computational performance across benchmark models.}
    \label{tab:model_comp}
    \footnotesize
    \setlength{\tabcolsep}{4.8pt}
    \renewcommand{\arraystretch}{1.18}
    \begin{tabularx}{\textwidth}{@{} X c c c c c @{}}
      \toprule
      \multirow{2}{*}{\textbf{Model Architecture}} & \multicolumn{3}{c}{\textbf{Accuracy Metrics}} & \multicolumn{2}{c}{\textbf{Efficiency}} \\
      \cmidrule(lr){2-4} \cmidrule(lr){5-6}
       & \textbf{RMSE} $\downarrow$ & \textbf{MAPE (\%)} $\downarrow$ & $\bm{R^2}$ $\uparrow$ & \textbf{Runtime (s)} & \textbf{Memory (MB)} \\
      \midrule
      Seasonal ARIMA $(2,1,2)(1,1,1)_{12}$ & 14.82 & 6.45 & 0.841 & \textbf{0.42} & \textbf{38.5} \\
      Random Forest Regressor              & 11.09 & 4.72 & 0.903 & 3.18          & 214.0 \\
      XGBoost +STL Decomposition           & \underline{8.64} & \underline{3.31} & \underline{0.942} & 2.75 & 168.2 \\
      \textbf{PI-SMDEF (Ours)}             & \textbf{6.12} & \textbf{2.08} & \textbf{0.974} & \underline{1.94} & \underline{112.4} \\
      \bottomrule
    \end{tabularx}
    \begin{tablenotes}[flushleft]
      \footnotesize
      \item \textit{Notes:} $\downarrow$ ($\uparrow$) indicates lower (higher) values are superior. Boldface denotes the best result; underlined values denote the second-best. All metrics are averaged over 5-fold rolling-origin cross-validation (2020--2025).
    \end{tablenotes}
  \end{threeparttable}
\end{table}
```

---

## 3. Algorithm Pseudocode Typography (`algorithm2e`)

Never paste raw Python/MATLAB code inside the main body! Translate custom heuristics, decomposition schemes, or simulation loops into **12–22 lines of high-level mathematical pseudocode** using `algorithm2e`:

```latex
% Preamble configuration (included in mcm_apmcm_style.sty):
% \usepackage[ruled,vlined,linesnumbered]{algorithm2e}
% \DontPrintSemicolon

\begin{algorithm}[htbp]
  \small
  \caption{Hierarchical Quantum-Inspired Penalty Calibration \& Scale Reduction}
  \label{alg:qubo_solve}
  \KwIn{Load profile $\bm{D} \in \mathbb{R}^T$, generator set $\mathcal{G}$, PTDF matrix $\bm{\Phi}$, bit budget $B_{\mathrm{max}}$}
  \KwOut{Near-optimal commitment schedule $(\bm{u}^*, \bm{P}^*)$ and optimality gap $\epsilon_{\mathrm{gap}}$}
  Cluster temporal horizons into $K$ representative regimes $\{\mathcal{T}_k\}_{k=1}^K$ via $K$-means on $\bm{D}$\;
  Aggregate electrically coherent generators with cosine similarity $s_{ij} \ge \theta_{\mathrm{sim}}$ into super-units $\tilde{\mathcal{G}}$\;
  Initialize penalty weights $\bm{\rho}^{(0)} \leftarrow \rho_0 \bm{1}$ and iteration counter $m \leftarrow 0$\;
  \While{$\text{bit\_count}(\tilde{\mathcal{G}}, K) > B_{\mathrm{max}}$ \textbf{or} $\norm*{\bm{g}_{\mathrm{viol}}(\bm{z}^{(m)})}_{\infty} > \delta_{\mathrm{tol}}$}{
    Construct QUBO Hamiltonian $\mathbf{Q}^{(m)}$ via binary power discretization and penalty $\bm{\rho}^{(m)}$\;
    Sample low-energy bitstrings $\bm{z}^{(m+1)} \leftarrow \operatorname{SimulatedBifurcation}(\mathbf{Q}^{(m)}, N_{\mathrm{shots}})$ \tcp*{Ising solver}
    Decode continuous dispatch $\bm{P}^{(m+1)}$ by solving reduced LP on fixed $\bm{u}(\bm{z}^{(m+1)})$\;
    Update adaptive penalties $\rho_r^{(m+1)} \leftarrow \gamma \rho_r^{(m)}$ for violated security constraints $r$\;
    $m \leftarrow m + 1$\;
  }
  Compute classical MILP lower bound $J_{\mathrm{LB}}$ on active lines and evaluate $\epsilon_{\mathrm{gap}} \leftarrow (J(\bm{P}^{(m)}) - J_{\mathrm{LB}})/J_{\mathrm{LB}}$\;
  \Return{$(\bm{u}^{(m)}, \bm{P}^{(m)}, \epsilon_{\mathrm{gap}})$}
\end{algorithm}
```

### Key Pseudocode Polish Rules
- Always specify mathematical types/spaces in `\KwIn` and `\KwOut`.
- Use `\leftarrow` for variable assignment and `=` for logical equality checks.
- Keep comments brief and right-aligned via `\tcp*{...}`.
- Reference in prose as `Algorithm~\ref{alg:qubo_solve}`.
