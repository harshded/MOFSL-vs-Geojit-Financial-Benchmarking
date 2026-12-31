"""Interactive Financial Benchmarking & Market-Cycle Stress-Test Terminal.

Indian Fee-Based Financial Services Sector (FY2017-FY2024):
Motilal Oswal Financial Services Ltd. (MOFSL) vs. Geojit Financial Services Ltd.

Data Sources:
    CMIE (ProwessIQ, Industry Outlook, Economic Outlook, Consumer Pyramids),
    MOFSL & Geojit Annual Reports (FY2017-FY2024), and SEBI / AMFI disclosures.
"""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.financial_benchmarking import (
    ACCOUNTING_AUDIT_NOTES,
    GEOJIT_METRICS,
    GOVERNANCE_COMPARISON,
    INDUSTRY_GVA_SERIES,
    INDUSTRY_STRUCTURAL_KPIS,
    MACRO_SERIES,
    MOFSL_METRICS,
    PEER_REVENUE_FY24,
    STRATEGIC_RECOMMENDATIONS,
    YEARS_6,
    YEARS_8,
    compute_cagr,
    compute_dupont_decomposition,
    compute_macro_sensitivity,
    compute_regime_summary,
    compute_yoy_growth,
    get_fy24_scorecard,
    simulate_market_cycle_stress_test,
)

# ---------------------------------------------------------------------------
# Page Config & Styling
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="MOFSL vs. Geojit | Indian Financial Services Benchmarking",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

MOFSL_COLOR = "#1D4ED8"   # Institutional Navy-Blue
GEOJIT_COLOR = "#0D9488"  # Emerald-Teal
NIFTY_COLOR = "#D97706"   # Amber-Gold

