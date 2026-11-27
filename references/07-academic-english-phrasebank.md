# 07. O-Prize Academic English Style & Mathematical Phrasebank

## 1. Voice, Tense & Rhetorical Stance

1. **Tense Consistency**:
   - **Present Tense** (85% of the paper): Use present tense for mathematical derivations, model definitions, figure descriptions, and timeless analytical truths (*"Equation (4) captures...", "Figure 5 illustrates...", "We formulate the objective as..."*).
   - **Past Tense**: Reserve strictly for specific historical events, prior empirical data collection, or benchmark execution narratives (*"In 2022, bilateral volume peaked at...", "We calibrated the prior over 2018--2024 records."*).
2. **Balanced Academic `We` + Objective Passive**:
   - Use active `We` to spotlight intellectual agency (*"To overcome boundary singularity, we introduce a Huber-regularized penalty..."*).
   - Alternate with objective subject-led sentences (*"This convex relaxation guarantees a unique global minimizer..."*, *"Cross-validation across five rolling windows confirms..."*) so consecutive sentences never repeat *"We... We... We..."*.
3. **Quantify Every Claim**:
   - Replace subjective adjectives (*very good, super fast, huge drop, tiny error*) with exact magnitudes (*reduces runtime by 68.4%, bounds relative error within $\pm 1.7\%$, triggers a 64.1% structural contraction*).

---

## 2. Chinglish & Informal Phrasing Elimination Table

| Forbidden Chinglish / Novice Expression | O-Prize Publication Replacement |
| :--- | :--- |
| *With the rapid development of science and technology...* | *Rapid electrification of transport networks has intensified peak-load volatility...* *(Start directly with the domain tension!)* |
| *Question 1 requires us to build a model to solve...* | *To characterize the spatio-temporal evolution of..., we first establish a...* |
| *Obviously / It is easy to know / As everyone knows...* | *Specifically, / By inspection of Eq.~\eqref{...}, / Empirical literature indicates that...* |
| *We can get the following formula:* | *Applying conservation of momentum across the control volume yields* *(no colon if leading directly into equation!)* |
| *Where $x$ means the number of...* | *(flush-left)* `\noindent where $x$ denotes the discrete count of...` |
| *Look at Figure 4, we can see the line goes up first and then goes down.* | *As depicted in Figure~4, fiscal revenue exhibits an inverted-U Laffer trajectory, peaking at $\tau^* = 29.4\%$ before declining sharply under tax-base erosion.* |
| *Because the data has noise, so we clean it.* | *To mitigate high-frequency sensor anomalies, we apply a Savitzky--Golay filter prior to parameter estimation.* |
| *Our model has high accuracy and can be used everywhere.* | *While our framework achieves a 2.1\% MAPE across temperate climates, extending it to arid regimes requires recalibrating convective loss coefficients.* |
| *In a word / Last but not least...* | *In synthesis, / Collectively, these findings demonstrate that... / Finally,...* |

---

## 3. Section-by-Section High-Precision Phrasebank

### A. Opening & Problem Framing (Summary & Section 1)
- *Bridging the gap between `[theoretical constraint]` and `[practical requirement]`, we propose the **`[Full Framework Name (ACRONYM)]`**, a multi-stage architecture that couples `[Model A]` with `[Model B]`.*
- *Conventional `[baseline methods]` struggle to capture `[nonlinearity / regime shifts / network spillovers]`. To address this limitation, we reformulate the problem as a...*
- *The remainder of our analytical workflow proceeds across three interconnected stages, as synthesized in Figure~1:*

### B. Mathematical Derivations & Transitions (Sections 4–6)
- *Let $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ denote a directed weighted network, where each node $i \in \mathcal{V}$ is characterized by state vector $\bm{s}_i(t) \in \mathbb{R}^d$.*
- *Invoking Kirchhoff's law of thermal radiation / Karush--Kuhn--Tucker (KKT) stationarity conditions, we obtain*
- *To render the non-convex bilinear term $u_{i,t} P_{i,t}$ tractable for commercial MILP solvers, we apply an exact Big-$M$ reformulation:*
- *Substituting Eq.~\eqref{eq:a} into Eq.~\eqref{eq:b} and rearranging terms with respect to $\lambda$ yields the closed-form threshold*
- *Notably, in the limiting regime where $\beta \to 0$, Eq.~\eqref{eq:master} degenerates smoothly to the classical Poiseuille / Armington baseline, confirming dimensional and physical consistency.*

### C. Figure Interpretation & Quantitative Commentary
- *Figure~5(a)--(c) juxtaposes the dynamic trajectories across three policy regimes, revealing two structural phenomena:*
- *A pronounced regime transition emerges at $\tau^* = 11.1\%$ (vertical dashed line in Figure~5(b)), beyond which localized manufacturing strictly dominates direct imports.*
- *The shaded 95\% confidence fan remains tightly bounded ($\pm 3.4\ \unit{\mega\watt}$) over the first 12 horizons before widening moderately under stochastic wind ramps.*
- *Cross-referencing Table~4 with the Pareto frontier in Figure~7 identifies Solution~C ($\lambda_{\mathrm{cost}} = 0.35$) as the optimal knee point, sacrificing only 1.8\% in cooling flux to achieve a 41.6\% cost reduction.*

### D. Sensitivity, Strengths & Honest Limitations (Sections 7–8)
- *To evaluate parametric robustness, we perturb $\alpha$ and $\gamma$ simultaneously across a $\pm 20\%$ lattice (Figure~8).*
- *The objective functional exhibits sub-linear sensitivity ($|E_\alpha| = 0.14$), confirming that dispatch optimality is insulated against moderate estimation errors.*
- ***Strengths — Physical Interpretability & Tractability:*** *Unlike black-box neural surrogates, our white-box decomposition preserves explicit elasticity parameters while solving to $0.1\%$ MIP gap within $\qty{1.9}{\second}$.*
- ***Limitations & Future Extensions:*** *Our current formulation assumes time-invariant transmission susceptance; incorporating AC reactive power flows and stochastic $N-2$ cascading outages represents a promising avenue for real-time grid deployment.*
