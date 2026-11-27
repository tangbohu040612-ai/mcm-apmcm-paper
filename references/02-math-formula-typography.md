# 02. Mathematical Formula Typography Bible (SIAM / IEEE / Higham Standards)

Every mathematical expression in an award-winning paper must obey both **ISO 80000-2 typographic conventions** and **English grammatical syntax** (per Nicholas J. Higham's *Handbook of Writing for the Mathematical Sciences*).

---

## 1. Upright (Roman) vs. Italic Rules

In LaTeX math mode, bare letters (`$Variance$`, `$max$`, `$dx$`) are typeset as a product of single-letter italic variables ($V \cdot a \cdot r \cdot i \cdot a \cdot n \cdot c \cdot e$) with ugly kerning. Follow this strict classification:

| Mathematical Object | Font Style | Correct LaTeX Syntax | Wrong Syntax (Forbidden) |
| :--- | :--- | :--- | :--- |
| Scalar variables & parameters | Italic | `$x, t, \alpha, \eta_i$` | `\text{x}` |
| Vectors (lowercase) | Bold Italic | `$\bm{x}, \bm{\theta}, \bm{u}_t$` (`\usepackage{bm}`) | `$\vec{x}$` on multi-letter vectors |
| Matrices & Tensors (uppercase) | Bold Upright or Bold Italic | `$\mathbf{A}, \mathbf{K}, \bm{\Sigma}$` | Plain `$A$` when mixed with scalars |
| Sets / Spaces / Calligraphic | Calligraphic / Blackboard | `$\mathcal{G}, \mathcal{T}, \mathbb{R}^{n \times m}, \mathbb{E}[\cdot]$` | `$R^n$`, `$E(x)$` |
| Differential operator $\mathrm{d}$ | **Upright + thin space** | `\int_0^T f(t)\diff t` (`\newcommand{\diff}{\mathop{}\!\mathrm{d}}`) | `\int_0^T f(t)dt` (collides with variable $d$!) |
| Constants $\mathrm{e}, \mathrm{i}, \pi$ | Upright $\mathrm{e}, \mathrm{i}$ | `$\mathrm{e}^{-\lambda t}$`, `$\mathrm{i}\omega$` | `$e^{-decay \cdot t}$` |
| Multi-letter operators | **Upright Operator** | `$\sin, \ln, \max, \arg\min, \operatorname{Var}(X), \operatorname{RMSE}$` | `$RMSE = ...$`, `$Var(X)$` |
| **Index subscripts** (running indices) | Italic | `$P_{i,t}$`, `$x_{k+1}$` (where $i, t, k$ are variables) | `$P_{\mathrm{i,t}}$` |
| **Descriptive subscripts/superscripts** | **Upright (`\mathrm`)** | `$P_i^{\mathrm{max}}$`, `$T_{\mathrm{amb}}$`, `$C_{\mathrm{fuel}}$`, `$R_{\mathrm{adj}}^2$` | `$P_i^{max}$`, `$T_{amb}$`, `$C_{total}$` |
| Units inside math or text | **Upright (`siunitx`)** | `$\qty{24.6}{\micro\meter}$`, `$\qty{14.95}{\text{\$} \cdot \meter^{-2}}$` | `$24.6\ um$`, `$14.95\ \$/m^2$` |

---

## 2. Equations as Grammatical Clauses

1. **Always punctuate displayed equations**:
   - End with a **comma `,`** if the sentence continues (e.g., followed by `where ...`, `for all ...`, or `subject to ...`).
   - End with a **period `.`** if the sentence terminates at the equation.
   - Place punctuation cleanly inside the math block before `\end{equation}` (add `\,` if needed so subscripts don't touch the comma/period).
2. **The `\noindent where` rule**:
   - Immediately after a displayed equation, parameter definitions begin flush-left with lowercase `where`:
   ```latex
   The net radiative cooling flux is governed by the energy balance equation
   \begin{equation}
     P_{\mathrm{net}}(T) = P_{\mathrm{rad}}(T) - P_{\mathrm{atm}}(T_{\mathrm{amb}}) - P_{\mathrm{sun}} - h_{\mathrm{c}}(T_{\mathrm{amb}} - T),
     \label{eq:energy_balance}
   \end{equation}
   \noindent where $P_{\mathrm{rad}}(T)$ denotes the upward thermal emission ($\unit{\watt\per\meter\squared}$), $T_{\mathrm{amb}}$ is the ambient air temperature ($\unit{\kelvin}$), and $h_{\mathrm{c}}$ represents the non-radiative heat transfer coefficient.
   ```
   - **Never** precede a Smoothly-Integrated Equation with a redundant colon (`is governed by:`) when the verb (`is`, `satisfies`, `yields`, `is given by`) already leads grammatically into the math object. Use a colon **only** after complete independent clauses (`...is defined as follows:`).
3. **Never start a sentence with a symbol** and **never place two distinct math formulas back-to-back without words**:
   - *Wrong*: `$u_{i,t} \in \{0,1\}$ `$P_{i,t} \ge 0$` hold for all $t$.`
   - *Right*: `Both the binary commitment status $u_{i,t} \in \{0,1\}$ and the dispatch output $P_{i,t} \ge 0$ hold for all $t \in \mathcal{T}$.`
4. **Inline math vertical protection**:
   - Never put tall `\frac{...}{...}`, `\sum_{i=1}^N`, or `\int_0^\infty` with display limits in running prose—it pries apart paragraph line spacing unevenly. Inline, write `(a + b)/c` or `a/b`, and keep `\sum_{i=1}^N` in default inline subscript/superscript style.

---

## 3. Multi-Line Derivations, Piecewise Functions & Self-Documenting Math

### A. Multi-Line Derivations (`align` and `split`)
- **Ban `eqnarray`** completely.
- For **multiple distinct equations** stacked together, use `align` and align every line at the primary relation (`&=`, `&\le`, `&\approx`):
  ```latex
  \begin{align}
    P_{i,t} - P_{i,t-1} &\le R_i^{\mathrm{up}} u_{i,t-1} + S_i^{\mathrm{up}} v_{i,t}, && \forall i \in \mathcal{G},\ \forall t \in \{2,\dots,T\}, \label{eq:ramp_up} \\
    P_{i,t-1} - P_{i,t} &\le R_i^{\mathrm{dn}} u_{i,t} + S_i^{\mathrm{dn}} w_{i,t}, && \forall i \in \mathcal{G},\ \forall t \in \{2,\dots,T\}. \label{eq:ramp_dn}
  \end{align}
  ```
- For **one long equation wrapped across multiple lines**, wrap `split` inside `equation` (gives a single vertically centered equation number) and **break BEFORE `+`, `-`, or `\times`**, indenting continuation lines with `&\quad`:
  ```latex
  \begin{equation}
  \begin{split}
    \mathcal{L}(\bm{x}, \bm{\lambda}, \bm{\mu}) &= \sum_{t=1}^{T} \bm{c}_t^{\top} \bm{x}_t + \sum_{t=1}^{T} \lambda_t \left( D_t - \bm{1}^{\top}\bm{x}_t \right) \\
    &\quad + \sum_{l \in \mathcal{E}} \mu_l \left( \left| \bm{\Phi}_l^{\top} \bm{x}_t \right| - F_l^{\mathrm{max}} \right).
  \end{split}
  \label{eq:lagrangian}
  \end{equation}
  ```

### B. Optimization Programming Formulations (`aligned` Canonical Layout)
Never use `\begin{cases}` for optimization models! Use a clean 3-column `aligned` block inside `equation` (Objective | Expression | Quantifier Domain):
```latex
\begin{equation}
\begin{aligned}
  \min_{\bm{P}, \bm{u}, \bm{v}, \bm{w}} \quad & \mathcal{Z} = \sum_{t \in \mathcal{T}} \sum_{i \in \mathcal{G}} \left( a_i P_{i,t}^2 + b_i P_{i,t} + c_i u_{i,t} + c_i^{\mathrm{su}} v_{i,t} + c_i^{\mathrm{sd}} w_{i,t} \right) \\
  \text{s.t.} \quad & \sum_{i \in \mathcal{G}} P_{i,t} = D_t + P_t^{\mathrm{loss}}, && \forall t \in \mathcal{T}, \\
  & u_{i,t} P_i^{\mathrm{min}} \le P_{i,t} \le u_{i,t} P_i^{\mathrm{max}}, && \forall i \in \mathcal{G},\ \forall t \in \mathcal{T}, \\
  & u_{i,t} - u_{i,t-1} = v_{i,t} - w_{i,t}, && \forall i \in \mathcal{G},\ \forall t \in \mathcal{T} \setminus \{1\}, \\
  & v_{i,t} + w_{i,t} \le 1,\quad u_{i,t}, v_{i,t}, w_{i,t} \in \{0,1\}, && \forall i \in \mathcal{G},\ \forall t \in \mathcal{T}.
\end{aligned}
\label{eq:milp_master}
\end{equation}
```

### C. Piecewise Functions (`dcases` from `mathtools`)
Always prefer `dcases` over `cases` so fractions and integrals inside branches remain legible at full display size:
```latex
\begin{equation}
  \phi(r) =
  \begin{dcases}
    \frac{p_{\mathrm{a}} - p_{\mathrm{b}}}{4\eta L}\left(R^2 - r^2\right), & \text{if } 0 \le r < R, \\
    0, & \text{if } r = R.
  \end{dcases}
  \label{eq:poiseuille}
\end{equation}
```

### D. Self-Documenting Core Equations (`\underbrace`)
For the 1–2 flagship equations of the paper, annotate mechanism terms directly beneath the formula so skimming judges grasp the physical/economic architecture instantly:
```latex
\begin{equation}
  \mathrm{TLC}_{i,t} =
  \underbrace{\left( L_i w_i + E_i e_{i,t} + M_i p_t^{\mathrm{raw}} \right)}_{\text{Factor Production Cost}}
  + \underbrace{\left( d_{i,\mathrm{US}} r_{\mathrm{ship}} + C_{\mathrm{port}} \right)}_{\text{Cross-Border Logistics}}
  + \underbrace{\tau_{i,t} V_{i,t}^{\mathrm{CIF}} + C_{i}^{\mathrm{comp}}}_{\text{Tariff \& Compliance Wedge}}.
  \label{eq:tlc_decomp}
\end{equation}
```

### E. Delimiter Scaling & Cross-Referencing
- Declare clean paired delimiters in preamble:
  `\DeclarePairedDelimiter{\abs}{\lvert}{\rvert}` and `\DeclarePairedDelimiter{\norm}{\lVert}{\rVert}` — use `\norm*{...}` for auto-sizing!
- Cross-reference equations strictly with `Eq.~\eqref{eq:...}` (or `Equations~\eqref{eq:a}--\eqref{eq:b}` at the start of a sentence). Never hardcode `(4)`.
