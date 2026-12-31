# Indian Fee-Based Financial Services Benchmarking: MOFSL vs. Geojit (FY2017–FY2024)

[![Live Interactive App](https://img.shields.io/badge/Streamlit-Live%20Benchmarking%20Terminal-FF4B4B?logo=streamlit&logoColor=white)](https://mofsl-vs-geojit-financial-benchmarking.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](src/financial_benchmarking.py)
[![Notebook](https://img.shields.io/badge/Jupyter-Walkthrough%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/mofsl_vs_geojit_benchmarking.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_financial_benchmarking.py)

> **Live Interactive Terminal:** [MOFSL vs. Geojit Financial Benchmarking](https://mofsl-vs-geojit-financial-benchmarking.streamlit.app)

An **Equity Research & Financial Benchmarking** study comparing two 1987-founded listed Indian fee-based financial services firms—**Motilal Oswal Financial Services Ltd. (MOFSL)** and **Geojit Financial Services Ltd.**—across an 8-year window (**FY2017–FY2024**). Built on verified annual summaries from **CMIE ProwessIQ**, **CMIE Industry & Economic Outlook**, **CMIE Consumer Pyramids**, Annual Reports, and **SEBI/AMFI** disclosures, the project pairs DuPont profitability decomposition and macro-cycle sensitivity modeling with an interactive 5-tab Streamlit Stress-Test Terminal.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | Financial Services Benchmarking, Corporate Finance & Equity Research |
| **Coverage Window** | 8 years (`FY2017–FY2024`) · Clean post-merger CAGR & regression window (`FY2019–FY2024`) |
| **Core Tools** | Python (`pandas`, `plotly`, `streamlit`, `pytest`), Jupyter Notebook, CMIE ProwessIQ / SEBI / AMFI |
| **Primary Deliverable** | Pure-Python financial engine, 4 analytical charts, equity research report, and 5-tab Stress-Test Terminal |
| **Key Business Insight** | **MOFSL** leads on scale (`₹4,648 Cr`, `28.55%` CAGR) and ROE (`25.19%`), while **Geojit** leads on asset-light ROA (`9.30%`) and balance-sheet safety (`D/E 0.46x`); both carry high equity-cycle sensitivity (`OLS β ≈ 0.60`) |

---

## 1. Business Context & Problem Statement

India's fee-based financial services sector expanded structurally after COVID-19: Mutual Fund AUM grew `2.5×` from **₹21.4 Lakh Cr (FY18)** to **₹53.4 Lakh Cr (FY24)**, and Demat accounts surged from **3.6 Cr (FY19)** to **15.1 Cr (FY24)** (`19.2 Cr` by FY25). Yet wealth and broking earnings remain vulnerable to equity-market downturns and RBI rate cycles.

This benchmarking study answers three executive and investment-committee questions:
1. **Structural Scale-Up vs. Cyclicality:** Did both firms permanently re-rate post-pandemic, and how do they hold up in flat or bear markets (such as FY23 Nifty `-0.6%`)?
2. **Profitability vs. Capital Efficiency (DuPont):** How do ROE, ROA, liquidity (`Current Ratio`), and leverage (`Debt-to-Equity`) separate a diversified wealth powerhouse (MOFSL) from an asset-light retail broker (Geojit)?
3. **Quantifying Downside Protection:** How sensitive is revenue growth to Nifty 50 returns, and how much revenue cushion does shifting toward recurring fee income (PMS, Mutual Funds, Wealth Advisory) create during a market sell-off?

---

## 2. What I Did, How I Did It & Business Impact

- **Benchmarked 8 years (`FY2017–FY2024`) of institutional financial data:** Synthesized CMIE ProwessIQ, Annual Report, and SEBI/AMFI figures into a reproducible Python engine (`src/financial_benchmarking.py`), quantifying **28.55% vs. 21.38% FY19–FY24 revenue CAGR** and permanent post-pandemic revenue step-ups (**`3.55×`** for MOFSL vs. **`1.88×`** for Geojit).
- **Audited and reconciled real-world accounting anomalies:** Flagged and adjusted for two reporting distortions—MOFSL's FY17 pre-merger standalone base (`₹136.16 Cr`) and Geojit's FY24 retail-broking subsidiary transfer (`₹27.58 Cr` standalone PAT vs. `~₹149 Cr` consolidated)—so all growth rates and regressions remain apples-to-apples.
- **Separated true cyclical sensitivity from spurious level correlations:** Replaced misleading trending-level correlations (`r = 0.22 / 0.30`) with stationary **YoY Revenue Growth % vs. Nifty 50 Return %** Pearson (`r = 0.70 / 0.57`), Spearman (`ρ = 0.77 / 0.71`), and OLS beta (`β = 0.61 / 0.60`) diagnostics.
- **Decomposed ROE drivers via DuPont analysis:** Demonstrated that MOFSL achieves superior FY24 ROE (**`25.19%`**) through scale plus moderate leverage (`3.05×` Equity Multiplier, `D/E 1.14x`), whereas Geojit runs a leaner, lower-risk balance sheet (**`9.30%` ROA**, **`1.49×` Current Ratio**, **`0.46×` D/E**).
- **Built an interactive Market-Cycle Stress-Test Terminal & automated tests:** Created a 5-tab Streamlit app (`streamlit_app.py`) allowing managers to shock Nifty 50 returns (`-35%` to `+75%`) and model recurring-fee mix shifts (`0%` to `+30%`), backed by `pytest` math and sanitization checks ([tests/test_financial_benchmarking.py](tests/test_financial_benchmarking.py)) and a walkthrough notebook ([notebooks/mofsl_vs_geojit_benchmarking.ipynb](notebooks/mofsl_vs_geojit_benchmarking.ipynb)).

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. Institutional Data<br/>CMIE ProwessIQ, Annual Reports<br/>SEBI / AMFI (FY17–FY24)"] --> B["2. Accounting Audit<br/>FY17 Merger & FY24 Sub-Transfer<br/>Clean FY19–FY24 Window"]
    B --> C["3. Ratio & DuPont Engine<br/>CAGR, ROE, ROA, Equity Mult<br/>Pre vs. Post-Pandemic Regimes"]
    C --> D["4. Macro Sensitivity<br/>Stationary YoY % vs. Nifty 50<br/>Pearson r, Spearman ρ & OLS β"]
    D --> E["5. Executive Delivery<br/>4 Charts + Case Study +<br/>5-Tab Stress-Test Terminal"]
```

1. **Data Compilation & Governance:** Encoded verified annual summary tables directly in Python without redistributing raw licensed CMIE CSV files.
2. **Accounting Hygiene Audit:** Isolated corporate-restructuring breaks (`FY17` MOFSL, `FY24` Geojit standalone) so multi-year CAGR and regression windows stay clean.
3. **Profitability & Regime Analysis:** Compared Pre-Pandemic, Pandemic, and Post-Pandemic averages alongside DuPont ROE/ROA decomposition.
4. **Macro-Cycle Modeling:** Estimated revenue sensitivity ($\beta$) to Nifty 50 annual returns and built a scenario simulator for recurring fee-income buffers.
5. **Interactive Delivery & Verification:** Published 4 high-resolution charts, an equity research memo ([docs/equity_research_case_study.md](docs/equity_research_case_study.md)), and an interactive Streamlit terminal verified by `pytest`.

---

## 4. Key Concepts Explained Simply

- **CAGR (Compound Annual Growth Rate):** The steady annual growth rate required for revenue to grow from its FY19 starting point to FY24—smoothing out year-to-year market swings.
- **DuPont Analysis ($\text{ROE} = \text{ROA} \times \text{Equity Multiplier}$):** Breaks Return on Equity into two parts: how efficiently a firm uses its assets (**ROA**) and how much financial leverage (**Equity Multiplier**) amplifies returns.
- **Current Ratio & Debt-to-Equity (D/E):** Balance-sheet health checks—Current Ratio measures short-term cash safety (`> 1.0x` is comfortable), while D/E shows how much debt is used relative to shareholder equity.
- **Stationary YoY Correlation vs. Raw Level Correlation:** Comparing *percentage growth* instead of raw rupee totals prevents two rising trends from looking artificially correlated (or artificially weak) just because of inflation and scale.
- **OLS Market Beta ($\beta$):** Measures how strongly a firm's revenue growth reacts to a `1%` move in the Nifty 50—a `β` of `0.60` means a `-20%` market drop typically pulls revenue growth down by about `-12%`.
- **Recurring Fee-Income Mix Shift:** Moving revenue away from one-off broking commissions toward ongoing Wealth/AMC advisory fees to dampen earnings volatility during bear markets.

---

## 5. Verified Key Results (`FY2019–FY2024`)

| Benchmark Metric | MOFSL | Geojit | Analytical Edge |
|---|---:|---:|---|
| **FY24 Revenue (Comparable Series)** | **₹4,647.83 Cr** | ₹753.31 Cr | **MOFSL** (6.2× scale; `₹7,130.52 Cr` consolidated peer table) |
| **Revenue CAGR (FY19–FY24)** | **28.55%** | 21.38% | **MOFSL** (+7.17 pp faster compounding) |
| **FY24 PAT & Net Margin** | **₹1,488.52 Cr (32.09%)** | ₹27.58 Cr standalone / ~₹149 Cr consol* | **MOFSL** (diversified Wealth/AMC pricing power) |
| **FY24 Return on Equity (ROE)** | **25.19%** | 19.74% | **MOFSL** (+545 bps via scale + 3.05× Equity Multiplier) |
| **FY24 Return on Assets (ROA)** | 8.26% | **9.30%** | **Geojit** (asset-light balance-sheet efficiency) |
| **FY24 Current Ratio / Debt-Equity** | 0.99× / 1.14× | **1.49× / 0.46×** | **Geojit** (stronger liquidity & conservative leverage) |
| **Post-Pandemic Avg Revenue Shift** | **3.55×** (₹951 → ₹3,375 Cr) | **1.88×** (₹296 → ₹557 Cr) | Both permanently scaled above pre-COVID baselines |
| **Macro Sensitivity (Nifty vs. Rev YoY %)** | **r = 0.70** (OLS $\beta = 0.61$) | **r = 0.57** (OLS $\beta = 0.60$) | High structural equity-cycle sensitivity for both firms |

*\*Accounting Audit Note: Geojit's FY24 standalone PAT (`₹27.58 Cr`) and EBITDA margin (`-64.01%`) reflect the corporate transfer of its retail broking division to wholly-owned subsidiary Geojit Investments Ltd. (consolidated FY24 PAT was `~₹149 Cr`). MOFSL's FY17 revenue (`₹136.16 Cr`) reflects pre-merger standalone accounting prior to the Motilal Oswal Securities Ltd. merger in FY18.*

---

## 6. Visual Highlights

### Revenue Growth Trajectory (FY19–FY24)
![Revenue Trajectory MOFSL vs Geojit](assets/charts/01_revenue_cagr_trajectory.png)
*MOFSL compounded revenue at `28.55%` vs. Geojit's `21.38%` across the clean FY19–FY24 post-merger window.*

### DuPont Profitability & Efficiency (ROE vs. ROA)
![Profitability ROE and ROA Comparison](assets/charts/02_profitability_roe_roa_comparison.png)
*Contrasts MOFSL's leverage-amplified ROE advantage (`25.19%`) against Geojit's asset-light ROA lead (`9.30%`).*

### Pre-Pandemic vs. Post-Pandemic Structural Regime Shift
![Pandemic Regime Shift](assets/charts/03_regime_shift_pre_vs_post_pandemic.png)
*Confirms both firms achieved permanent post-COVID revenue step-ups (`3.55×` and `1.88×`).*

### Macro-Cycle Sensitivity: Nifty 50 Return vs. Revenue YoY Growth
![Macro Nifty Sensitivity Scatter](assets/charts/04_macro_nifty_sensitivity_scatter.png)
*Stationary YoY regression demonstrates tight market-cycle linkage (`β ≈ 0.60`) for both brokerages.*

---

## 7. Repository Structure & Quick Start

```text
MOFSL-vs-Geojit-Financial-Benchmarking/
├── assets/charts/                       # 4 verified analytical charts (1280×720 PNG)
│   ├── 01_revenue_cagr_trajectory.png
│   ├── 02_profitability_roe_roa_comparison.png
│   ├── 03_regime_shift_pre_vs_post_pandemic.png
│   └── 04_macro_nifty_sensitivity_scatter.png
├── docs/
│   ├── equity_research_case_study.md    # Complete equity research & strategic synthesis
│   └── gemini_notebook_upload_pack.md
├── notebooks/
│   └── mofsl_vs_geojit_benchmarking.ipynb # Walkthrough Jupyter notebook
├── scripts/
│   └── generate_charts.ps1              # Chart generator
├── src/
│   ├── __init__.py
│   └── financial_benchmarking.py        # Pure-Python CAGR, DuPont, regime & stress-test engine
├── tests/
│   └── test_financial_benchmarking.py   # Pytest math & sanitization guards
├── streamlit_app.py                     # 5-tab Benchmarking & Stress-Test Terminal
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

### Quick Start
```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 8. Data Governance, Limitations & Role

- **Role:** **Lead Financial & Quantitative Analyst** (MBA Capstone Team) — led the CMIE ProwessIQ financial benchmarking, DuPont/ratio modeling, macro-correlation reconciliation, and strategic synthesis.
- **Data Governance & Limitations:** Raw licensed CMIE CSV extracts are intentionally excluded; verified annual summary tables are encoded directly for reproducibility. Historical regressions use `n = 6` clean post-merger annual points (`FY19–FY24`), and the stress-test simulator is an educational sensitivity model—not investment advice.
