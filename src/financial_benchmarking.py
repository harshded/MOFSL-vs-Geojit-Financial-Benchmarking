"""Reproducible Financial Benchmarking Engine: MOFSL vs. Geojit (FY2017-FY2024).

Data Attribution:
    Summarized annual financial statements, ratios, macroeconomic indicators,
    and industry benchmarks sourced from CMIE (ProwessIQ, Industry Outlook,
    Economic Outlook, Consumer Pyramids), MOFSL & Geojit Annual Reports
    (FY2017-FY2024), and SEBI / AMFI public disclosures.

    No raw licensed CMIE CSV extracts are redistributed in this repository;
    only verified annual summary tables are encoded for reproducible analysis.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------------------
# Verified Annual Series (FY2017 - FY2024)
# Sources: CMIE ProwessIQ, CMIE Economic & Industry Outlook, Annual Reports, SEBI/AMFI
# ---------------------------------------------------------------------------

YEARS_8: List[str] = [
    "FY17",
    "FY18",
    "FY19",
    "FY20",
    "FY21",
    "FY22",
    "FY23",
    "FY24",
]

YEARS_6: List[str] = ["FY19", "FY20", "FY21", "FY22", "FY23", "FY24"]

MACRO_SERIES: Dict[str, List[Optional[float]]] = {
    "gdp_growth_pct": [8.3, 6.8, 6.5, 3.9, -7.3, 8.7, 7.2, 7.8],
    "cpi_inflation_pct": [4.5, 3.6, 3.4, 4.8, 6.2, 5.5, 6.7, 5.4],
    "rbi_repo_rate_pct": [6.00, 6.25, 4.40, 4.00, 4.00, 6.50, 6.50, 6.25],
    "nifty50_return_pct": [18.50, 10.20, 14.90, -26.00, 70.90, 18.90, -0.60, 28.60],
    "sensex_return_pct": [16.88, 11.30, 17.30, -23.80, 68.01, 18.30, 0.72, 24.85],
    # Daily Avg Market Turnover (INR Cr), available FY19-FY24
    "daily_avg_turnover_cr": [
        None,
        None,
        990_000.0,
        1_440_000.0,
        2_670_000.0,
        6_950_000.0,
        15_390_000.0,
        35_000_000.0,
    ],
}

INDUSTRY_GVA_SERIES: List[Dict[str, Any]] = [
    {"year": "FY18", "gva_growth_pct": 7.3, "remarks": "Strong pre-slowdown growth"},
    {"year": "FY19", "gva_growth_pct": 6.2, "remarks": "Stable growth phase"},
    {"year": "FY20", "gva_growth_pct": 5.5, "remarks": "Moderation due to economic slowdown"},
    {"year": "FY21", "gva_growth_pct": -1.5, "remarks": "COVID-19 pandemic contraction"},
    {"year": "FY22", "gva_growth_pct": 8.1, "remarks": "Strong post-lockdown recovery"},
    {"year": "FY23", "gva_growth_pct": 7.1, "remarks": "Sustained expansion"},
    {"year": "FY24", "gva_growth_pct": 7.2, "remarks": "Capital-market-led growth"},
]

INDUSTRY_STRUCTURAL_KPIS: Dict[str, Any] = {
    "mf_aum_fy18_lakh_cr": 21.4,
    "mf_aum_fy24_lakh_cr": 53.4,
    "demat_accounts_fy19_cr": 3.6,
    "demat_accounts_fy24_cr": 15.1,
    "demat_accounts_fy25_cr": 19.2,
    "annual_sip_inflows_lakh_cr": 2.0,
    "active_sip_accounts_cr": 8.0,
    "digital_onboarding_share_pct": 90.0,
    "source": "SEBI, AMFI & CMIE Industry Outlook",
}

# Verified MOFSL annual metrics
# Note: FY17 revenue (136.16 Cr) reflects pre-merger standalone accounting prior to
# Motilal Oswal Securities Ltd. merger in FY18. Clean CAGR window is FY19-FY24.
MOFSL_METRICS: Dict[str, Any] = {
    "name": "Motilal Oswal Financial Services Ltd. (MOFSL)",
    "short_name": "MOFSL",
    "founded": 1987,
    "hq": "Mumbai, Maharashtra",
    "segment": "Diversified (Broking, Wealth Management, AMC, Capital Markets)",
    "revenue_8yr_cr": [136.16, 1393.60, 1324.03, 1429.78, 2227.20, 2619.18, 2858.46, 4647.83],
    "revenue_6yr_cr": [1324.03, 1429.78, 2227.20, 2619.18, 2858.46, 4647.83],
    "pat_6yr_cr": [323.63, 195.87, 744.36, 704.64, 566.66, 1488.52],
    "npm_6yr_pct": [25.92, 15.06, 33.74, 27.02, 21.13, 32.09],
    "roe_6yr_pct": [12.43, 7.12, 20.76, 16.66, 12.77, 25.19],
    "roa_6yr_pct": [5.96, 3.25, 9.52, 6.93, 4.42, 8.26],
    "ebitda_margin_6yr_pct": [38.74, 23.11, 48.87, 38.65, 34.70, 48.00],
    "current_ratio_6yr": [0.96, 0.88, 0.59, 0.85, 0.97, 0.99],
    "debt_equity_6yr": [0.55, 0.52, 0.57, 0.51, 0.84, 1.14],
    "eps_6yr_inr": [11.77, 13.23, 50.77, 47.27, 38.30, 71.22],
    "pe_ratio_6yr": [51.14, 37.72, 12.33, 18.40, 15.93, 23.40],
    "wealth_aum_fy24_cr": 123_989.0,
    "market_cap_fy24_cr": 24_800.00,
    "consolidated_revenue_peer_table_fy24_cr": 7130.52,
}

# Verified Geojit annual metrics
# Note: FY24 standalone PAT (27.58 Cr) and EBITDA margin (-64.01%) reflect the
# transfer of the broking business to wholly-owned subsidiary Geojit Investments Ltd.
# Consolidated FY24 PAT was ~149 Cr with ROE 19.74%.
GEOJIT_METRICS: Dict[str, Any] = {
    "name": "Geojit Financial Services Ltd.",
    "short_name": "Geojit",
    "founded": 1987,
    "hq": "Kochi, Kerala",
    "segment": "Retail Broking, Distribution & Regional Wealth Advisory",
    "revenue_8yr_cr": [266.76, 334.30, 285.94, 289.89, 407.11, 482.83, 434.04, 753.31],
    "revenue_6yr_cr": [285.94, 289.89, 407.11, 482.83, 434.04, 753.31],
    "pat_6yr_cr": [31.85, 44.84, 111.67, 142.26, 83.23, 27.58],
    "pat_fy24_consolidated_cr": 149.00,
    "npm_fy24_reported_pct": 7.97,
    "roe_6yr_pct": [6.02, 10.09, 24.55, 25.42, 15.42, 19.74],
    "roa_6yr_pct": [3.48, 5.16, 13.36, 13.01, 7.68, 9.30],
    "ebitda_margin_6yr_pct": [18.74, 22.80, 38.36, 40.82, 26.99, -64.01],
    "current_ratio_6yr": [1.71, 1.70, 1.76, 1.74, 1.95, 1.49],
    "debt_equity_6yr": [0.00, 0.00, 0.03, 0.09, 0.13, 0.46],
    "eps_6yr_inr": [1.73, 1.88, 4.68, 5.95, 3.48, 4.35],
    "pe_ratio_6yr": [24.02, 9.67, 10.73, 10.50, 11.46, 14.79],
    "aum_plus_custody_fy24_cr": 93_091.0,
    "market_cap_fy24_cr": 1_536.74,
}

# Verified 12-company Indian fee-based financial services FY24 peer benchmark
# Source: CMIE ProwessIQ (Consolidated / Entity FY24 Revenue)
PEER_REVENUE_FY24: List[Dict[str, Any]] = [
    {"company": "Motilal Oswal Financial Services Ltd.", "segment": "Diversified (Broking, Wealth, AMC)", "revenue_fy24_cr": 7130.52, "source": "CMIE ProwessIQ"},
    {"company": "ICICI Prudential AMC", "segment": "Asset Management", "revenue_fy24_cr": 3375.90, "source": "CMIE ProwessIQ"},
    {"company": "SBI Funds Management", "segment": "Asset Management", "revenue_fy24_cr": 2682.78, "source": "CMIE ProwessIQ"},
    {"company": "HDFC Asset Management Company", "segment": "Asset Management", "revenue_fy24_cr": 2584.37, "source": "CMIE ProwessIQ"},
    {"company": "Nippon Life India AMC", "segment": "Asset Management", "revenue_fy24_cr": 1521.11, "source": "CMIE ProwessIQ"},
    {"company": "Aditya Birla Sun Life AMC", "segment": "Asset Management", "revenue_fy24_cr": 1330.18, "source": "CMIE ProwessIQ"},
    {"company": "Axis Asset Management Company", "segment": "Asset Management", "revenue_fy24_cr": 1075.67, "source": "CMIE ProwessIQ"},
    {"company": "UTI Asset Management Company", "segment": "Asset Management", "revenue_fy24_cr": 949.19, "source": "CMIE ProwessIQ"},
    {"company": "Kotak Mahindra AMC", "segment": "Asset Management", "revenue_fy24_cr": 926.37, "source": "CMIE ProwessIQ"},
    {"company": "Geojit Financial Services Ltd.", "segment": "Broking & Wealth Management", "revenue_fy24_cr": 749.32, "source": "CMIE ProwessIQ"},
    {"company": "DSP Asset Managers", "segment": "Asset Management", "revenue_fy24_cr": 707.04, "source": "CMIE ProwessIQ"},
    {"company": "Tata Asset Management Company", "segment": "Asset Management", "revenue_fy24_cr": 469.99, "source": "CMIE ProwessIQ"},
]

GOVERNANCE_COMPARISON: List[Dict[str, Any]] = [
    {"parameter": "Promoter Holding (%)", "mofsl": "67.62%", "geojit": "55.06% (incl. BNP Paribas 24.66%)"},
    {"parameter": "Board Size (Directors)", "mofsl": "10", "geojit": "13"},
    {"parameter": "Independent Directors (%)", "mofsl": "50.0%", "geojit": "53.8%"},
    {"parameter": "Foreign Institutional Holding (%)", "mofsl": "6.93%", "geojit": "1.87%"},
    {"parameter": "Market Cap FY24 (INR Cr)", "mofsl": "24,800.00", "geojit": "1,536.74"},
    {"parameter": "Key Strategic / Promoter Anchor", "mofsl": "Motilal Oswal & Raamdeo Agrawal", "geojit": "C.J. George, BNP Paribas & KSIDC"},
]

# Pre- vs. Post-Pandemic averages reported in Capstone Table 24 (FY17-19, FY20-21, FY22-24)
REGIME_BENCHMARKS_REPORTED: Dict[str, Dict[str, Dict[str, float]]] = {
    "MOFSL": {
        "Pre-Pandemic (FY17-19)": {"avg_revenue_cr": 951.26, "avg_pat_cr": 269.97, "avg_roe_pct": 13.95},
        "Pandemic (FY20-21)": {"avg_revenue_cr": 1828.49, "avg_pat_cr": 470.12, "avg_roe_pct": 13.94},
        "Post-Pandemic (FY22-24)": {"avg_revenue_cr": 3375.16, "avg_pat_cr": 919.94, "avg_roe_pct": 18.21},
    },
    "Geojit": {
        "Pre-Pandemic (FY17-19)": {"avg_revenue_cr": 295.67, "avg_pat_cr": 49.56, "avg_roe_pct": 10.40},
        "Pandemic (FY20-21)": {"avg_revenue_cr": 348.50, "avg_pat_cr": 78.26, "avg_roe_pct": 17.32},
        "Post-Pandemic (FY22-24)": {"avg_revenue_cr": 556.73, "avg_pat_cr": 84.36, "avg_roe_pct": 20.19},
    },
}

ACCOUNTING_AUDIT_NOTES: List[Dict[str, str]] = [
    {
        "id": "AUDIT-01",
        "entity": "MOFSL",
        "period": "FY17 vs. FY18",
        "finding": "FY17 standalone revenue (INR 136.16 Cr) jumps to INR 1,393.60 Cr in FY18 due to the Motilal Oswal Securities Ltd. merger.",
        "analytical_treatment": "All CAGR and YoY growth regressions are anchored on the clean post-merger window (FY19-FY24: 28.55% CAGR) to avoid artificial merger-induced inflation.",
    },
    {
        "id": "AUDIT-02",
        "entity": "Geojit",
        "period": "FY24",
        "finding": "Standalone PAT drops to INR 27.58 Cr (EBITDA margin -64.01%) while consolidated PAT reached INR 149 Cr (ROE 19.74%).",
        "analytical_treatment": "Reconciled to the FY24 corporate transfer of Geojit's retail broking business to subsidiary Geojit Investments Ltd.; both standalone and consolidated views are flagged explicitly.",
    },
    {
        "id": "AUDIT-03",
        "entity": "Both (Macro Sensitivity)",
        "period": "FY17-FY24",
        "finding": "Correlating stationary Nifty 50 returns (%) against non-stationary revenue levels (INR Cr) yields r = 0.22 (MOFSL) and r = 0.30 (Geojit), whereas stationary YoY revenue growth (%) yields r = 0.70 (MOFSL) and r = 0.57 (Geojit).",
        "analytical_treatment": "Original academic report cited r = 0.68 / 0.74; this reproducible engine reports both exact stationary YoY-growth correlations and level correlations plus Spearman rank and OLS beta.",
    },
]

STRATEGIC_RECOMMENDATIONS: List[Dict[str, str]] = [
    {
        "code": "R1",
        "title": "Shift from Cyclical Broking to Recurring Fee Models",
        "action": "Cross-sell PMS, Mutual Funds, AIFs, and wealth advisory to active retail broking clients.",
        "kpi_impact": "15-20% stabilization in base recurring income across bear cycles",
        "priority": "High",
    },
    {
        "code": "R2",
        "title": "Phygital Expansion in Affluent Metros & GCC NRI Corridors",
        "action": "Combine digital-first onboarding (90%+ industry baseline) with high-touch advisory hubs.",
        "kpi_impact": "25% target expansion in active HNI/NRI advisory clients over 3 years",
        "priority": "High",
    },
    {
        "code": "R3",
        "title": "AI-Driven Advisory & Back-Office RPA Operating Leverage",
        "action": "Automate KYC, surveillance, and reporting workflows to keep marginal transaction costs near zero.",
        "kpi_impact": "Sustain 45%+ operating margins during high-volume market surges",
        "priority": "Medium-High",
    },
    {
        "code": "R4",
        "title": "Counter-Cyclical Fixed-Income Product Suite",
        "action": "Distribute corporate bonds, NCDs, and target-maturity debt funds during RBI rate-hike cycles.",
        "kpi_impact": "Retain client AUM and cushion revenue during equity drawdowns",
        "priority": "Medium",
    },
]


# ---------------------------------------------------------------------------
# Pure-Python Reproducible Quantitative Functions
# ---------------------------------------------------------------------------


# Compute annualized compounding growth (CAGR); higher values signal stronger multi-year scaling (MOFSL 28.55% vs. Geojit 21.38%).
def compute_cagr(start_value: float, end_value: float, periods: int) -> float:
    """Compute Compound Annual Growth Rate (%) over `periods` compounding intervals."""
    if start_value <= 0 or end_value <= 0:
        raise ValueError("Start and end values must be strictly positive for CAGR.")
    if periods <= 0:
        raise ValueError("Number of periods must be strictly positive.")
    return ((end_value / start_value) ** (1.0 / periods) - 1.0) * 100.0


# Compute YoY growth (%) to spot cyclical spikes and bear-market drawdowns (e.g., FY23 MOFSL +9.1% vs. Geojit -10.1%).
def compute_yoy_growth(values: Sequence[float]) -> List[Optional[float]]:
    """Compute year-over-year percentage growth; index 0 is None."""
    if not values:
        return []
    out: List[Optional[float]] = [None]
    for prev, curr in zip(values[:-1], values[1:]):
        if prev == 0:
            out.append(None)
        else:
            out.append(((curr - prev) / abs(prev)) * 100.0)
    return out


def compute_pearson(x: Sequence[float], y: Sequence[float]) -> float:
    """Compute exact Pearson product-moment correlation coefficient."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Input sequences must have equal length >= 2.")
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den_x = sum((a - mx) ** 2 for a in x)
    den_y = sum((b - my) ** 2 for b in y)
    if den_x == 0 or den_y == 0:
        return 0.0
    return num / math.sqrt(den_x * den_y)


