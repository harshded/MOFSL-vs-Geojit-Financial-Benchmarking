# Indian Fee-Based Financial Services Benchmarking: MOFSL vs. Geojit (FY2017–FY2024)

> **Executive Equity Research, Financial Ratio Modeling & Interactive Market-Cycle Stress-Test Terminal**  
> **Primary Institutional Data Sources:** **CMIE ProwessIQ**, **CMIE Industry Outlook**, **CMIE Economic Outlook**, **CMIE Consumer Pyramids**, MOFSL & Geojit Annual Reports (FY2017–FY2024), and SEBI / AMFI public disclosures.

[![Live Interactive App](https://img.shields.io/badge/Streamlit-Live%20Benchmarking%20Terminal-FF4B4B?logo=streamlit&logoColor=white)](https://mofsl-vs-geojit-financial-benchmarking.streamlit.app) 
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](src/financial_benchmarking.py)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_financial_benchmarking.py)

> **Live Interactive Dashboard:** [`MOFSL-vs-Geojit-Benchmarking`](https://mofsl-vs-geojit-financial-benchmarking.streamlit.app)  
---

## Executive Impact & Contribution Highlights (CV / LinkedIn Ready)

- **Benchmarked** 8 years (`FY2017–FY2024`) of **CMIE ProwessIQ**, Annual Report, and SEBI/AMFI data for **MOFSL vs. Geojit**, quantifying post-pandemic structural scaling (**28.55% vs. 21.38% FY19–24 CAGR**; `3.55x` vs. `1.88x` average revenue lift).
- **Audited & Reconciled** two real financial-reporting boundaries (MOFSL FY17 pre-merger standalone break and Geojit FY24 subsidiary PAT transfer) plus stationary vs. level Nifty 50 correlation (`r = 0.70 / 0.57`, OLS $eta pprox 0.60$).
- **Built** a reproducible Python financial engine, a 5-tab **Streamlit Stress-Test Terminal**, automated `pytest` verification, and an interactive walkthrough notebook ([mofsl_vs_geojit_benchmarking.ipynb](notebooks/mofsl_vs_geojit_benchmarking.ipynb)).

---

## 1. Overview & Business Problem

Following COVID-19, India's fee-based financial services sector experienced a structural expansion: Mutual Fund AUM grew `2.5x` from **₹21.4 Lakh Cr (FY18)** to **₹53.4 Lakh Cr (FY24)**, and Demat accounts surged from **3.6 Cr (FY19)** to **15.1 Cr (FY24)** (`19.2 Cr` by FY25). Yet fee-based wealth and broking firms remain deeply exposed to equity market cycles and RBI interest-rate regimes.

This project benchmarks two 1987-founded listed Indian financial services firms — **Motilal Oswal Financial Services Ltd. (MOFSL)** (diversified wealth, AMC, broking & capital markets) vs. **Geojit Financial Services Ltd.** (asset-light retail broking & distribution) — across an 8-year window (**FY2017–FY2024**) to answer three core questions:
1. **Structural Scale-Up vs. Cyclicality:** Did post-pandemic earnings permanently re-rate, and how resilient is each business model during flat/bear markets (e.g., FY23 Nifty `-0.6%`)?
2. **Profitability vs. Capital Efficiency (DuPont):** How do ROE, ROA, liquidity (`Current Ratio`), and leverage (`Debt-to-Equity`) diverge between a diversified wealth powerhouse and an asset-light retail broker?
3. **Quantifying Cycle Risk:** How sensitive is revenue growth to Nifty 50 returns, and how much downside buffer does shifting toward recurring fee income (PMS, MF, Wealth Advisory) create?

---

## 2. Verified Key Results (FY2019–FY2024)

| Benchmark Metric | MOFSL | Geojit | Analytical Edge |
|---|---:|---:|---|
| **FY24 Revenue (Comparable Series)** | **₹4,647.83 Cr** | ₹753.31 Cr | **MOFSL** (6.2x scale; `₹7,130.52 Cr` consolidated peer table) |
| **Revenue CAGR (FY19–FY24)** | **28.55%** | 21.38% | **MOFSL** (+7.17 pp faster compounding) |
| **FY24 PAT & Net Margin** | **₹1,488.52 Cr (32.09%)** | ₹27.58 Cr standalone / ~₹149 Cr consol* | **MOFSL** (diversified Wealth/AMC pricing power) |
| **FY24 Return on Equity (ROE)** | **25.19%** | 19.74% | **MOFSL** (+545 bps via scale + 3.05x Equity Multiplier) |
| **FY24 Return on Assets (ROA)** | 8.26% | **9.30%** | **Geojit** (asset-light balance-sheet efficiency) |
| **FY24 Current Ratio / Debt-Equity** | 0.99x / 1.14x | **1.49x / 0.46x** | **Geojit** (stronger liquidity & conservative leverage) |
| **Post-Pandemic Avg Revenue Shift** | **3.55x** (₹951 → ₹3,375 Cr) | **1.88x** (₹296 → ₹557 Cr) | Both permanently scaled above pre-COVID baselines |
| **Macro Sensitivity (Nifty vs. Rev YoY %)** | **r = 0.70** (OLS $\beta = 0.61$) | **r = 0.57** (OLS $\beta = 0.60$) | High structural equity-cycle sensitivity for both firms |

*\*Accounting Audit Note: Geojit's FY24 standalone PAT (`₹27.58 Cr`) and EBITDA margin (`-64.01%`) reflect the corporate transfer of its retail broking division to wholly-owned subsidiary Geojit Investments Ltd. (consolidated FY24 PAT was `~₹149 Cr`). MOFSL's FY17 revenue (`₹136.16 Cr`) reflects pre-merger standalone accounting prior to the Motilal Oswal Securities Ltd. merger in FY18; all CAGRs and YoY regressions therefore use the clean FY19–FY24 window.*

---

## 3. Visual Highlights

### Revenue Growth Trajectory (FY19–FY24)
![Revenue Trajectory MOFSL vs Geojit](assets/charts/01_revenue_cagr_trajectory.png)

### DuPont Profitability & Efficiency (ROE vs. ROA)
![Profitability ROE and ROA Comparison](assets/charts/02_profitability_roe_roa_comparison.png)

### Pre-Pandemic vs. Post-Pandemic Structural Regime Shift
![Pandemic Regime Shift](assets/charts/03_regime_shift_pre_vs_post_pandemic.png)

### Macro-Cycle Sensitivity: Nifty 50 Return vs. Revenue YoY Growth
![Macro Nifty Sensitivity Scatter](assets/charts/04_macro_nifty_sensitivity_scatter.png)

---

## 4. Analytical & Quantitative Rigor (Audit Highlights)

- **Institutional Data Provenance:** Built on **CMIE ProwessIQ**, **CMIE Industry Outlook**, **CMIE Economic Outlook**, and **CMIE Consumer Pyramids** extracts cross-checked against MOFSL & Geojit Annual Reports and SEBI/AMFI disclosures. To respect CMIE licensing, raw CSV extracts are **not** redistributed; verified annual summary tables are encoded directly in `src/financial_benchmarking.py` for 100% reproducibility.
- **Stationary vs. Non-Stationary Correlation Reconciliation:** Rather than blindly reporting raw level correlations (`r = 0.22` MOFSL / `r = 0.30` Geojit on trending ₹ Cr revenue levels), the engine computes proper stationary **YoY Revenue Growth % vs. Nifty 50 Return %** Pearson correlations (`r = 0.70` / `0.57`), Spearman rank correlations (`ρ = 0.77` / `0.71`), and OLS market-cycle betas ($\beta \approx 0.61$ / $0.60$), transparently reconciling against the original academic report (`r = 0.68` / `0.74`).
- **Interactive Cycle Stress-Test Simulator:** The Streamlit app lets users shock Nifty 50 annual returns (`-35%` to `+75%`) and test a strategic recurring-fee mix shift (`0%` to `+30%`) to quantify downside revenue protection.

---

## 5. Repository Structure

```text
07-mofsl-vs-geojit-financial-benchmarking/
├── streamlit_app.py                     # 5-tab interactive Financial Benchmarking & Stress-Test Terminal
├── src/
│   ├── __init__.py
│   └── financial_benchmarking.py        # Pure-Python CAGR, DuPont, regime, OLS beta & stress-test engine
├── tests/
│   └── test_financial_benchmarking.py   # Automated pytest verification & PII/CMIE sanitization guardrails
├── scripts/
│   └── generate_charts.ps1              # Publication-grade PNG chart generator
├── assets/charts/                       # 4 verified analytical charts (1280x720 PNG)
├── docs/
│   ├── equity_research_case_study.md    # Full sanitized equity research & strategic synthesis report
│   └── gemini_notebook_upload_pack.md   # Curated NotebookLM upload list & interview prep prompts
├── requirements.txt
└── .gitignore
```

---

## 6. Quick Start (Run Locally)

```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 7. Role Attribution & Limitations

- **Role:** **Lead Financial & Quantitative Analyst (MBA Capstone Team)** — led the CMIE ProwessIQ financial benchmarking, ratio/DuPont modeling, macro-correlation analysis, and strategic synthesis.
- **Limitations:** Historical annual sample spans FY17–FY24 (`n = 6` clean post-merger YoY points for OLS sensitivity); the Streamlit stress-test simulator is an illustrative linear sensitivity model for analytical education and does not constitute investment advice.