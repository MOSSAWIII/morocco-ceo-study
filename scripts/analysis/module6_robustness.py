#!/usr/bin/env python3
"""Module 6 : Tests de robustesse économétrique et structurelle (Task Packet 5I).

Exporte 4 tables dans reports/tables/ :
1. m6_ipw_aging_robustness.csv                 — Biais de sélection MNAR sur l'âge/diplôme (IPW + bornes + tipping point).
2. m6_independent_groups.csv                   — Dépendance intra-groupe (groupes racines + pondération 1/k + empreinte holdings).
3. m6_governance_power_heterogeneity.csv       — Hétérogénéité du pouvoir réel derrière CEO (PDG cumulé vs DG dissocié vs Directoire vs EEP).
4. m6_historical_regime_and_n1_sensitivity.csv — Régime historique (regime_at_mandate_start) vs 2026 + sensibilité general_management & taille COMEX.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from common import (
    COHORT_ORDER, MAIN_REGIMES, TABLES_DIR,
    build_merged, cochran_armitage_trend, cramers_v, ensure_tables_dir,
    firth_logit, kaplan_meier, load_all, logrank_test,
)


def _wmean(vals: np.ndarray, weights: np.ndarray) -> float:
    ok = np.isfinite(vals) & np.isfinite(weights) & (weights > 0)
    if not ok.any():
        return math.nan
    return float(np.sum(vals[ok] * weights[ok]) / np.sum(weights[ok]))


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, _ = load_all()
    df = build_merged(companies, individuals, mandates)

    # =========================================================================
    # 1. m6_ipw_aging_robustness.csv — MNAR Selection Bias (IPW + Sensitivity)
    # =========================================================================
    panel_ceo = df[(df["role_type"] == "CEO") & (df["in_longitudinal_panel_2000_2026_b"])].copy()
    p2k = panel_ceo[
        (panel_ceo["start_year"] >= 2000)
        & (~panel_ceo["accession_mode"].isin(["founder", "family_heir"]))
        & (panel_ceo["ownership_regime"].isin(["listed_private", "eep_public", "foreign_subsidiary"]))
    ].copy()
    p2k["obs_age"] = p2k["age_at_start_imp"].notna().astype(int)
    p2k["start_year_dec"] = (p2k["start_year"] - 2000.0) / 10.0
    p2k["is_eep"] = (p2k["ownership_regime"] == "eep_public").astype(float)
    p2k["is_for"] = (p2k["ownership_regime"] == "foreign_subsidiary").astype(float)
    p2k["is_ext"] = (p2k["accession_mode"] == "external_private_hire").astype(float)
    p2k["is_state"] = (p2k["accession_mode"] == "state_appointment").astype(float)
    p2k["is_fpt"] = (p2k["accession_mode"] == "foreign_parent_transfer").astype(float)
    p2k["is_ma_ge_f"] = p2k["is_ma_ge"].astype(float)
    p2k["is_fr_ge_f"] = p2k["is_fr_ge"].astype(float)
    p2k["is_fem_f"] = p2k["is_female"].astype(float)

    ipw_rows: list[dict] = []
    for pr in ["2000-2007", "2008-2015", "2016-2020", "2021-2026"]:
        s = p2k[p2k["cohort"] == pr]
        ipw_rows.append({
            "section": "coverage_by_period", "model_or_scenario": pr,
            "n": len(s), "n_obs_age": int(s["obs_age"].sum()),
            "obs_rate_pct": round(100 * float(s["obs_age"].mean()), 1) if len(s) else math.nan,
            "slope_yrs_per_dec": math.nan, "se": math.nan, "p_value": math.nan,
            "detail": f"med_age_obs={s['age_at_start_imp'].median():.1f}" if s["age_at_start_imp"].notna().any() else "",
        })

    sel_cols = ["start_year_dec", "is_eep", "is_for", "is_ma_ge_f", "is_fr_ge_f", "is_fem_f"]
    X_sel = sm.add_constant(p2k[sel_cols].astype(float))
    sel_fit = sm.Logit(p2k["obs_age"].astype(float), X_sel).fit(disp=False, maxiter=200)
    p_hat = np.clip(sel_fit.predict(X_sel).values, 0.08, 0.98)
    p_bar = float(p2k["obs_age"].mean())
    w_ipw = np.clip(p_bar / p_hat, 0.2, 5.0)
    p2k["ipw_weight"] = w_ipw

    for term in sel_fit.params.index:
        ipw_rows.append({
            "section": "selection_logit", "model_or_scenario": term,
            "n": len(p2k), "n_obs_age": int(p2k["obs_age"].sum()),
            "obs_rate_pct": round(100 * p_bar, 1),
            "slope_yrs_per_dec": round(float(sel_fit.params[term]), 3),
            "se": round(float(sel_fit.bse[term]), 3),
            "p_value": round(float(sel_fit.pvalues[term]), 5),
            "detail": f"OR={math.exp(np.clip(float(sel_fit.params[term]), -10, 10)):.2f}",
        })

    obs_df = p2k[p2k["obs_age"] == 1].copy()
    specs = [
        ("M1_unadjusted", ["start_year_dec"]),
        ("M2_regime_accession", ["start_year_dec", "is_eep", "is_for", "is_ext", "is_state", "is_fpt"]),
        ("M3_full_controls", ["start_year_dec", "is_eep", "is_for", "is_ext", "is_state", "is_fpt", "is_ma_ge_f", "is_fem_f"]),
    ]
    y_obs = obs_df["age_at_start_imp"].astype(float)
    for mname, cols in specs:
        Xm = sm.add_constant(obs_df[cols].astype(float))
        f_unw = sm.OLS(y_obs, Xm).fit(cov_type="HC3")
        f_ipw = sm.WLS(y_obs, Xm, weights=obs_df["ipw_weight"].astype(float)).fit(cov_type="HC3")
        ipw_rows.append({
            "section": "unweighted_vs_ipw", "model_or_scenario": f"{mname}:unweighted",
            "n": len(obs_df), "n_obs_age": len(obs_df), "obs_rate_pct": round(100 * p_bar, 1),
            "slope_yrs_per_dec": round(float(f_unw.params["start_year_dec"]), 3),
            "se": round(float(f_unw.bse["start_year_dec"]), 3),
            "p_value": round(float(f_unw.pvalues["start_year_dec"]), 5),
            "detail": f"R2={f_unw.rsquared:.3f}",
        })
        ipw_rows.append({
            "section": "unweighted_vs_ipw", "model_or_scenario": f"{mname}:ipw_stabilized",
            "n": len(obs_df), "n_obs_age": len(obs_df), "obs_rate_pct": round(100 * p_bar, 1),
            "slope_yrs_per_dec": round(float(f_ipw.params["start_year_dec"]), 3),
            "se": round(float(f_ipw.bse["start_year_dec"]), 3),
            "p_value": round(float(f_ipw.pvalues["start_year_dec"]), 5),
            "detail": f"R2={f_ipw.rsquared:.3f} | w_range=[{obs_df['ipw_weight'].min():.2f},{obs_df['ipw_weight'].max():.2f}]",
        })

    period_meds = {
        pr: float(p2k[(p2k["cohort"] == pr) & (p2k["obs_age"] == 1)]["age_at_start_imp"].median())
        for pr in ["2000-2007", "2008-2015", "2016-2020", "2021-2026"]
    }
    med_2126 = period_meds["2021-2026"]
    obs_2126_pct = round(100 * float(p2k[p2k["cohort"] == "2021-2026"]["obs_age"].mean()), 1)
    for delta in (-6.0, -5.0, -4.0, -3.0, -2.0, -1.0, 0.0, 2.0, 4.0):
        imp_age = np.where(
            p2k["obs_age"] == 1,
            p2k["age_at_start_imp"],
            np.where(p2k["cohort"] == "2021-2026", med_2126 + delta, p2k["cohort"].map(period_meds)),
        )
        fb = sm.OLS(imp_age, sm.add_constant(p2k[["start_year_dec"]].astype(float))).fit(cov_type="HC3")
        ipw_rows.append({
            "section": "mnar_bounds_2021_2026", "model_or_scenario": f"delta={delta:+.1f}y",
            "n": len(p2k), "n_obs_age": int(p2k["obs_age"].sum()),
            "obs_rate_pct": obs_2126_pct,
            "slope_yrs_per_dec": round(float(fb.params["start_year_dec"]), 3),
            "se": round(float(fb.bse["start_year_dec"]), 3),
            "p_value": round(float(fb.pvalues["start_year_dec"]), 5),
            "detail": f"missing_2126_imputed_at={med_2126+delta:.1f}y",
        })

    tip_delta = math.nan
    for step in range(0, 61):
        d = -0.25 * step
        imp_age = np.where(
            p2k["obs_age"] == 1,
            p2k["age_at_start_imp"],
            np.where(p2k["cohort"] == "2021-2026", med_2126 + d, p2k["cohort"].map(period_meds)),
        )
        fb = sm.OLS(imp_age, sm.add_constant(p2k[["start_year_dec"]].astype(float))).fit(cov_type="HC3")
        if float(fb.pvalues["start_year_dec"]) >= 0.05:
            tip_delta = d
            break
    ipw_rows.append({
        "section": "mnar_tipping_point", "model_or_scenario": "delta_star_p005",
        "n": len(p2k), "n_obs_age": int(p2k["obs_age"].sum()),
        "obs_rate_pct": obs_2126_pct,
        "slope_yrs_per_dec": round(tip_delta, 2) if math.isfinite(tip_delta) else math.nan,
        "se": math.nan, "p_value": 0.05,
        "detail": f"Managers 2021-2026 non observés devraient être {abs(tip_delta):.2f} ans plus jeunes pour p>=0,05" if math.isfinite(tip_delta) else "Non atteint dans [-15, 0] ans",
    })
    df_ipw = pd.DataFrame(ipw_rows)
    df_ipw.to_csv(TABLES_DIR / "m6_ipw_aging_robustness.csv", index=False, encoding="utf-8")

    # =========================================================================
    # 2. m6_independent_groups.csv — Intra-Group Dependence (1/k & root only)
    # =========================================================================
    cur = df[(df["role_type"] == "CEO") & (df["is_current_b"])].copy()
    grp_sizes = cur.groupby("cluster_id")["company_id"].transform("count")
    cur["w_inv_k"] = 1.0 / grp_sizes
    cur["rev_sort"] = cur["revenue_num"].fillna(-1.0)
    root_df = (
        cur.sort_values(["is_consolidated_top_level_b", "is_holding_head_b", "rev_sort"], ascending=[False, False, False])
        .groupby("cluster_id", as_index=False)
        .first()
    )

    ig_rows: list[dict] = []
    feats = [
        ("fr_ge", lambda d: (d["is_fr_ge"].astype(float), d["school_known"])),
        ("ma_ge", lambda d: (d["is_ma_ge"].astype(float), d["school_known"])),
        ("female", lambda d: (d["is_female"].astype(float), pd.Series(True, index=d.index))),
        ("cons_stint", lambda d: ((d["consulting_or_ib_stint"] == "true").astype(float), d["consulting_or_ib_stint"].isin(["true", "false"]))),
        ("public_stint", lambda d: ((d["public_sector_stint"] == "true").astype(float), d["public_sector_stint"].isin(["true", "false"]))),
        ("intl_career", lambda d: ((d["international_career"] == "true").astype(float), d["international_career"].isin(["true", "false"]))),
        ("family_or_founder", lambda d: (d["accession_mode"].isin(["founder", "family_heir"]).astype(float), d["accession_mode"] != "unknown")),
        ("state_appointment", lambda d: ((d["accession_mode"] == "state_appointment").astype(float), d["accession_mode"] != "unknown")),
    ]
    for scheme, sub, wcol in (
        ("all_active_unweighted", cur, None),
        ("independent_root_groups_only", root_df, None),
        ("inverse_group_size_1_over_k", cur, "w_inv_k"),
    ):
        for fname, fn in feats:
            vals, mask = fn(sub)
            sv = vals[mask].values
            sw = np.ones(len(sv)) if wcol is None else sub.loc[mask, wcol].values
            ig_rows.append({
                "section": "profile_shares", "scheme": scheme, "metric": fname,
                "n_entities": int(mask.sum()), "n_groups": int(sub.loc[mask, "cluster_id"].nunique()),
                "pct_or_val": round(100 * _wmean(sv, sw), 1),
                "detail": "",
            })

    for scheme, sub in (("all_active_unweighted", cur), ("independent_root_groups_only", root_df)):
        sm4 = sub[sub["ownership_regime"].isin(MAIN_REGIMES)].copy()
        sm4["state_f"] = sm4["accession_mode"] == "state_appointment"
        sm4["fam_f"] = sm4["accession_mode"].isin(["founder", "family_heir"])
        for fname, col_bin in (
            ("ma_ge_cramers_v", "is_ma_ge"),
            ("state_appt_cramers_v", "state_f"),
            ("family_founder_cramers_v", "fam_f"),
        ):
            st = sm4[sm4["school_known"]] if col_bin == "is_ma_ge" else sm4[sm4["accession_mode"] != "unknown"]
            _, v_own, p_own, _ = cramers_v(pd.crosstab(st["ownership_regime"], st[col_bin]).values)
            _, v_sec, p_sec, _ = cramers_v(pd.crosstab(st["sector"], st[col_bin]).values)
            ig_rows.append({
                "section": "own_vs_sector_cramers_v", "scheme": scheme, "metric": fname,
                "n_entities": len(st), "n_groups": int(st["cluster_id"].nunique()),
                "pct_or_val": round(v_own, 3),
                "detail": f"V_own={v_own:.3f} (p={p_own:.4f}) vs V_sec={v_sec:.3f} (p={p_sec:.4f})",
            })

    for gid, cnt in cur["cluster_id"].value_counts().head(10).items():
        if cnt < 2:
            continue
        cids = sorted(cur[cur["cluster_id"] == gid]["company_id"].tolist())
        ig_rows.append({
            "section": "top_group_footprints", "scheme": gid, "metric": "n_active_ceo_mandates",
            "n_entities": int(cnt), "n_groups": 1,
            "pct_or_val": round(100 * cnt / len(cur), 1),
            "detail": ";".join(cids),
        })
    df_ig = pd.DataFrame(ig_rows)
    df_ig.to_csv(TABLES_DIR / "m6_independent_groups.csv", index=False, encoding="utf-8")

    # =========================================================================
    # 3. m6_governance_power_heterogeneity.csv — PDG vs DG vs Directoire vs EEP
    # =========================================================================
    gov_list = ["moniste_cumule", "moniste_dissocie", "dualiste", "eep_conseil_admin"]
    gov_rows: list[dict] = []
    age_groups = []
    for g in gov_list:
        sc = cur[cur["governance_structure"] == g]
        sp = panel_ceo[panel_ceo["governance_structure"] == g].dropna(subset=["duration_years"])
        km = kaplan_meier(sp["duration_years"].values, sp["event_ended"].values) if len(sp) else {"n": 0, "median": math.nan, "s5": math.nan, "s10": math.nan}
        sk = sc[sc["school_known"]]
        ck = sc[sc["consulting_or_ib_stint"].isin(["true", "false"])]
        ak = sc[sc["accession_mode"] != "unknown"]
        ages = sc["age_at_start_imp"].dropna()
        if len(ages) >= 2:
            age_groups.append(ages.values)
        gov_rows.append({
            "governance_structure": g,
            "n_active_2026": len(sc),
            "n_panel_dated": int(km["n"]),
            "median_age_start_imp": round(float(ages.median()), 1) if len(ages) else math.nan,
            "fr_ge_pct": round(100 * float(sk["is_fr_ge"].mean()), 1) if len(sk) else math.nan,
            "ma_ge_pct": round(100 * float(sk["is_ma_ge"].mean()), 1) if len(sk) else math.nan,
            "female_pct": round(100 * float(sc["is_female"].mean()), 1) if len(sc) else math.nan,
            "family_or_founder_pct": round(100 * float(ak["accession_mode"].isin(["founder", "family_heir"]).mean()), 1) if len(ak) else math.nan,
            "cons_stint_pct": round(100 * float((ck["consulting_or_ib_stint"] == "true").mean()), 1) if len(ck) else math.nan,
            "km_median_tenure_yrs": round(float(km["median"]), 2) if math.isfinite(km["median"]) else math.nan,
            "km_s5_pct": round(100 * float(km["s5"]), 1) if math.isfinite(km["s5"]) else math.nan,
            "km_s10_pct": round(100 * float(km["s10"]), 1) if math.isfinite(km["s10"]) else math.nan,
            "test_stat": math.nan, "test_p": math.nan,
        })
    kw_age, kw_p = stats.kruskal(*age_groups) if len(age_groups) >= 2 else (math.nan, math.nan)
    sp_g = panel_ceo[panel_ceo["governance_structure"].isin(gov_list)].dropna(subset=["duration_years"])
    lr_stat, lr_p, _ = logrank_test(sp_g["duration_years"].values, sp_g["event_ended"].values, sp_g["governance_structure"].values)
    sc_g = cur[cur["governance_structure"].isin(gov_list)]
    _, v_fem, p_fem, _ = cramers_v(pd.crosstab(sc_g["governance_structure"], sc_g["is_female"]).values)
    _, v_ma, p_ma, _ = cramers_v(pd.crosstab(sc_g[sc_g["school_known"]]["governance_structure"], sc_g[sc_g["school_known"]]["is_ma_ge"]).values)
    for tlbl, tst, tp in (
        ("TEST_KRUSKAL_age_start", kw_age, kw_p),
        ("TEST_LOGRANK_tenure", lr_stat, lr_p),
        ("TEST_CHI2_female", v_fem, p_fem),
        ("TEST_CHI2_ma_ge", v_ma, p_ma),
    ):
        gov_rows.append({
            "governance_structure": tlbl, "n_active_2026": len(sc_g), "n_panel_dated": len(sp_g),
            "median_age_start_imp": math.nan, "fr_ge_pct": math.nan, "ma_ge_pct": math.nan,
            "female_pct": math.nan, "family_or_founder_pct": math.nan, "cons_stint_pct": math.nan,
            "km_median_tenure_yrs": math.nan, "km_s5_pct": math.nan, "km_s10_pct": math.nan,
            "test_stat": round(float(tst), 3) if math.isfinite(tst) else math.nan,
            "test_p": round(float(tp), 5) if math.isfinite(tp) else math.nan,
        })
    df_gov_het = pd.DataFrame(gov_rows)
    df_gov_het.to_csv(TABLES_DIR / "m6_governance_power_heterogeneity.csv", index=False, encoding="utf-8")

    # =========================================================================
    # 4. m6_historical_regime_and_n1_sensitivity.csv
    # =========================================================================
    hs_rows: list[dict] = []
    n_diff_all = int((df["regime_at_mandate_start"] != df["ownership_regime"]).sum())
    n_diff_panel = int((panel_ceo["regime_at_mandate_start"] != panel_ceo["ownership_regime"]).sum())
    hs_rows.append({
        "part": "regime_diff_summary", "spec": "all_mandates_vs_panel",
        "metric": "n_regime_changed", "n": len(df), "val_primary": float(n_diff_all),
        "val_secondary": float(n_diff_panel), "p_value": math.nan, "converged": True,
        "detail": f"all_mandates={n_diff_all}/{len(df)} | panel_ceo={n_diff_panel}/{len(panel_ceo)}",
    })

    for reg_col, rlbl in (("ownership_regime", "static_2026"), ("regime_at_mandate_start", "dynamic_start")):
        for reg in ("listed_private", "eep_public", "foreign_subsidiary"):
            sr = panel_ceo[(panel_ceo[reg_col] == reg) & (panel_ceo["school_known"])]
            succ, tot = [], []
            for ch in COHORT_ORDER:
                sc = sr[sr["cohort"] == ch]
                succ.append(int(sc["is_ma_ge"].sum()))
                tot.append(len(sc))
            z_ca, p_ca = cochran_armitage_trend(succ, tot)
            p_0007 = (succ[1] / tot[1] * 100) if tot[1] else math.nan
            p_2126 = (succ[4] / tot[4] * 100) if tot[4] else math.nan
            hs_rows.append({
                "part": "A_ma_ge_trend", "spec": f"{rlbl}:{reg}",
                "metric": "ma_ge_0007_to_2126_pct", "n": sum(tot),
                "val_primary": round(p_0007, 1) if math.isfinite(p_0007) else math.nan,
                "val_secondary": round(p_2126, 1) if math.isfinite(p_2126) else math.nan,
                "p_value": round(p_ca, 5) if math.isfinite(p_ca) else math.nan,
                "converged": True, "detail": f"CA Z={z_ca:.2f}" if math.isfinite(z_ca) else "",
            })

            skm = panel_ceo[(panel_ceo[reg_col] == reg) & (panel_ceo["duration_years"].notna())]
            km = kaplan_meier(skm["duration_years"].values, skm["event_ended"].values)
            hs_rows.append({
                "part": "A_km_survival_all", "spec": f"{rlbl}:{reg}",
                "metric": "median_tenure_yrs", "n": int(km["n"]),
                "val_primary": round(float(km["median"]), 2) if math.isfinite(km["median"]) else math.nan,
                "val_secondary": round(100 * float(km["s5"]), 1) if math.isfinite(km["s5"]) else math.nan,
                "p_value": math.nan, "converged": True,
                "detail": f"events={km['events']} | S10={100*km['s10']:.1f}%" if math.isfinite(km["s10"]) else "",
            })

        slr = panel_ceo[(panel_ceo[reg_col].isin(["listed_private", "eep_public", "foreign_subsidiary"])) & (panel_ceo["duration_years"].notna())]
        stat_all, p_all, _ = logrank_test(slr["duration_years"].values, slr["event_ended"].values, slr[reg_col].values)
        slr_2k = slr[slr["start_year"] >= 2000]
        stat_2k, p_2k, _ = logrank_test(slr_2k["duration_years"].values, slr_2k["event_ended"].values, slr_2k[reg_col].values)
        hs_rows.append({
            "part": "A_logrank_3reg", "spec": f"{rlbl}:all_dated",
            "metric": "chi2_logrank", "n": len(slr),
            "val_primary": round(stat_all, 2), "val_secondary": math.nan,
            "p_value": round(p_all, 5), "converged": True, "detail": "",
        })
        hs_rows.append({
            "part": "A_logrank_3reg", "spec": f"{rlbl}:entrants_2000_plus",
            "metric": "chi2_logrank", "n": len(slr_2k),
            "val_primary": round(stat_2k, 2), "val_secondary": math.nan,
            "p_value": round(p_2k, 5), "converged": True, "detail": "",
        })

    # Part B: CEO vs COMEX_N1 sensitivity (general_management asymmetry & unequal COMEX sizes)
    top25_cids = set(companies[companies["in_n1_control_sample_b"]]["company_id"])
    spec_a = df[df["is_current_b"] & df["company_id"].isin(top25_cids) & df["role_type"].isin(["CEO", "COMEX_N1"])].copy()
    spec_a["y_ceo"] = (spec_a["role_type"] == "CEO").astype(float)
    spec_a["is_cons"] = np.where(spec_a["consulting_or_ib_stint"].isin(["true", "false"]), (spec_a["consulting_or_ib_stint"] == "true").astype(float), np.nan)
    spec_a["is_pub"] = np.where(spec_a["public_sector_stint"].isin(["true", "false"]), (spec_a["public_sector_stint"] == "true").astype(float), np.nan)
    spec_a["is_gm"] = (spec_a["dominant_function_pre_ceo"] == "general_management").astype(float)
    spec_a["is_ma_f"] = np.where(spec_a["school_known"], spec_a["is_ma_ge"].astype(float), np.nan)
    spec_a["is_fem_f"] = spec_a["is_female"].astype(float)

    n1_sz = spec_a[spec_a["role_type"] == "COMEX_N1"].groupby("company_id")["mandate_id"].transform("count")
    spec_a["w_equal_firm"] = 1.0
    spec_a.loc[spec_a["role_type"] == "COMEX_N1", "w_equal_firm"] = 1.0 / n1_sz

    def _run_firth_spec(lbl: str, sdf: pd.DataFrame, xcols: list[str]) -> None:
        cc = sdf.dropna(subset=xcols + ["y_ceo"]).copy()
        X = np.column_stack([np.ones(len(cc))] + [cc[c].values.astype(float) for c in xcols])
        res = firth_logit(X, cc["y_ceo"].values.astype(float), ["intercept"] + xcols)
        for prm in res["params"]:
            if prm["term"] in ("is_ma_f", "is_cons", "is_fem_f", "is_gm"):
                hs_rows.append({
                    "part": "B_n1_firth_sensitivity", "spec": lbl,
                    "metric": prm["term"], "n": res["n"],
                    "val_primary": round(prm["odds_ratio"], 3),
                    "val_secondary": round(prm["coef"], 3),
                    "p_value": round(prm["p_plrt"], 5),
                    "converged": bool(res["converged"]),
                    "detail": f"events={res['events']} | CI=[{prm['or_ci_low']:.2f},{prm['or_ci_high']:.2f}]",
                })

    base_cols = ["is_ma_f", "is_cons", "is_pub", "is_fem_f"]
    _run_firth_spec("baseline_5i", spec_a, base_cols)
    _run_firth_spec("excl_general_management", spec_a[spec_a["dominant_function_pre_ceo"] != "general_management"], base_cols)
    _run_firth_spec("control_general_management", spec_a, base_cols + ["is_gm"])

    cc_w = spec_a.dropna(subset=base_cols + ["y_ceo"]).copy()
    Xw = sm.add_constant(cc_w[base_cols].astype(float))
    fw_unw = sm.OLS(cc_w["y_ceo"], Xw).fit(cov_type="cluster", cov_kwds={"groups": cc_w["company_id"]})
    fw_eq = sm.WLS(cc_w["y_ceo"], Xw, weights=cc_w["w_equal_firm"]).fit(cov_type="cluster", cov_kwds={"groups": cc_w["company_id"]})
    for lbl, fit in (("lpm_unweighted_cluster", fw_unw), ("lpm_equal_firm_weight_1_over_n", fw_eq)):
        for trm in ("is_ma_f", "is_cons", "is_fem_f"):
            hs_rows.append({
                "part": "B_n1_comex_size_weight", "spec": lbl,
                "metric": trm, "n": int(fit.nobs),
                "val_primary": round(float(fit.params[trm]), 3),
                "val_secondary": round(float(fit.bse[trm]), 3),
                "p_value": round(float(fit.pvalues[trm]), 5),
                "converged": True,
                "detail": f"R2={fit.rsquared:.3f}",
            })

    df_hs = pd.DataFrame(hs_rows)
    df_hs.to_csv(TABLES_DIR / "m6_historical_regime_and_n1_sensitivity.csv", index=False, encoding="utf-8")

    return {
        "ipw_aging": df_ipw,
        "independent_groups": df_ig,
        "governance_power": df_gov_het,
        "hist_regime_n1": df_hs,
        "n_regime_changed_all": n_diff_all,
        "n_regime_changed_panel": n_diff_panel,
        "n_root_groups": len(root_df),
    }


if __name__ == "__main__":
    res = run()
    print(f"Module 6 OK | regime_changed={res['n_regime_changed_all']} (panel={res['n_regime_changed_panel']}) | root_groups={res['n_root_groups']}")