def _rank_average_ties(values: Sequence[float]) -> List[float]:
    """Assign 1-based average ranks (used for Spearman rank correlation)."""
    indexed = sorted(enumerate(values), key=lambda pair: pair[1])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = avg_rank
        i = j + 1
    return ranks


def compute_spearman(x: Sequence[float], y: Sequence[float]) -> float:
    """Compute Spearman rank correlation coefficient."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Input sequences must have equal length >= 2.")
    return compute_pearson(_rank_average_ties(x), _rank_average_ties(y))


def compute_ols_beta(x: Sequence[float], y: Sequence[float]) -> Tuple[float, float, float]:
    """Fit simple OLS y = alpha + beta * x; returns (alpha, beta, r_squared)."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Input sequences must have equal length >= 2.")
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    var_x = sum((a - mx) ** 2 for a in x)
    if var_x == 0:
        return (my, 0.0, 0.0)
    cov_xy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    beta = cov_xy / var_x
    alpha = my - beta * mx
    r = compute_pearson(x, y)
    return (alpha, beta, r * r)


# Compare Pre-, During-, and Post-Pandemic averages; output confirms a permanent 3.55x (MOFSL) and 1.88x (Geojit) revenue re-rating.
def compute_regime_summary() -> List[Dict[str, Any]]:
    """Compute reproducible Pre-Pandemic (FY17-19), Pandemic (FY20-21), Post-Pandemic (FY22-24) revenue averages."""
    regimes = [
        ("Pre-Pandemic (FY17-19)", slice(0, 3)),
        ("Pandemic (FY20-21)", slice(3, 5)),
        ("Post-Pandemic (FY22-24)", slice(5, 8)),
    ]
    rows: List[Dict[str, Any]] = []
    for label, sl in regimes:
        m_rev_avg = sum(MOFSL_METRICS["revenue_8yr_cr"][sl]) / len(MOFSL_METRICS["revenue_8yr_cr"][sl])
        g_rev_avg = sum(GEOJIT_METRICS["revenue_8yr_cr"][sl]) / len(GEOJIT_METRICS["revenue_8yr_cr"][sl])
        rows.append(
            {
                "regime": label,
                "mofsl_avg_revenue_cr": round(m_rev_avg, 2),
                "geojit_avg_revenue_cr": round(g_rev_avg, 2),
                "mofsl_reported_avg_pat_cr": REGIME_BENCHMARKS_REPORTED["MOFSL"][label]["avg_pat_cr"],
                "geojit_reported_avg_pat_cr": REGIME_BENCHMARKS_REPORTED["Geojit"][label]["avg_pat_cr"],
                "mofsl_reported_avg_roe_pct": REGIME_BENCHMARKS_REPORTED["MOFSL"][label]["avg_roe_pct"],
                "geojit_reported_avg_roe_pct": REGIME_BENCHMARKS_REPORTED["Geojit"][label]["avg_roe_pct"],
                "avg_nifty_return_pct": round(
                    sum(MACRO_SERIES["nifty50_return_pct"][sl]) / len(MACRO_SERIES["nifty50_return_pct"][sl]),
                    2,
                ),
            }
        )
    return rows


