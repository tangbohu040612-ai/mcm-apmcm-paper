# 04. Bibliography, BibTeX Hygiene & Citation Standards

## 1. Five Fatal Reference Errors Seen in Contest Papers (Never Commit!)

1. **Underlined Journal Titles**: Caused by loading `\usepackage{ulem}` without `[normalem]`. In BibTeX, journal and book titles use `\emph{...}`; `ulem` hijacks `\emph` and turns italics into ugly underlines. **Fix**: Always use `\usepackage[normalem]{ulem}` (or omit `ulem`).
2. **Chinese GB/T 7714 Tags in English Papers**: Never output `[J]`, `[M]`, `[C]`, `[D]`, or `[EB/OL]` in MCM/ICM or APMCM papers! Use clean **IEEE / `unsrt`** numbered format (`[1], [2], ...` ordered by appearance).
3. **`and et al.` / Comma-Separated BibTeX Authors**: Writing `author = {Smith, J., Doe, A., and et al.}` in `.bib` breaks BibTeX name parsing.
   - **Rule**: Separate every author in `.bib` strictly with `and`: `author = {Smith, John and Doe, Alice and Wang, Hao}`. If truncating a 10+ author list, end with `and others` (never `and et al.`).
4. **Lost Capitalization & Raw Chemical/Math Formulas in Titles**: BibTeX's `unsrt` / `IEEEtran` styles convert article titles to sentence case (`A bayesian markov model for co2 capture in u.s. grids`).
   - **Rule**: Wrap proper nouns, acronyms, and math/chemical symbols in braces in `.bib`: `{Bayesian}`, `{Markov}`, `{QUBO}`, `{U.S.}`, `{COVID-19}`, `{$\mathrm{CO}_2$}`, `{$\mathrm{PM}_{2.5}$}`, `{$\mathrm{SiO}_2$}`.
5. **Overflowing URLs / DOIs**: Long dataset URLs (`https://comtradeplus.un.org/...`) shooting 3 cm past the right margin.
   - **Rule**: Load `\usepackage{xurl}` and `\hypersetup{breaklinks=true}` with `\urlstyle{same}` so URLs match the serif body font and break cleanly at any character.

---

## 2. Standard `.bib` Templates for All 5 Contest Source Types

```bibtex
% 1. Peer-Reviewed Journal Article
@article{akkaynak2019seathru,
  author  = {Akkaynak, Derya and Treibitz, Tali},
  title   = {Sea-Thru: A Method for Removing Water from Underwater Images},
  journal = {IEEE Transactions on Pattern Analysis and Machine Intelligence},
  volume  = {43},
  number  = {8},
  pages   = {2624--2636},
  year    = {2021},
  doi     = {10.1109/TPAMI.2020.2977612}
}

% 2. Conference Paper
@inproceedings{vaswani2017attention,
  author    = {Vaswani, Ashish and Shazeer, Noam and Parmar, Niki and others},
  title     = {Attention Is All You Need},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {30},
  pages     = {5998--6008},
  year      = {2017}
}

% 3. Authoritative Textbook / Monograph
@book{higham2020handbook,
  author    = {Higham, Nicholas J.},
  title     = {Handbook of Writing for the Mathematical Sciences},
  edition   = {3rd},
  publisher = {Society for Industrial and Applied Mathematics (SIAM)},
  address   = {Philadelphia, PA},
  year      = {2020}
}

% 4. Official Dataset / Government Statistical Portal (Crucial for C/D/E/F!)
@misc{uncomtrade2025,
  author       = {{United Nations Statistics Division}},
  title        = {{UN Comtrade Database}: International Merchandise Trade Statistics},
  howpublished = {\url{https://comtradeplus.un.org/}},
  note         = {Accessed: Nov. 26, 2026},
  year         = {2025}
}

% 5. Technical Standard / Policy Report / Preprint
@techreport{iea2024grid,
  author      = {{International Energy Agency (IEA)}},
  title       = {Electricity Grids and Secure Energy Transitions},
  institution = {IEA Publications},
  address     = {Paris, France},
  year        = {2024},
  url         = {https://www.iea.org/reports/electricity-grids-and-secure-energy-transitions}
}
```
> **Note on Corporate / Institutional Authors**: Wrap institutional names like `{{United Nations Statistics Division}}` or `{{World Bank}}` in **double curly braces** so BibTeX does not abbreviate `"United Nations Statistics Division"` into `"Division, U. N. S."`!

---

## 3. Inline Citation Syntax & Academic Integrity Rules

1. **Parenthetical (Non-Subject) Citation**:
   - Tie `[1]` to the preceding word with a non-breaking space `~`, and place the period **after** the bracket:
   - `Radiative sky cooling leverages the 8--13~\unit{\micro\meter} atmospheric transparency window~\cite{raman2014passive}.`
   - Multiple sources: `\cite{raman2014passive, iea2024grid}` (loads `cite` or `natbib` `[numbers,sort&compress]` so `[1, 2, 3]` compresses cleanly to `[1–3]`).
2. **Narrative (Grammatical Subject) Citation**:
   - Name the author(s) naturally, followed immediately by `~\cite{key}`:
   - *Two authors*: `As demonstrated by Akkaynak and Treibitz~\cite{akkaynak2019seathru}, backscatter attenuation differs from direct transmission.`
   - *Three or more authors*: `Building upon Vaswani et al.~\cite{vaswani2017attention}, we introduce a temporal attention gate.`
   - **Never** treat a bracket number as a noun without author or noun support (*Avoid*: `In [4], [4] proves that...`; *Prefer*: `Prior work~\cite{iea2024grid} establishes that...`).
3. **Target Reference Mix (10–18 Entries)**:
   - **5–8** foundational & recent (last 5 years) peer-reviewed journal/conference papers anchoring your core equations and algorithms;
   - **2–5** official data portals / empirical benchmarks (NASA, NOAA, World Bank, FRED, EIA, IEEE test systems) proving every parameter is grounded in reality;
   - **1–2** authoritative technical reports or textbooks.
   - **Zero Hallucinated Citations**: Every `.bib` entry must correspond to a real, verifiable publication or dataset, and 100% of `.bib` entries must be cited via `\cite{}` in the main text (never use `\nocite{*}` to pad uncited references).