st.markdown(
    """
    <style>
        .block-container { padding-top: 1.4rem; padding-bottom: 2rem; }
        .kpi-note { font-size: 0.85rem; color: #475569; margin-top: -0.4rem; }
        .audit-box {
            border-left: 4px solid #1D4ED8;
            background-color: #F8FAFC;
            padding: 0.8rem 1rem;
            border-radius: 0.35rem;
            margin-bottom: 0.75rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar: Context & Data Provenance
# ---------------------------------------------------------------------------

with st.sidebar:
    st.title("📊 Financial Benchmarking")
    st.caption("Indian Fee-Based Financial Services (FY2017–FY2024)")
    st.divider()

    st.subheader("Data Provenance")
    st.markdown(
        """
        - **CMIE ProwessIQ** (Financials, Ratios, EPS, Shareholding)
        - **CMIE Industry & Economic Outlook** (Sector AUM, GDP, CPI, Repo)
        - **CMIE Consumer Pyramids** (Household Financialisation)
        - **MOFSL & Geojit Annual Reports** (FY17–FY24)
        - **SEBI & AMFI** (Demat Accounts, MF AUM, SIP Flows)
        """
    )
    st.info(
        "No raw licensed CMIE CSV extracts are redistributed. All calculations "
        "run reproducibly on verified annual summary tables."
    )

    st.divider()
    st.subheader("Stress-Test Controls (Tab 5)")
    nifty_shock = st.slider(
        "Nifty 50 Annual Return Scenario (%)",
        min_value=-35.0,
        max_value=75.0,
        value=-20.0,
        step=2.5,
        help="Simulate a bear crash (-25%), flat market (0%), or bull surge (+50%).",
    )
    recurring_shift = st.slider(
        "Recurring Fee-Income Mix Shift (%)",
        min_value=0.0,
        max_value=30.0,
        value=20.0,
        step=5.0,
        help="Target shift from cyclical broking commissions toward recurring PMS/MF/Wealth advisory fees.",
    )

    st.divider()
    st.caption("Role: Lead Financial & Quantitative Analyst (MBA Capstone Team)")

# ---------------------------------------------------------------------------
# Header & Top KPI Strip
# ---------------------------------------------------------------------------

mofsl_cagr = compute_cagr(MOFSL_METRICS["revenue_6yr_cr"][0], MOFSL_METRICS["revenue_6yr_cr"][-1], 5)
geojit_cagr = compute_cagr(GEOJIT_METRICS["revenue_6yr_cr"][0], GEOJIT_METRICS["revenue_6yr_cr"][-1], 5)
sens = compute_macro_sensitivity()

st.title("Indian Fee-Based Financial Services Benchmarking: MOFSL vs. Geojit")
st.caption(
    "Post-Pandemic vs. Pre-Pandemic Profitability, Capital Structure, DuPont Efficiency & "
    "Macro-Cycle Sensitivity (FY2017–FY2024) | Sourced from CMIE ProwessIQ, Annual Reports & SEBI/AMFI"
)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric(
    "MOFSL FY24 Revenue",
    "₹4,648 Cr",
    f"{mofsl_cagr:.2f}% CAGR (FY19–24)",
    help="FY24 comparable standalone/segment revenue and 5-year compound annual growth rate.",
)
c2.metric(
    "Geojit FY24 Revenue",
    "₹753 Cr",
    f"{geojit_cagr:.2f}% CAGR (FY19–24)",
    help="FY24 comparable revenue and 5-year compound annual growth rate for Geojit.",
)
c3.metric(
    "FY24 ROE (MOFSL vs. Geojit)",
    "25.19% vs. 19.74%",
    "MOFSL +545 bps",
    help="Return on Equity measures profit earned per rupee of shareholder equity.",
)
c4.metric(
    "FY24 ROA (Geojit vs. MOFSL)",
    "9.30% vs. 8.26%",
    "Geojit Asset-Light Edge",
    help="Return on Assets measures profit generated per rupee of total assets—highlighting Geojit's leaner balance sheet.",
)
c5.metric(
    "India MF AUM (FY18→FY24)",
    "₹53.4L Cr",
    "2.5x Expansion (₹21.4L Cr)",
    help="Industry-wide Mutual Fund Assets Under Management tailwind supporting fee-based wealth firms.",
)

with st.expander("Quick Guide: How to Use This Terminal & Key Concepts Explained", expanded=False):
    st.markdown(
        """
        **How to navigate this terminal:**
        - **Tab 1 (Scorecard & Peers):** Head-to-head FY24 comparison, 12-peer revenue ranking, governance, and sector tailwinds.
        - **Tab 2 (Revenue & Margins):** Inspect FY19–FY24 revenue growth, YoY momentum, ROE, ROA, EBITDA margin, EPS, and P/E.
        - **Tab 3 (Regimes & DuPont):** Compare Pre-COVID vs. Post-COVID averages and see how asset efficiency vs. leverage drives ROE.
        - **Tab 4 (Macro Sensitivity & Audit):** Review Nifty 50 revenue beta, stationary vs. level correlation checks, and accounting audit notes.
        - **Tab 5 (Stress-Test Simulator):** Use the **left sidebar sliders** to shock Nifty 50 returns and test recurring-fee downside protection.

        **Key concepts in plain English:**
        - **CAGR:** Steady annual growth rate over 5 years, smoothing out single-year spikes or dips.
        - **DuPont (ROE = ROA × Equity Multiplier):** Separates operational efficiency (ROA) from financial leverage (Equity Multiplier).
        - **OLS Market Beta (β):** Estimates how strongly annual revenue growth reacts to a `1%` move in the Nifty 50.
        """
    )

st.divider()

# ---------------------------------------------------------------------------
# Main Tabs
# ---------------------------------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "1. Executive Scorecard & Peers",
        "2. Revenue, PAT & Margins",
        "3. Pandemic Regimes & DuPont",
        "4. Macro Sensitivity & Audit",
        "5. Cycle Stress-Test & Strategy",
    ]
)

# --- TAB 1: Executive Scorecard & Peer Positioning ---
with tab1:
    st.caption(
        "What this view shows: Side-by-side FY24 financial scorecard, 12-company industry peer scale, corporate governance, and SEBI/AMFI structural growth drivers."
    )
    col_left, col_right = st.columns([1.15, 1.0])

    with col_left:
        st.subheader("FY2024 Head-to-Head Financial Scorecard")
        scorecard_df = pd.DataFrame(get_fy24_scorecard())
        scorecard_df.columns = ["Metric", "MOFSL", "Geojit", "Performance Edge"]
        st.dataframe(scorecard_df, use_container_width=True, hide_index=True)
        st.caption(
            "*Geojit FY24 standalone PAT (₹27.58 Cr) reflects transfer of broking operations to "
            "wholly-owned subsidiary Geojit Investments Ltd.; consolidated FY24 PAT was ~₹149 Cr."
        )

    with col_right:
        st.subheader("Indian Fee-Based Financial Services Peer Revenue (FY24, CMIE ProwessIQ)")
        peer_df = pd.DataFrame(PEER_REVENUE_FY24).sort_values("revenue_fy24_cr", ascending=True)
        colors = [
            MOFSL_COLOR
            if "Motilal" in c
            else (GEOJIT_COLOR if "Geojit" in c else "#94A3B8")
            for c in peer_df["company"]
        ]
        fig_peer = go.Figure(
            go.Bar(
                x=peer_df["revenue_fy24_cr"],
                y=peer_df["company"],
                orientation="h",
                marker_color=colors,
                text=[f"₹{v:,.0f} Cr" for v in peer_df["revenue_fy24_cr"]],
                textposition="outside",
            )
        )
        fig_peer.update_layout(
            height=430,
            margin=dict(l=10, r=70, t=20, b=30),
            xaxis_title="FY24 Entity / Consolidated Revenue (₹ Crore)",
            yaxis_title="",
            plot_bgcolor="white",
        )
        st.plotly_chart(fig_peer, use_container_width=True)

    st.divider()
    g_col1, g_col2 = st.columns([1.2, 1.0])
    with g_col1:
        st.subheader("Corporate Governance & Ownership Structure")
        gov_df = pd.DataFrame(GOVERNANCE_COMPARISON)
        gov_df.columns = ["Governance Parameter", "MOFSL", "Geojit"]
        st.dataframe(gov_df, use_container_width=True, hide_index=True)
    with g_col2:
        st.subheader("Sector Structural Tailwinds (SEBI / AMFI / CMIE)")
        st.markdown(
            f"""
            - **Mutual Fund AUM:** Expanded from **₹{INDUSTRY_STRUCTURAL_KPIS['mf_aum_fy18_lakh_cr']}L Cr (FY18)** to **₹{INDUSTRY_STRUCTURAL_KPIS['mf_aum_fy24_lakh_cr']}L Cr (FY24)**.
            - **Demat Accounts:** Surged from **{INDUSTRY_STRUCTURAL_KPIS['demat_accounts_fy19_cr']} Cr (FY19)** → **{INDUSTRY_STRUCTURAL_KPIS['demat_accounts_fy24_cr']} Cr (FY24)** → **{INDUSTRY_STRUCTURAL_KPIS['demat_accounts_fy25_cr']} Cr (FY25)**.
            - **SIP Inflows:** Reached **~₹{INDUSTRY_STRUCTURAL_KPIS['annual_sip_inflows_lakh_cr']}L Cr/year** across **{INDUSTRY_STRUCTURAL_KPIS['active_sip_accounts_cr']}+ Cr** active SIP accounts.
            - **Digital Onboarding:** **{INDUSTRY_STRUCTURAL_KPIS['digital_onboarding_share_pct']:.0f}%+** of new retail accounts onboarded via e-KYC/UPI, unlocking near-zero marginal transaction cost.
            """
        )

# --- TAB 2: Revenue, PAT & Margins ---
with tab2:
    st.subheader("Revenue Growth Trajectory & YoY Momentum (FY19–FY24 Clean Post-Merger Window)")
    st.caption(
        "What this view shows: Tracks annual revenue, YoY growth swings, and selectable profitability/valuation metrics across the clean post-merger FY19–FY24 window."
    )
    m_yoy = [round(v, 2) for v in compute_yoy_growth(MOFSL_METRICS["revenue_8yr_cr"])[2:] if v is not None]
    g_yoy = [round(v, 2) for v in compute_yoy_growth(GEOJIT_METRICS["revenue_8yr_cr"])[2:] if v is not None]

    col_r1, col_r2 = st.columns(2)
    with col_r1:
        fig_rev = go.Figure()
        fig_rev.add_trace(
            go.Bar(
                x=YEARS_6,
                y=MOFSL_METRICS["revenue_6yr_cr"],
                name="MOFSL Revenue (₹ Cr)",
                marker_color=MOFSL_COLOR,
                text=[f"₹{v:,.0f}" for v in MOFSL_METRICS["revenue_6yr_cr"]],
                textposition="outside",
            )
        )
        fig_rev.add_trace(
            go.Bar(
                x=YEARS_6,
                y=GEOJIT_METRICS["revenue_6yr_cr"],
                name="Geojit Revenue (₹ Cr)",
                marker_color=GEOJIT_COLOR,
                text=[f"₹{v:,.0f}" for v in GEOJIT_METRICS["revenue_6yr_cr"]],
                textposition="outside",
            )
        )
        fig_rev.update_layout(
            title="Annual Revenue (₹ Crore, FY19–FY24)",
            barmode="group",
            height=380,
            yaxis_title="₹ Crore",
            plot_bgcolor="white",
            legend=dict(orientation="h", y=1.12),
        )
        st.plotly_chart(fig_rev, use_container_width=True)

    with col_r2:
        fig_yoy = go.Figure()
        fig_yoy.add_trace(
            go.Scatter(
                x=YEARS_6,
                y=m_yoy,
                mode="lines+markers+text",
                name="MOFSL YoY %",
                line=dict(color=MOFSL_COLOR, width=3),
                text=[f"{v:+.1f}%" for v in m_yoy],
                textposition="top center",
            )
        )
        fig_yoy.add_trace(
            go.Scatter(
                x=YEARS_6,
                y=g_yoy,
                mode="lines+markers+text",
                name="Geojit YoY %",
                line=dict(color=GEOJIT_COLOR, width=3, dash="dot"),
                text=[f"{v:+.1f}%" for v in g_yoy],
                textposition="bottom center",
            )
        )
        fig_yoy.add_hline(y=0, line_dash="dash", line_color="#94A3B8")
        fig_yoy.update_layout(
            title="YoY Revenue Growth Rate (%)",
            height=380,
            yaxis_title="YoY Growth (%)",
            plot_bgcolor="white",
            legend=dict(orientation="h", y=1.12),
        )
        st.plotly_chart(fig_yoy, use_container_width=True)

    st.subheader("Profitability, Valuation & Earnings Per Share (FY19–FY24)")
    metric_choice = st.radio(
        "Select Profitability / Valuation Metric",
        options=["ROE (%)", "ROA (%)", "EBITDA Margin (%)", "EPS (₹)", "P/E Ratio (x)"],
        horizontal=True,
    )
    metric_map = {
        "ROE (%)": ("roe_6yr_pct", "ROE (%)"),
        "ROA (%)": ("roa_6yr_pct", "ROA (%)"),
        "EBITDA Margin (%)": ("ebitda_margin_6yr_pct", "EBITDA Margin (%)"),
        "EPS (₹)": ("eps_6yr_inr", "EPS (₹)"),
        "P/E Ratio (x)": ("pe_ratio_6yr", "P/E Multiple (x)"),
    }
    key_name, y_label = metric_map[metric_choice]

    fig_m = go.Figure()
    fig_m.add_trace(
        go.Scatter(
            x=YEARS_6,
            y=MOFSL_METRICS[key_name],
            mode="lines+markers",
            name="MOFSL",
            line=dict(color=MOFSL_COLOR, width=3),
        )
    )
    fig_m.add_trace(
        go.Scatter(
            x=YEARS_6,
            y=GEOJIT_METRICS[key_name],
            mode="lines+markers",
            name="Geojit",
            line=dict(color=GEOJIT_COLOR, width=3),
        )
    )
    fig_m.update_layout(
        title=f"{metric_choice} Comparison (FY19–FY24)",
        height=350,
        yaxis_title=y_label,
        plot_bgcolor="white",
    )
    st.plotly_chart(fig_m, use_container_width=True)

    if metric_choice == "EBITDA Margin (%)":
        st.warning(
            "Accounting Note: Geojit FY24 standalone EBITDA margin (-64.01%) reflects the corporate "
            "transfer of its retail broking division to subsidiary Geojit Investments Ltd."
        )

# --- TAB 3: Pandemic Regimes & DuPont ---
with tab3:
    st.subheader("Structural Scale-Up: Pre-Pandemic vs. Pandemic vs. Post-Pandemic")
    st.caption(
        "What this view shows: Compares average revenue and ROE across three market regimes and breaks ROE into ROA × Equity Multiplier (DuPont analysis)."
    )
    regime_df = pd.DataFrame(compute_regime_summary())

    rc1, rc2 = st.columns(2)
    with rc1:
        fig_reg_rev = go.Figure()
        fig_reg_rev.add_trace(
            go.Bar(
                x=regime_df["regime"],
                y=regime_df["mofsl_avg_revenue_cr"],
                name="MOFSL Avg Revenue (₹ Cr)",
                marker_color=MOFSL_COLOR,
                text=[f"₹{v:,.0f}" for v in regime_df["mofsl_avg_revenue_cr"]],
                textposition="outside",
            )
        )
        fig_reg_rev.add_trace(
            go.Bar(
                x=regime_df["regime"],
                y=regime_df["geojit_avg_revenue_cr"],
                name="Geojit Avg Revenue (₹ Cr)",
                marker_color=GEOJIT_COLOR,
                text=[f"₹{v:,.0f}" for v in regime_df["geojit_avg_revenue_cr"]],
                textposition="outside",
            )
        )
        fig_reg_rev.update_layout(
            title="Regime Average Revenue (₹ Cr) — 3.55x MOFSL | 1.88x Geojit",
            barmode="group",
            height=370,
            yaxis_title="Avg Annual Revenue (₹ Cr)",
            plot_bgcolor="white",
        )
        st.plotly_chart(fig_reg_rev, use_container_width=True)

    with rc2:
        fig_reg_roe = go.Figure()
        fig_reg_roe.add_trace(
            go.Bar(
                x=regime_df["regime"],
                y=regime_df["mofsl_reported_avg_roe_pct"],
                name="MOFSL Avg ROE (%)",
                marker_color=MOFSL_COLOR,
                text=[f"{v:.2f}%" for v in regime_df["mofsl_reported_avg_roe_pct"]],
                textposition="outside",
            )
        )
        fig_reg_roe.add_trace(
            go.Bar(
                x=regime_df["regime"],
                y=regime_df["geojit_reported_avg_roe_pct"],
                name="Geojit Avg ROE (%)",
                marker_color=GEOJIT_COLOR,
                text=[f"{v:.2f}%" for v in regime_df["geojit_reported_avg_roe_pct"]],
                textposition="outside",
            )
        )
        fig_reg_roe.update_layout(
            title="Regime Average ROE (%)",
            barmode="group",
            height=370,
            yaxis_title="ROE (%)",
            plot_bgcolor="white",
        )
        st.plotly_chart(fig_reg_roe, use_container_width=True)

    st.divider()
    st.subheader("DuPont Decomposition: ROE = ROA × Implied Equity Multiplier (Capital Structure)")
    dupont_df = pd.DataFrame(compute_dupont_decomposition())
    st.dataframe(
        dupont_df.rename(
            columns={
                "year": "FY",
                "mofsl_roe_pct": "MOFSL ROE (%)",
                "mofsl_roa_pct": "MOFSL ROA (%)",
                "mofsl_equity_multiplier": "MOFSL Equity Mult (x)",
                "mofsl_debt_equity": "MOFSL D/E (x)",
                "mofsl_current_ratio": "MOFSL Curr Ratio",
                "geojit_roe_pct": "Geojit ROE (%)",
                "geojit_roa_pct": "Geojit ROA (%)",
                "geojit_equity_multiplier": "Geojit Equity Mult (x)",
                "geojit_debt_equity": "Geojit D/E (x)",
                "geojit_current_ratio": "Geojit Curr Ratio",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )
    st.caption(
        "Insight: MOFSL achieves higher FY24 ROE (25.19%) via moderate balance-sheet leverage "
        "(Equity Multiplier 3.05x, D/E 1.14x), whereas Geojit runs an asset-light model with "
        "superior FY24 ROA (9.30%), stronger liquidity (Current Ratio 1.49x), and conservative leverage (D/E 0.46x)."
    )

# --- TAB 4: Macro Sensitivity & Correlation Audit ---
with tab4:
    st.subheader("Macro-Cycle Sensitivity: Nifty 50 Annual Return vs. Revenue YoY Growth (FY19–FY24)")
    st.caption(
        "What this view shows: Quantifies how tightly each brokerage's revenue growth tracks Nifty 50 returns (Pearson r & OLS β) and documents key accounting audit adjustments."
    )

    mc1, mc2, mc3, mc4 = st.columns(4)
    mc1.metric(
        "MOFSL Pearson r (YoY %)",
        f"{sens['mofsl']['pearson_yoy_vs_nifty']:.2f}",
        f"OLS Beta: {sens['mofsl']['ols_beta_to_nifty']:.2f}",
        help="Stationary correlation between MOFSL's annual revenue growth and Nifty 50 returns; OLS Beta estimates % revenue move per 1% Nifty move.",
    )
    mc2.metric(
        "Geojit Pearson r (YoY %)",
        f"{sens['geojit']['pearson_yoy_vs_nifty']:.2f}",
        f"OLS Beta: {sens['geojit']['ols_beta_to_nifty']:.2f}",
        help="Stationary correlation between Geojit's annual revenue growth and Nifty 50 returns; OLS Beta captures cyclical revenue sensitivity.",
    )
    mc3.metric(
        "MOFSL Level r (8-Yr Raw)",
        f"{sens['mofsl']['pearson_level_vs_nifty_8yr']:.2f}",
        "Non-stationary level caveat",
        help="Raw level correlation across 8 years—inflated by shared upward time trends, shown alongside stationary YoY r for audit transparency.",
    )
    mc4.metric(
        "Geojit Level r (8-Yr Raw)",
        f"{sens['geojit']['pearson_level_vs_nifty_8yr']:.2f}",
        "Non-stationary level caveat",
        help="Raw level correlation across 8 years—inflated by shared upward time trends, shown alongside stationary YoY r for audit transparency.",
    )

    fig_sc = go.Figure()
    nifty_x = sens["nifty_fy19_24_pct"]
    m_y = sens["mofsl_yoy_fy19_24_pct"]
    g_y = sens["geojit_yoy_fy19_24_pct"]

    fig_sc.add_trace(
        go.Scatter(
            x=nifty_x,
            y=m_y,
            mode="markers+text",
            name=f"MOFSL YoY % (r = {sens['mofsl']['pearson_yoy_vs_nifty']:.2f})",
            text=YEARS_6,
            textposition="top center",
            marker=dict(size=12, color=MOFSL_COLOR),
        )
    )
    fig_sc.add_trace(
        go.Scatter(
            x=nifty_x,
            y=g_y,
            mode="markers+text",
            name=f"Geojit YoY % (r = {sens['geojit']['pearson_yoy_vs_nifty']:.2f})",
            text=YEARS_6,
            textposition="bottom center",
            marker=dict(size=12, color=GEOJIT_COLOR, symbol="diamond"),
        )
    )

    # OLS trendlines
    x_line = [min(nifty_x) - 5, max(nifty_x) + 5]
    fig_sc.add_trace(
        go.Scatter(
            x=x_line,
            y=[sens["mofsl"]["ols_alpha_pct"] + sens["mofsl"]["ols_beta_to_nifty"] * x for x in x_line],
            mode="lines",
            name="MOFSL OLS Fit",
            line=dict(color=MOFSL_COLOR, dash="dash"),
        )
    )
    fig_sc.add_trace(
        go.Scatter(
            x=x_line,
            y=[sens["geojit"]["ols_alpha_pct"] + sens["geojit"]["ols_beta_to_nifty"] * x for x in x_line],
            mode="lines",
            name="Geojit OLS Fit",
            line=dict(color=GEOJIT_COLOR, dash="dash"),
        )
    )
    fig_sc.update_layout(
        height=400,
        xaxis_title="Nifty 50 Annual Return (%)",
        yaxis_title="Company Revenue YoY Growth (%)",
        plot_bgcolor="white",
    )
    st.plotly_chart(fig_sc, use_container_width=True)

    st.subheader("Accounting & Statistical Audit Reconciliation")
    for note in ACCOUNTING_AUDIT_NOTES:
        st.markdown(
            f"""
            <div class="audit-box">
                <strong>{note['id']} | {note['entity']} ({note['period']})</strong><br/>
                <em>Finding:</em> {note['finding']}<br/>
                <em>Treatment:</em> {note['analytical_treatment']}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("India Macroeconomic & Financial Services GVA Backdrop (FY17–FY24, CMIE Economic Outlook)")
    macro_df = pd.DataFrame(
        {
            "FY": YEARS_8,
            "GDP Growth (%)": MACRO_SERIES["gdp_growth_pct"],
            "CPI Inflation (%)": MACRO_SERIES["cpi_inflation_pct"],
            "RBI Repo Rate (%)": MACRO_SERIES["rbi_repo_rate_pct"],
            "Nifty 50 Return (%)": MACRO_SERIES["nifty50_return_pct"],
            "BSE Sensex Return (%)": MACRO_SERIES["sensex_return_pct"],
        }
    )
    st.dataframe(macro_df, use_container_width=True, hide_index=True)

# --- TAB 5: Cycle Stress-Test & Strategic Simulator ---
with tab5:
    st.subheader("Interactive Market-Cycle Stress-Test & Recurring-Fee Mix Simulator")
    st.caption(
        "Adjust the sidebar sliders to stress-test FY24 baseline revenue under a Nifty 50 shock "
        "and quantify the revenue stabilization from shifting toward recurring PMS / MF / Wealth fees."
    )

    sim = simulate_market_cycle_stress_test(nifty_shock, recurring_shift)
    m_sim = sim["firms"]["MOFSL"]
    g_sim = sim["firms"]["Geojit"]

    sc1, sc2, sc3, sc4 = st.columns(4)
    sc1.metric(
        "Nifty 50 Scenario",
        f"{nifty_shock:+.1f}%",
        f"Recurring Fee Shift: +{recurring_shift:.0f}%",
        help="Active equity-market shock and recurring fee-mix shift selected in the sidebar stress-test controls.",
    )
    sc2.metric(
        "MOFSL Projected Revenue",
        f"₹{m_sim['projected_revenue_stabilized_cr']:,.0f} Cr",
        f"Buffer vs. Base: ₹{m_sim['revenue_buffer_cr']:+,.1f} Cr",
        help="Projected MOFSL revenue after applying the Nifty shock and recurring-fee stabilization buffer.",
    )
    sc3.metric(
        "Geojit Projected Revenue",
        f"₹{g_sim['projected_revenue_stabilized_cr']:,.0f} Cr",
        f"Buffer vs. Base: ₹{g_sim['revenue_buffer_cr']:+,.1f} Cr",
        help="Projected Geojit revenue after applying the Nifty shock and recurring-fee stabilization buffer.",
    )
    sc4.metric(
        "Beta Dampening Factor",
        f"{sim['beta_dampener']:.2f}x",
        "Lower cyclical sensitivity",
        help="Multiplier showing how much shifting toward recurring wealth/PMS fees reduces equity-cycle revenue volatility.",
    )

    fig_sim = go.Figure()
    firms = ["MOFSL", "Geojit"]
    fig_sim.add_trace(
        go.Bar(
            x=firms,
            y=[m_sim["base_fy24_revenue_cr"], g_sim["base_fy24_revenue_cr"]],
            name="FY24 Actual Base (₹ Cr)",
            marker_color="#64748B",
        )
    )
    fig_sim.add_trace(
        go.Bar(
            x=firms,
            y=[m_sim["projected_revenue_baseline_cr"], g_sim["projected_revenue_baseline_cr"]],
            name="Unhedged Cycle Projection (₹ Cr)",
            marker_color="#DC2626",
        )
    )
    fig_sim.add_trace(
        go.Bar(
            x=firms,
            y=[m_sim["projected_revenue_stabilized_cr"], g_sim["projected_revenue_stabilized_cr"]],
            name=f"With +{recurring_shift:.0f}% Recurring Fee Shift (₹ Cr)",
            marker_color="#16A34A",
        )
    )
    fig_sim.update_layout(
        barmode="group",
        height=370,
        yaxis_title="Revenue (₹ Crore)",
        title=f"Scenario Impact at Nifty 50 Return = {nifty_shock:+.1f}%",
        plot_bgcolor="white",
    )
    st.plotly_chart(fig_sim, use_container_width=True)

    st.divider()
    st.subheader("4 Prioritized Strategic Recommendations")
    rec_df = pd.DataFrame(STRATEGIC_RECOMMENDATIONS)
    rec_df.columns = ["Code", "Strategic Pillar", "Action Plan", "Target KPI Impact", "Priority"]
    st.dataframe(rec_df, use_container_width=True, hide_index=True)

    st.caption(
        "Disclaimer: The stress-test simulator is an illustrative linear OLS sensitivity model built "
        "on 6-year historical annual data (FY19–FY24) for educational and analytical benchmarking only; "
        "not investment advice."
    )
