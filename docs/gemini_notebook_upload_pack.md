# Gemini NotebookLM Upload Pack — Project #7 (MOFSL vs. Geojit Financial Benchmarking)

Upload the following sanitized files into a dedicated **Gemini NotebookLM** notebook for interview prep, equity-research Q&A, and cross-checking every quantitative claim:

1. `README.md` — Executive summary, verified KPI tables, and architecture overview.
2. `docs/equity_research_case_study.md` — Full sanitized equity research report (Industry Macro, CMIE ProwessIQ benchmarks, DuPont analysis, PESTLE/Porter's Five Forces, Accounting Audit Notes, and 4 Strategic Recommendations).
3. `src/financial_benchmarking.py` — Reproducible Python dataset and quantitative functions (CAGR, YoY growth, DuPont Equity Multiplier, Pearson/Spearman/OLS macro sensitivity, and cycle stress-test model).
4. `tests/test_financial_benchmarking.py` — Automated verification assertions proving every reported CAGR, regime average, and correlation.

**Do NOT Upload to NotebookLM:**
- Raw licensed CMIE `.csv` files (`Data\*.csv`)
- Academic PII files (exam hall tickets, university certificates, and original reports containing teammate names or PRNs)
- Large 85 MB raw annual report PDFs

**Suggested NotebookLM Interview Prompts:**
- *"Summarize the DuPont ROE vs. ROA capital-structure trade-off between MOFSL and Geojit in FY24 in 3 bullet points."*
- *"Explain why correlating Nifty 50 returns against revenue YoY growth (%) is statistically cleaner than correlating against raw ₹ Cr revenue levels."*
- *"What accounting anomalies did the analyst catch in MOFSL FY17 and Geojit FY24, and how were they handled?"*
