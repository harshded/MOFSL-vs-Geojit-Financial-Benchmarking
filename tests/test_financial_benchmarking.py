"""Unit tests for the MOFSL vs. Geojit Financial Benchmarking Engine."""

from __future__ import annotations

import pathlib
import pytest

from src.financial_benchmarking import (
    GEOJIT_METRICS,
    MACRO_SERIES,
    MOFSL_METRICS,
    PEER_REVENUE_FY24,
    YEARS_6,
    YEARS_8,
    audit_accounting_anomalies,
    compute_cagr,
    compute_dupont_decomposition,
    compute_macro_sensitivity,
    compute_ols_beta,
    compute_pearson,
    compute_regime_summary,
    compute_spearman,
    compute_yoy_growth,
    get_fy24_scorecard,
    simulate_market_cycle_stress_test,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_cagr_matches_verified_capstone_figures() -> None:
    mofsl_cagr = compute_cagr(MOFSL_METRICS["revenue_6yr_cr"][0], MOFSL_METRICS["revenue_6yr_cr"][-1], 5)
    geojit_cagr = compute_cagr(GEOJIT_METRICS["revenue_6yr_cr"][0], GEOJIT_METRICS["revenue_6yr_cr"][-1], 5)
    assert round(mofsl_cagr, 2) == 28.55
    assert round(geojit_cagr, 2) == 21.38


def test_cagr_rejects_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        compute_cagr(0.0, 100.0, 5)
    with pytest.raises(ValueError):
        compute_cagr(100.0, 200.0, 0)


def test_yoy_growth_matches_capstone_table18() -> None:
    m_yoy = compute_yoy_growth(MOFSL_METRICS["revenue_8yr_cr"])[2:]
    g_yoy = compute_yoy_growth(GEOJIT_METRICS["revenue_8yr_cr"])[2:]
    assert [round(v, 2) for v in m_yoy if v is not None] == [-4.99, 7.99, 55.77, 17.60, 9.14, 62.60]
    assert [round(v, 2) for v in g_yoy if v is not None] == [-14.47, 1.38, 40.44, 18.60, -10.11, 73.56]


def test_regime_summary_matches_capstone_table24() -> None:
    regimes = compute_regime_summary()
    assert len(regimes) == 3
    assert regimes[0]["mofsl_avg_revenue_cr"] == 951.26
    assert regimes[1]["mofsl_avg_revenue_cr"] == 1828.49
    assert regimes[2]["mofsl_avg_revenue_cr"] == 3375.16
    assert regimes[0]["geojit_avg_revenue_cr"] == 295.67
    assert regimes[1]["geojit_avg_revenue_cr"] == 348.50
    assert regimes[2]["geojit_avg_revenue_cr"] == 556.73


def test_dupont_decomposition_equity_multiplier() -> None:
    dupont = compute_dupont_decomposition()
    assert len(dupont) == len(YEARS_6)
    fy24 = dupont[-1]
    assert fy24["year"] == "FY24"
    # MOFSL uses higher leverage (D/E 1.14x -> EM 3.05x) vs Geojit (D/E 0.46x -> EM 2.12x)
    assert fy24["mofsl_equity_multiplier"] == round(25.19 / 8.26, 2)
    assert fy24["geojit_equity_multiplier"] == round(19.74 / 9.30, 2)
    assert fy24["mofsl_equity_multiplier"] > fy24["geojit_equity_multiplier"]


def test_macro_sensitivity_stationary_vs_level_reconciliation() -> None:
    sens = compute_macro_sensitivity()
    assert sens["mofsl"]["pearson_yoy_vs_nifty"] == pytest.approx(0.7046, abs=1e-3)
    assert sens["geojit"]["pearson_yoy_vs_nifty"] == pytest.approx(0.5745, abs=1e-3)
    assert sens["mofsl"]["pearson_level_vs_nifty_8yr"] == pytest.approx(0.2176, abs=1e-3)
    assert sens["geojit"]["pearson_level_vs_nifty_8yr"] == pytest.approx(0.3015, abs=1e-3)
    assert sens["mofsl"]["ols_beta_to_nifty"] > 0
    assert sens["geojit"]["ols_beta_to_nifty"] > 0


def test_pearson_spearman_and_ols_edge_cases() -> None:
    assert compute_pearson([1, 2, 3], [2, 4, 6]) == pytest.approx(1.0)
    assert compute_spearman([1, 2, 3, 4], [10, 20, 20, 40]) == pytest.approx(0.9487, abs=1e-3)
    alpha, beta, r2 = compute_ols_beta([1, 2, 3], [3, 5, 7])
    assert alpha == pytest.approx(1.0)
    assert beta == pytest.approx(2.0)
    assert r2 == pytest.approx(1.0)


def test_stress_test_buffer_behaves_monotonically_in_downturn() -> None:
    bear_no_shift = simulate_market_cycle_stress_test(-25.0, 0.0)
    bear_with_shift = simulate_market_cycle_stress_test(-25.0, 20.0)
    assert bear_no_shift["firms"]["MOFSL"]["revenue_buffer_cr"] == 0.0
    assert bear_with_shift["firms"]["MOFSL"]["revenue_buffer_cr"] > 0.0
    assert bear_with_shift["firms"]["Geojit"]["revenue_buffer_cr"] > 0.0

    with pytest.raises(ValueError):
        simulate_market_cycle_stress_test(-60.0, 10.0)
    with pytest.raises(ValueError):
        simulate_market_cycle_stress_test(10.0, 50.0)


def test_scorecard_peers_and_audit_notes_completeness() -> None:
    assert len(YEARS_8) == 8
    assert len(MACRO_SERIES["nifty50_return_pct"]) == 8
    assert len(PEER_REVENUE_FY24) == 12
    assert len(get_fy24_scorecard()) == 10
    assert len(audit_accounting_anomalies()) == 3


def test_sanitization_no_pii_or_cmie_csv_redistribution() -> None:
    forbidden_tokens = [
        "1062241595",
        "1062241599",
        "1062241606",
        "1062241610",
        "1062241640",
        "Shreya Musale",
        "Tejaswini Makode",
        "Vaishnavi Gawde",
        "Omshriyash Kanna",
        "Hallticket",
        "C:\\Users\\",
    ]
    # Ensure no raw CMIE CSV files exist anywhere in staging repo
    csv_files = list(REPO_ROOT.rglob("*.csv"))
    assert csv_files == [], f"Unexpected raw CSV files found: {csv_files}"

    text_exts = {".py", ".md", ".txt"}
    for path in REPO_ROOT.rglob("*"):
        if path.is_file() and path.suffix in text_exts and path.name != "test_financial_benchmarking.py":
            content = path.read_text(encoding="utf-8", errors="ignore")
            for token in forbidden_tokens:
                assert token not in content, f"Forbidden PII/path token '{token}' found in {path}"