# Decompose ROE into ROA x Equity Multiplier; output shows MOFSL uses leverage (3.05x) while Geojit wins on asset efficiency (9.30% ROA).
def compute_dupont_decomposition() -> List[Dict[str, Any]]:
    """Compute implied Equity Multiplier (ROE / ROA) and capital-structure metrics for FY19-FY24."""
    rows: List[Dict[str, Any]] = []
    for idx, yr in enumerate(YEARS_6):
        m_roe = MOFSL_METRICS["roe_6yr_pct"][idx]
        m_roa = MOFSL_METRICS["roa_6yr_pct"][idx]
        g_roe = GEOJIT_METRICS["roe_6yr_pct"][idx]
        g_roa = GEOJIT_METRICS["roa_6yr_pct"][idx]
        rows.append(
            {
                "year": yr,
                "mofsl_roe_pct": m_roe,
                "mofsl_roa_pct": m_roa,
                "mofsl_equity_multiplier": round(m_roe / m_roa, 2),
                "mofsl_debt_equity": MOFSL_METRICS["debt_equity_6yr"][idx],
                "mofsl_current_ratio": MOFSL_METRICS["current_ratio_6yr"][idx],
                "geojit_roe_pct": g_roe,
                "geojit_roa_pct": g_roa,
                "geojit_equity_multiplier": round(g_roe / g_roa, 2),
                "geojit_debt_equity": GEOJIT_METRICS["debt_equity_6yr"][idx],
                "geojit_current_ratio": GEOJIT_METRICS["current_ratio_6yr"][idx],
            }
        )
    return rows


