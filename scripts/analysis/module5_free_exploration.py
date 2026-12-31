#!/usr/bin/env python3
"""Module 5 : Exploration libre (taille, opacité, femmes hors MASI, concentration scolaire, gouvernance)."""
from __future__ import annotations

import math
from collections import Counter

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from common import (
    TABLES_DIR, build_merged, ensure_tables_dir, load_all,
)


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, signals = load_all()
    df = build_merged(companies, individuals, mandates)
    cur = df[(df["role_type"] == "CEO") & (df["is_current_b"])].copy()

    # --- 5A. Firm size effects (log revenue) on active CEOs ---
    sized = cur.dropna(subset=["revenue_num"]).copy()
    sized = sized[sized["revenue_num"] > 0].copy()
    sized["log_rev"] = np.log10(sized["revenue_num"])
    sized["rev_q"] = pd.qcut(sized["revenue_num"], 4, labels=["Q1_plus_petit", "Q2", "Q3", "Q4_plus_grand"])
    sized["is_dissoc"] = sized["governance_structure"] == "moniste_dissocie"
    sized["fr_ge_k"] = np.where(sized["school_known"], sized["is_fr_ge"].astype(float), np.nan)
    sized["ma_ge_k"] = np.where(sized["school_known"], sized["is_ma_ge"].astype(float), np.nan)
    sized["cons_k"] = np.where(sized["consulting_or_ib_stint"].isin(["true", "false"]), (sized["consulting_or_ib_stint"] == "true").astype(float), np.nan)
    sized["intl_k"] = np.where(sized["international_career"].isin(["true", "false"]), (sized["international_career"] == "true").astype(float), np.nan)
    sized["neg_f"] = sized["neg_conf"].astype(float)
    sized["fem_f"] = sized["is_female"].astype(float)

    size_rows = []
    for q in ["Q1_plus_petit", "Q2", "Q3", "Q4_plus_grand"]:
        s = sized[sized["rev_q"] == q]
        sk = s.dropna(subset=["fr_ge_k"])
        ck = s.dropna(subset=["cons_k"])
        ik = s.dropna(subset=["intl_k"])
        size_rows.append({
            "quartile": q, "n": len(s),
            "rev_min_mad_m": round(float(s["revenue_num"].min()), 0),
            "rev_max_mad_m": round(float(s["revenue_num"].max()), 0),
            "school_cov_pct": round(100 * len(sk) / len(s), 1) if len(s) else math.nan,
            "neg_conf_pct": round(100 * s["neg_f"].mean(), 1),
            "fr_ge_pct": round(100 * sk["fr_ge_k"].mean(), 1) if len(sk) else math.nan,
            "ma_ge_pct": round(100 * sk["ma_ge_k"].mean(), 1) if len(sk) else math.nan,
            "cons_ib_pct": round(100 * ck["cons_k"].mean(), 1) if len(ck) else math.nan,
            "intl_car_pct": round(100 * ik["intl_k"].mean(), 1) if len(ik) else math.nan,
            "female_pct": round(100 * s["fem_f"].mean(), 1),
            "dissociated_pct": round(100 * s["is_dissoc"].mean(), 1),
        })
    # Spearman correlations with log10(revenue)
    for col, lbl in [("fr_ge_k", "fr_ge"), ("ma_ge_k", "ma_ge"), ("cons_k", "consulting_ib"),
                     ("intl_k", "intl_career"), ("neg_f", "opacity_neg_conf"), ("fem_f", "female"), ("is_dissoc", "moniste_dissocie")]:
        sub = sized.dropna(subset=[col])
        rho, pv = stats.spearmanr(sub["log_rev"], sub[col].astype(float))
        size_rows.append({
            "quartile": f"SPEARMAN_{lbl}", "n": len(sub),
            "rev_min_mad_m": round(float(rho), 3), "rev_max_mad_m": round(float(pv), 5),
            "school_cov_pct": math.nan, "neg_conf_pct": math.nan, "fr_ge_pct": math.nan,
            "ma_ge_pct": math.nan, "cons_ib_pct": math.nan, "intl_car_pct": math.nan,
            "female_pct": math.nan, "dissociated_pct": math.nan,
        })
    df_size = pd.DataFrame(size_rows)
    df_size.to_csv(TABLES_DIR / "m5_size_effects.csv", index=False, encoding="utf-8")

    # --- 5B. Opacity determinants ([NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]) ---
    op_rows = []
    for dim_col in ["ownership_regime", "sector"]:
        for val, s in cur.groupby(dim_col):
            op_rows.append({
                "dimension": dim_col, "group": val, "n": len(s),
                "neg_conf_n": int(s["neg_conf"].sum()),
                "neg_conf_pct": round(100 * s["neg_conf"].mean(), 1),
                "school_known_pct": round(100 * s["school_known"].mean(), 1),
            })
    # Logit on opacity: regime (ref listed_private) + log10(rev) + is_masi_2026
    op_reg_df = sized[sized["ownership_regime"].isin(["listed_private", "eep_public", "unlisted_family", "foreign_subsidiary"])].copy()
    Xo = pd.concat([
        pd.get_dummies(op_reg_df["ownership_regime"], drop_first=False, dtype=float)[["eep_public", "unlisted_family", "foreign_subsidiary"]],
        op_reg_df[["log_rev"]],
        op_reg_df["is_masi_2026_b"].astype(float).rename("is_masi_2026"),
    ], axis=1)
    Xo = sm.add_constant(Xo)
    try:
        mod_op = sm.Logit(op_reg_df["neg_conf"].astype(float), Xo).fit(disp=False, maxiter=200)
        for term in mod_op.params.index:
            op_rows.append({
                "dimension": "logit_opacity_n" + str(len(op_reg_df)),
                "group": term, "n": len(op_reg_df),
                "neg_conf_n": int(round(math.exp(max(-10, min(10, float(mod_op.params[term])))), 2) * 100) if False else int(op_reg_df["neg_conf"].sum()),
                "neg_conf_pct": round(float(mod_op.params[term]), 3),
                "school_known_pct": round(float(mod_op.pvalues[term]), 5),
            })
    except Exception:
        pass
    df_op = pd.DataFrame(op_rows)
    df_op.to_csv(TABLES_DIR / "m5_opacity_determinants.csv", index=False, encoding="utf-8")

    # --- 5C. Women CEOs 2026 across all regimes (MASI vs non-MASI) ---
    women = cur[cur["is_female"]].copy().sort_values(["is_masi_2026_b", "ownership_regime", "company_id"], ascending=[False, True, True])
    w_cols = ["company_id", "company_name", "ownership_regime", "sector", "is_masi_2026",
              "individual_id", "full_name", "accession_mode", "primary_school_name",
              "primary_school_category", "dominant_function_pre_ceo", "start_date"]
    df_women = women[w_cols].copy()
    df_women.to_csv(TABLES_DIR / "m5_women_ceos_all_regimes.csv", index=False, encoding="utf-8")

    # --- 5D. School concentration (HHI, Top 3, Top 5, Top 10) ---
    n1 = df[(df["role_type"] == "COMEX_N1") & (df["is_current_b"])]
    panel = df[(df["role_type"] == "CEO") & (df["in_longitudinal_panel_2000_2026_b"])]
    segs = [
        ("CEO_Top25_2026", cur[cur["in_n1_control_sample_b"]]),
        ("CEO_MASI_2026", cur[cur["is_masi_2026_b"]]),
        ("CEO_EEP_2026", cur[cur["ownership_regime"] == "eep_public"]),
        ("CEO_Foreign_2026", cur[cur["ownership_regime"] == "foreign_subsidiary"]),
        ("CEO_Family_2026", cur[cur["ownership_regime"] == "unlisted_family"]),
        ("COMEX_N1_2026", n1),
        ("Panel_2000_2007", panel[panel["cohort"] == "2000-2007"]),
        ("Panel_2021_2026", panel[panel["cohort"] == "2021-2026"]),
    ]
    conc_rows = []
    for sname, sdf in segs:
        sch = sdf["primary_school_name"].map(lambda x: x.strip())
        sch = sch[sch != ""]
        cnt = Counter(sch)
        n = len(sch)
        if n == 0:
            continue
        shares = [v / n for v in cnt.values()]
        hhi = sum(p * p for p in shares) * 10000
        top = cnt.most_common(10)
        conc_rows.append({
            "segment": sname,
            "n_known_school": n,
            "n_distinct_schools": len(cnt),
            "hhi_0_10000": round(hhi, 0),
            "top3_share_pct": round(100 * sum(v for _, v in top[:3]) / n, 1),
            "top5_share_pct": round(100 * sum(v for _, v in top[:5]) / n, 1),
            "top10_share_pct": round(100 * sum(v for _, v in top[:10]) / n, 1),
            "top5_schools": ";".join(f"{k}:{v}" for k, v in top[:5]),
        })
    df_conc = pd.DataFrame(conc_rows)
    df_conc.to_csv(TABLES_DIR / "m5_school_concentration.csv", index=False, encoding="utf-8")

    # --- 5E. Governance architecture 2026 + signals.jsonl quantitative digest ---
    act = companies[companies["status_2026"] == "active"].copy()
    gov_rows = []
    for (reg, gstr), s in act.groupby(["ownership_regime", "governance_structure"]):
        gov_rows.append({
            "dimension": "regime_x_governance", "key": f"{reg}|{gstr}", "count": len(s),
            "pct_of_active_masi": round(100 * s["is_masi_2026_b"].sum() / act["is_masi_2026_b"].sum(), 1),
        })
    for st, cnt in Counter(s["signal_type"] for s in signals).most_common(15):
        gov_rows.append({
            "dimension": "signal_type_top15", "key": st, "count": cnt, "pct_of_active_masi": math.nan,
        })
    # Count recent 2024-2026 signals
    sig_yr = Counter(str(s["date"])[:4] for s in signals)
    for yr in sorted(sig_yr.keys()):
        if int(yr) >= 2020:
            gov_rows.append({"dimension": "signals_by_year", "key": yr, "count": sig_yr[yr], "pct_of_active_masi": math.nan})
    df_gov = pd.DataFrame(gov_rows)
    df_gov.to_csv(TABLES_DIR / "m5_governance_architecture.csv", index=False, encoding="utf-8")

    return {
        "size": df_size,
        "opacity": df_op,
        "women": df_women,
        "concentration": df_conc,
        "governance": df_gov,
        "n_active_companies": len(act),
        "n_dualiste_active": int((act["governance_structure"] == "dualiste").sum()),
        "n_dissocie_active": int((act["governance_structure"] == "moniste_dissocie").sum()),
        "n_cumule_active": int((act["governance_structure"] == "moniste_cumule").sum()),
        "n_signals_total": len(signals),
    }


if __name__ == "__main__":
    res = run()
    print("Module 5 OK:", len(res["women"]), "women CEOs 2026 |", res["n_dualiste_active"], "dualiste active")
    print(res["concentration"][["segment", "n_known_school", "hhi_0_10000", "top3_share_pct", "top5_schools"]].to_string(index=False))
