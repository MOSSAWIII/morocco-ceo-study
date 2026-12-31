#!/usr/bin/env python3
"""Module 2 : Dynamique longitudinale 2000–2026, effet de composition et survie de Kaplan-Meier."""
from __future__ import annotations

import math
import numpy as np
import pandas as pd
import statsmodels.api as sm

from common import (
    COHORT_ORDER, TABLES_DIR, build_merged, cochran_armitage_trend,
    ensure_tables_dir, kaplan_meier, load_all, logrank_test,
)


def _acc_group(mode: str) -> str:
    if mode in ("founder", "family_heir"):
        return "founder_or_family_heir"
    if mode in ("internal_promotion", "external_private_hire"):
        return "salaried_manager"
    if mode == "state_appointment":
        return "state_appointment"
    if mode == "foreign_parent_transfer":
        return "foreign_parent_transfer"
    return "unknown"


def _continuous_logit_trend(df: pd.DataFrame, y_col: str, cluster_col: str = "company_id") -> tuple[float, float, float]:
    """Logit slope per decade on start_year with cluster-robust SE. Returns (or_per_decade, p_val, n)."""
    sub = df.dropna(subset=["start_year", y_col]).copy()
    if len(sub) < 15 or sub[y_col].nunique() < 2:
        return math.nan, math.nan, len(sub)
    x = (sub["start_year"].astype(float) - 2000.0) / 10.0
    X = sm.add_constant(x)
    y = sub[y_col].astype(float)
    try:
        mod = sm.Logit(y, X).fit(disp=False, cov_type="cluster", cov_kwds={"groups": sub[cluster_col]})
        coef = float(mod.params.iloc[1])
        pval = float(mod.pvalues.iloc[1])
        return math.exp(coef), pval, len(sub)
    except Exception:
        return math.nan, math.nan, len(sub)


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, _ = load_all()
    df = build_merged(companies, individuals, mandates)
    panel = df[(df["role_type"] == "CEO") & (df["in_longitudinal_panel_2000_2026_b"])].copy()

    # Constant-perimeter companies: earliest documented start_year <= 2007
    earliest = panel.dropna(subset=["start_year"]).groupby("company_id")["start_year"].min()
    const_cos = set(earliest[earliest <= 2007].index)
    panel["in_constant_perimeter"] = panel["company_id"].isin(const_cos)

    # Derived binary columns
    panel["fr_ge_known"] = np.where(panel["school_known"], panel["is_fr_ge"].astype(float), np.nan)
    panel["ma_ge_known"] = np.where(panel["school_known"], panel["is_ma_ge"].astype(float), np.nan)
    panel["intl_known"] = np.where(panel["school_known"], (panel["school_bucket"] == "intl").astype(float), np.nan)
    panel["cons_known"] = np.where(panel["consulting_or_ib_stint"].isin(["true", "false"]), (panel["consulting_or_ib_stint"] == "true").astype(float), np.nan)
    panel["acc_group"] = panel["accession_mode"].map(_acc_group)
    panel["is_state_acc"] = np.where(panel["acc_group"] != "unknown", (panel["acc_group"] == "state_appointment").astype(float), np.nan)
    panel["is_salaried_acc"] = np.where(panel["acc_group"] != "unknown", (panel["acc_group"] == "salaried_manager").astype(float), np.nan)
    panel["is_fam_acc"] = np.where(panel["acc_group"] != "unknown", (panel["acc_group"] == "founder_or_family_heir").astype(float), np.nan)
    panel["female_f"] = panel["is_female"].astype(float)

    # --- 2A. Cohorts: Full panel vs Constant perimeter ---
    cohort_rows = []
    trend_summary = []
    for scope_name, sub_all in [("full_panel", panel[panel["cohort"].isin(COHORT_ORDER)]),
                                ("constant_perimeter_pre2008", panel[panel["in_constant_perimeter"] & panel["cohort"].isin(COHORT_ORDER)])]:
        for coh in COHORT_ORDER:
            s = sub_all[sub_all["cohort"] == coh]
            sk = s[s["school_known"]]
            ck = s.dropna(subset=["cons_known"])
            ak = s[s["acc_group"] != "unknown"]
            cohort_rows.append({
                "scope": scope_name,
                "cohort": coh,
                "n_mandates": len(s),
                "school_cov_n": len(sk),
                "school_cov_pct": round(100 * len(sk) / len(s), 1) if len(s) else math.nan,
                "ma_ge_n": int(sk["is_ma_ge"].sum()),
                "ma_ge_pct": round(100 * sk["is_ma_ge"].mean(), 1) if len(sk) else math.nan,
                "fr_ge_n": int(sk["is_fr_ge"].sum()),
                "fr_ge_pct": round(100 * sk["is_fr_ge"].mean(), 1) if len(sk) else math.nan,
                "intl_n": int((sk["school_bucket"] == "intl").sum()),
                "intl_pct": round(100 * (sk["school_bucket"] == "intl").mean(), 1) if len(sk) else math.nan,
                "female_n": int(s["is_female"].sum()),
                "female_pct": round(100 * s["is_female"].mean(), 1) if len(s) else math.nan,
                "cons_ib_cov_n": len(ck),
                "cons_ib_pct": round(100 * ck["cons_known"].mean(), 1) if len(ck) else math.nan,
                "acc_cov_n": len(ak),
                "acc_salaried_pct": round(100 * (ak["acc_group"] == "salaried_manager").mean(), 1) if len(ak) else math.nan,
                "acc_state_pct": round(100 * (ak["acc_group"] == "state_appointment").mean(), 1) if len(ak) else math.nan,
                "acc_family_pct": round(100 * (ak["acc_group"] == "founder_or_family_heir").mean(), 1) if len(ak) else math.nan,
            })

        # Cochran-Armitage & continuous logit trends
        for var, lbl in [
            ("ma_ge_known", "Grande École marocaine"),
            ("fr_ge_known", "Grande École française"),
            ("intl_known", "Diplôme international"),
            ("female_f", "Femme (genre F)"),
            ("cons_known", "Passage conseil / IB"),
            ("is_salaried_acc", "Accession manager salarié"),
            ("is_state_acc", "Accession nomination publique"),
            ("is_fam_acc", "Accession fondateur/héritier"),
        ]:
            succ, tots = [], []
            for coh in COHORT_ORDER:
                sv = sub_all[sub_all["cohort"] == coh][var].dropna()
                succ.append(int(sv.sum()))
                tots.append(len(sv))
            z_ca, p_ca = cochran_armitage_trend(succ, tots)
            or_dec, p_logit, n_logit = _continuous_logit_trend(sub_all, var)
            trend_summary.append({
                "scope": scope_name,
                "variable": var,
                "label": lbl,
                "n_obs": sum(tots),
                "ca_z": round(z_ca, 2) if math.isfinite(z_ca) else math.nan,
                "ca_p": round(p_ca, 5) if math.isfinite(p_ca) else math.nan,
                "logit_or_per_decade": round(or_dec, 2) if math.isfinite(or_dec) else math.nan,
                "logit_p_cluster": round(p_logit, 5) if math.isfinite(p_logit) else math.nan,
            })

    df_cohorts = pd.DataFrame(cohort_rows)
    df_cohorts.to_csv(TABLES_DIR / "m2_cohorts_full_vs_constant.csv", index=False, encoding="utf-8")
    df_trends = pd.DataFrame(trend_summary)
    df_trends.to_csv(TABLES_DIR / "m2_cohort_trends.csv", index=False, encoding="utf-8")

    # --- 2B. Moroccan school breakthrough by regime ---
    reg_slices = [
        ("eep_public", panel["ownership_regime"] == "eep_public"),
        ("listed_private_masi", (panel["ownership_regime"] == "listed_private") & (panel["is_masi_2026_b"])),
        ("top25_masi", panel["in_n1_control_sample_b"]),
        ("foreign_subsidiary", panel["ownership_regime"] == "foreign_subsidiary"),
    ]
    ma_reg_rows = []
    for rname, mask in reg_slices:
        sub = panel[mask & panel["cohort"].isin(COHORT_ORDER)]
        for coh in COHORT_ORDER:
            s = sub[sub["cohort"] == coh]
            sk = s[s["school_known"]]
            ma_reg_rows.append({
                "segment": rname,
                "cohort": coh,
                "n_mandates": len(s),
                "school_cov_n": len(sk),
                "ma_ge_n": int(sk["is_ma_ge"].sum()),
                "ma_ge_pct": round(100 * sk["is_ma_ge"].mean(), 1) if len(sk) else math.nan,
                "fr_ge_n": int(sk["is_fr_ge"].sum()),
                "fr_ge_pct": round(100 * sk["is_fr_ge"].mean(), 1) if len(sk) else math.nan,
            })
        # Trend test inside segment
        succ = [int(sub[sub["cohort"] == c]["ma_ge_known"].dropna().sum()) for c in COHORT_ORDER]
        tots = [int(sub[sub["cohort"] == c]["ma_ge_known"].notna().sum()) for c in COHORT_ORDER]
        z_ca, p_ca = cochran_armitage_trend(succ, tots)
        ma_reg_rows.append({
            "segment": rname, "cohort": "TREND_CA", "n_mandates": int(sum(tots)),
            "school_cov_n": int(sum(tots)), "ma_ge_n": int(sum(succ)),
            "ma_ge_pct": round(z_ca, 2) if math.isfinite(z_ca) else math.nan,
            "fr_ge_n": 0, "fr_ge_pct": round(p_ca, 5) if math.isfinite(p_ca) else math.nan,
        })
    df_ma_reg = pd.DataFrame(ma_reg_rows)
    df_ma_reg.to_csv(TABLES_DIR / "m2_moroccan_schools_by_regime.csv", index=False, encoding="utf-8")

    # --- 2C. Kaplan-Meier survival & log-rank (all dated vs start_year >= 2000 sensitivity) ---
    dated = panel.dropna(subset=["duration_years"]).copy()
    km_rows = []
    lr_rows = []
    for sample_name, s_df in [("all_dated_panel", dated), ("entrants_2000_plus", dated[dated["start_year"] >= 2000])]:
        # Overall
        km_all = kaplan_meier(s_df["duration_years"].values, s_df["event_ended"].values)
        km_rows.append(_km_row(sample_name, "overall", "ALL", km_all))

        # By ownership_regime (4 main regimes)
        reg_sub = s_df[s_df["ownership_regime"].isin(["listed_private", "eep_public", "foreign_subsidiary", "mixed_state_private"])].copy()
        for reg in sorted(reg_sub["ownership_regime"].unique()):
            g = reg_sub[reg_sub["ownership_regime"] == reg]
            km_rows.append(_km_row(sample_name, "ownership_regime", reg, kaplan_meier(g["duration_years"].values, g["event_ended"].values)))
        # Log-rank across 3 main panel regimes (listed_private, eep_public, foreign_subsidiary)
        reg3 = s_df[s_df["ownership_regime"].isin(["listed_private", "eep_public", "foreign_subsidiary"])]
        chi2_r, p_r, dof_r = logrank_test(reg3["duration_years"].values, reg3["event_ended"].values, reg3["ownership_regime"].values)
        lr_rows.append({"sample": sample_name, "factor": "ownership_regime_3main", "comparison": "listed_private vs eep_public vs foreign_subsidiary",
                        "n": len(reg3), "chi2": round(chi2_r, 3), "dof": dof_r, "p_value": round(p_r, 5) if math.isfinite(p_r) else math.nan})

        # Pairwise regime log-rank
        for g1, g2 in [("listed_private", "eep_public"), ("listed_private", "foreign_subsidiary"), ("eep_public", "foreign_subsidiary")]:
            pair = s_df[s_df["ownership_regime"].isin([g1, g2])]
            c2, pv, df_ = logrank_test(pair["duration_years"].values, pair["event_ended"].values, pair["ownership_regime"].values)
            lr_rows.append({"sample": sample_name, "factor": "ownership_regime_pair", "comparison": f"{g1} vs {g2}",
                            "n": len(pair), "chi2": round(c2, 3), "dof": df_, "p_value": round(pv, 5) if math.isfinite(pv) else math.nan})

        # By accession_mode group
        acc_sub = s_df[s_df["acc_group"] != "unknown"].copy()
        for ag in ["founder_or_family_heir", "salaried_manager", "state_appointment", "foreign_parent_transfer"]:
            g = acc_sub[acc_sub["acc_group"] == ag]
            if len(g):
                km_rows.append(_km_row(sample_name, "accession_group", ag, kaplan_meier(g["duration_years"].values, g["event_ended"].values)))
        c2a, pva, dfa = logrank_test(acc_sub["duration_years"].values, acc_sub["event_ended"].values, acc_sub["acc_group"].values)
        lr_rows.append({"sample": sample_name, "factor": "accession_group_4way", "comparison": "4 grouped accession modes",
                        "n": len(acc_sub), "chi2": round(c2a, 3), "dof": dfa, "p_value": round(pva, 5) if math.isfinite(pva) else math.nan})

    df_km = pd.DataFrame(km_rows)
    df_lr = pd.DataFrame(lr_rows)
    df_km.to_csv(TABLES_DIR / "m2_km_survival_summary.csv", index=False, encoding="utf-8")
    df_lr.to_csv(TABLES_DIR / "m2_logrank_tests.csv", index=False, encoding="utf-8")

    return {
        "n_panel": len(panel),
        "n_dated": len(dated),
        "n_constant_cos": len(const_cos),
        "cohorts": df_cohorts,
        "trends": df_trends,
        "ma_by_regime": df_ma_reg,
        "km": df_km,
        "logrank": df_lr,
    }


def _km_row(sample: str, factor: str, group: str, km: dict) -> dict:
    return {
        "sample": sample, "factor": factor, "group": group,
        "n": km["n"], "events_ended": km["events"], "censored_2026": km["censored"],
        "median_years": round(km["median"], 2) if math.isfinite(km["median"]) else math.nan,
        "median_ci_lo": round(km["median_lo"], 2) if math.isfinite(km["median_lo"]) else math.nan,
        "median_ci_hi": round(km["median_hi"], 2) if math.isfinite(km["median_hi"]) else math.nan,
        "surv_5y_pct": round(100 * km["s5"], 1) if math.isfinite(km["s5"]) else math.nan,
        "surv_10y_pct": round(100 * km["s10"], 1) if math.isfinite(km["s10"]) else math.nan,
        "rmst_15y": round(km["rmst_15"], 2) if math.isfinite(km["rmst_15"]) else math.nan,
    }


if __name__ == "__main__":
    res = run()
    print("Module 2 OK:", res["n_panel"], "panel mandates,", res["n_constant_cos"], "pre-2008 constant-perimeter cos")
    print(res["trends"].to_string(index=False))
    print(res["km"].to_string(index=False))