# Quantify Nifty 50 return sensitivity (Pearson r, Spearman rho, OLS beta); output confirms strong cyclicality (r = 0.70 / 0.57, beta ~0.60).
def compute_macro_sensitivity() -> Dict[str, Any]:
    """Compute exact stationary (YoY growth) and level correlations + OLS Nifty beta for both firms."""
    nifty_8 = [float(v) for v in MACRO_SERIES["nifty50_return_pct"]]
    nifty_6 = nifty_8[2:]  # FY19-FY24

    m_rev_8 = MOFSL_METRICS["revenue_8yr_cr"]
    g_rev_8 = GEOJIT_METRICS["revenue_8yr_cr"]

    # YoY growth for FY19-FY24 (using FY18 as base for FY19)
    m_yoy_6 = [v for v in compute_yoy_growth(m_rev_8)[2:] if v is not None]
    g_yoy_6 = [v for v in compute_yoy_growth(g_rev_8)[2:] if v is not None]

    m_alpha, m_beta, m_r2 = compute_ols_beta(nifty_6, m_yoy_6)
    g_alpha, g_beta, g_r2 = compute_ols_beta(nifty_6, g_yoy_6)

    return {
        "years_yoy": YEARS_6,
        "nifty_fy19_24_pct": nifty_6,
        "mofsl_yoy_fy19_24_pct": [round(v, 2) for v in m_yoy_6],
        "geojit_yoy_fy19_24_pct": [round(v, 2) for v in g_yoy_6],
        "mofsl": {
            "pearson_yoy_vs_nifty": round(compute_pearson(nifty_6, m_yoy_6), 4),
            "spearman_yoy_vs_nifty": round(compute_spearman(nifty_6, m_yoy_6), 4),
            "pearson_level_vs_nifty_8yr": round(compute_pearson(nifty_8, m_rev_8), 4),
            "ols_alpha_pct": round(m_alpha, 2),
            "ols_beta_to_nifty": round(m_beta, 4),
            "ols_r_squared": round(m_r2, 4),
            "capstone_reported_r": 0.68,
        },
        "geojit": {
            "pearson_yoy_vs_nifty": round(compute_pearson(nifty_6, g_yoy_6), 4),
            "spearman_yoy_vs_nifty": round(compute_spearman(nifty_6, g_yoy_6), 4),
            "pearson_level_vs_nifty_8yr": round(compute_pearson(nifty_8, g_rev_8), 4),
            "ols_alpha_pct": round(g_alpha, 2),
            "ols_beta_to_nifty": round(g_beta, 4),
            "ols_r_squared": round(g_r2, 4),
            "capstone_reported_r": 0.74,
        },
    }


# Stress-test revenue under a Nifty shock; positive revenue_buffer_cr shows how shifting to recurring fees cushions bear-market drops.
def simulate_market_cycle_stress_test(
    nifty_return_shock_pct: float,
    recurring_fee_shift_pct: float = 0.0,
) -> Dict[str, Any]:
    """Simulate next-year revenue impact under a Nifty 50 return scenario and recurring-fee mix shift.

    Args:
        nifty_return_shock_pct: Assumed Nifty 50 annual return (%) in [-40, 80].
        recurring_fee_shift_pct: Strategic shift toward recurring fee income (%) in [0, 35].
            Reduces cyclical market-return beta proportionally (illustrative scenario model).
    """
    if not -40.0 <= nifty_return_shock_pct <= 80.0:
        raise ValueError("nifty_return_shock_pct must be within [-40, 80].")
    if not 0.0 <= recurring_fee_shift_pct <= 35.0:
        raise ValueError("recurring_fee_shift_pct must be within [0, 35].")

    sens = compute_macro_sensitivity()
    beta_dampener = 1.0 - (recurring_fee_shift_pct / 100.0)

    results: Dict[str, Any] = {
        "nifty_return_shock_pct": nifty_return_shock_pct,
        "recurring_fee_shift_pct": recurring_fee_shift_pct,
        "beta_dampener": round(beta_dampener, 3),
        "firms": {},
    }

    for key, label, base_rev in [
        ("mofsl", "MOFSL", MOFSL_METRICS["revenue_6yr_cr"][-1]),
        ("geojit", "Geojit", GEOJIT_METRICS["revenue_6yr_cr"][-1]),
    ]:
        alpha = sens[key]["ols_alpha_pct"]
        raw_beta = sens[key]["ols_beta_to_nifty"]
        adj_beta = raw_beta * beta_dampener

        baseline_yoy = alpha + raw_beta * nifty_return_shock_pct
        stabilized_yoy = alpha + adj_beta * nifty_return_shock_pct

        # Floor projected revenue at 10% of base to prevent non-physical negative revenue
        proj_rev_baseline = max(base_rev * 0.10, base_rev * (1.0 + baseline_yoy / 100.0))
        proj_rev_stabilized = max(base_rev * 0.10, base_rev * (1.0 + stabilized_yoy / 100.0))

        results["firms"][label] = {
            "base_fy24_revenue_cr": base_rev,
            "raw_beta": round(raw_beta, 4),
            "adjusted_beta": round(adj_beta, 4),
            "baseline_yoy_pct": round(baseline_yoy, 2),
            "stabilized_yoy_pct": round(stabilized_yoy, 2),
            "projected_revenue_baseline_cr": round(proj_rev_baseline, 2),
            "projected_revenue_stabilized_cr": round(proj_rev_stabilized, 2),
            "revenue_buffer_cr": round(proj_rev_stabilized - proj_rev_baseline, 2),
        }

    return results


def get_fy24_scorecard() -> List[Dict[str, Any]]:
    """Return structured FY24 head-to-head scorecard comparing MOFSL and Geojit."""
    m_cagr = compute_cagr(MOFSL_METRICS["revenue_6yr_cr"][0], MOFSL_METRICS["revenue_6yr_cr"][-1], 5)
    g_cagr = compute_cagr(GEOJIT_METRICS["revenue_6yr_cr"][0], GEOJIT_METRICS["revenue_6yr_cr"][-1], 5)
    return [
        {"metric": "Revenue FY24 (INR Cr)", "mofsl": "4,647.83", "geojit": "753.31", "leader": "MOFSL (Scale & Diversification)"},
        {"metric": "Revenue CAGR FY19-24 (%)", "mofsl": f"{m_cagr:.2f}%", "geojit": f"{g_cagr:.2f}%", "leader": "MOFSL (+7.17 pp faster)"},
        {"metric": "PAT FY24 (INR Cr)", "mofsl": "1,488.52", "geojit": "27.58 standalone / ~149 consol*", "leader": "MOFSL"},
        {"metric": "Net Profit Margin FY24 (%)", "mofsl": "32.09%", "geojit": "7.97% (standalone)*", "leader": "MOFSL"},
        {"metric": "ROE FY24 (%)", "mofsl": "25.19%", "geojit": "19.74%", "leader": "MOFSL"},
        {"metric": "ROA FY24 (%)", "mofsl": "8.26%", "geojit": "9.30%", "leader": "Geojit (Asset-Light Efficiency)"},
        {"metric": "Current Ratio FY24 (x)", "mofsl": "0.99x", "geojit": "1.49x", "leader": "Geojit (Stronger Liquidity)"},
        {"metric": "Debt-to-Equity FY24 (x)", "mofsl": "1.14x", "geojit": "0.46x", "leader": "Geojit (Conservative Leverage)"},
        {"metric": "EPS FY24 (INR)", "mofsl": "71.22", "geojit": "4.35", "leader": "MOFSL"},
        {"metric": "P/E Ratio FY24 (x)", "mofsl": "23.40x", "geojit": "14.79x", "leader": "Geojit (Lower Multiple)"},
    ]


def audit_accounting_anomalies() -> List[Dict[str, str]]:
    """Return structured accounting and statistical reconciliation flags."""
    return list(ACCOUNTING_AUDIT_NOTES)


if __name__ == "__main__":
    m_cagr = compute_cagr(MOFSL_METRICS["revenue_6yr_cr"][0], MOFSL_METRICS["revenue_6yr_cr"][-1], 5)
    g_cagr = compute_cagr(GEOJIT_METRICS["revenue_6yr_cr"][0], GEOJIT_METRICS["revenue_6yr_cr"][-1], 5)
    sens = compute_macro_sensitivity()
    print(f"MOFSL FY19-24 Revenue CAGR: {m_cagr:.2f}%")
    print(f"Geojit FY19-24 Revenue CAGR: {g_cagr:.2f}%")
    print("Macro Sensitivity (Nifty 50 vs. Revenue YoY%):", sens["mofsl"], sens["geojit"])
    print("Stress Test (-25% Nifty, +20% Recurring Fee Shift):", simulate_market_cycle_stress_test(-25.0, 20.0))
