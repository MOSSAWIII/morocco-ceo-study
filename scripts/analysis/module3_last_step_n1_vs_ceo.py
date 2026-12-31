#!/usr/bin/env python3
"""Module 3 : Le passage de la dernière marche (COMEX_N1 contre CEO)."""
from __future__ import annotations

import math
import numpy as np
import pandas as pd
import statsmodels.api as sm

from common import (
    TABLES_DIR, build_merged, ensure_tables_dir, firth_logit,
    fisher_or_chi2, load_all,
)


def _prep(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["is_ceo"] = (d["role_type"] == "CEO").astype(int)
    d["fr_ge"] = np.where(d["school_known"], d["is_fr_ge"].astype(float), np.nan)
    d["ma_ge"] = np.where(d["school_known"], d["is_ma_ge"].astype(float), np.nan)
    d["intl_sch"] = np.where(d["school_known"], (d["school_bucket"] == "intl").astype(float), np.nan)
    d["pub_stint"] = np.where(d["public_sector_stint"].isin(["true", "false"]), (d["public_sector_stint"] == "true").astype(float), np.nan)
    d["cons_stint"] = np.where(d["consulting_or_ib_stint"].isin(["true", "false"]), (d["consulting_or_ib_stint"] == "true").astype(float), np.nan)
    d["intl_car"] = np.where(d["international_career"].isin(["true", "false"]), (d["international_career"] == "true").astype(float), np.nan)
    d["female_f"] = d["is_female"].astype(float)
    d["fn_legal_hr"] = np.where(d["dominant_function_pre_ceo"] != "unknown", (d["dominant_function_pre_ceo"] == "legal_hr").astype(float), np.nan)
    d["fn_finance"] = np.where(d["dominant_function_pre_ceo"] != "unknown", (d["dominant_function_pre_ceo"] == "finance_audit").astype(float), np.nan)
    d["fn_ops"] = np.where(d["dominant_function_pre_ceo"] != "unknown", (d["dominant_function_pre_ceo"] == "operations_engineering").astype(float), np.nan)
    d["fn_gm"] = np.where(d["dominant_function_pre_ceo"] != "unknown", (d["dominant_function_pre_ceo"] == "general_management").astype(float), np.nan)
    d["fn_comm"] = np.where(d["dominant_function_pre_ceo"] != "unknown", (d["dominant_function_pre_ceo"] == "commercial_marketing").astype(float), np.nan)
    return d


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, _ = load_all()
    df = _prep(build_merged(companies, individuals, mandates))

    n1 = df[(df["role_type"] == "COMEX_N1") & (df["is_current_b"])].copy()
    ceo_top25 = df[(df["role_type"] == "CEO") & (df["is_current_b"]) & (df["in_n1_control_sample_b"])].copy()
    ceo_masi = df[(df["role_type"] == "CEO") & (df["is_current_b"]) & (df["is_masi_2026_b"])].copy()

    specs = {
        "specA_top25_matched": pd.concat([ceo_top25, n1], ignore_index=True),
        "specB_all_masi": pd.concat([ceo_masi, n1], ignore_index=True),
        "specC_excl_sonasid_cosumar": pd.concat([
            ceo_top25[~ceo_top25["company_id"].isin(["sonasid", "cosumar"])],
            n1[~n1["company_id"].isin(["sonasid", "cosumar"])],
        ], ignore_index=True),
    }

    # --- 3A. Bivariate Fisher exact tests across all 3 specs ---
    features = [
        ("fr_ge", "Grande École française"),
        ("ma_ge", "Grande École marocaine"),
        ("intl_sch", "Diplôme international"),
        ("female_f", "Femme (genre F)"),
        ("cons_stint", "Passage conseil / IB"),
        ("pub_stint", "Passage secteur public / EEP"),
        ("intl_car", "Carrière internationale"),
        ("fn_legal_hr", "Fonction legal_hr"),
        ("fn_finance", "Fonction finance_audit"),
        ("fn_ops", "Fonction operations_engineering"),
        ("fn_comm", "Fonction commercial_marketing"),
        ("fn_gm", "Fonction general_management"),
    ]
    biv_rows = []
    for sname, sdf in specs.items():
        for col, lbl in features:
            c_sub = sdf[(sdf["is_ceo"] == 1) & sdf[col].notna()]
            n_sub = sdf[(sdf["is_ceo"] == 0) & sdf[col].notna()]
            a, b = int(c_sub[col].sum()), int(len(c_sub) - c_sub[col].sum())
            c, d = int(n_sub[col].sum()), int(len(n_sub) - n_sub[col].sum())
            od, p_val, _ = fisher_or_chi2(a, b, c, d)
            biv_rows.append({
                "spec": sname, "feature": col, "label": lbl,
                "ceo_k": a, "ceo_n": a + b, "ceo_pct": round(100 * a / (a + b), 1) if (a + b) else math.nan,
                "n1_k": c, "n1_n": c + d, "n1_pct": round(100 * c / (c + d), 1) if (c + d) else math.nan,
                "diff_pp": round(100 * (a / (a + b) - c / (c + d)), 1) if (a + b and c + d) else math.nan,
                "odds_ratio": round(od, 2) if math.isfinite(od) else math.nan,
                "fisher_p": round(p_val, 5) if math.isfinite(p_val) else math.nan,
            })
    df_biv = pd.DataFrame(biv_rows)
    df_biv.to_csv(TABLES_DIR / "m3_n1_vs_ceo_bivariate.csv", index=False, encoding="utf-8")

    # --- 3B. Firth penalized logit & LPM with firm fixed effects ---
    model_rows = []
    cov_cols = ["female_f", "fr_ge", "ma_ge", "cons_stint", "pub_stint", "fn_legal_hr"]
    cov_labels = ["intercept"] + cov_cols

    for sname, sdf in specs.items():
        # Complete-case for school + career flags (and also an all-cases model without missing school/stints)
        cc = sdf.dropna(subset=["fr_ge", "ma_ge", "cons_stint", "pub_stint", "fn_legal_hr"]).copy()
        X_f = np.column_stack([np.ones(len(cc))] + [cc[c].astype(float).values for c in cov_cols])
        y_f = cc["is_ceo"].astype(float).values
        res_f = firth_logit(X_f, y_f, cov_labels)
        for p in res_f["params"]:
            model_rows.append({
                "spec": sname, "model": "firth_logit_cc", "n": res_f["n"], "events": res_f["events"],
                "converged": res_f["converged"], "term": p["term"],
                "coef": round(p["coef"], 3), "se": round(p["se"], 3),
                "odds_ratio": round(p["odds_ratio"], 2),
                "ci_low": round(p["or_ci_low"], 2), "ci_high": round(p["or_ci_high"], 2),
                "p_value": round(p["p_plrt"], 5) if math.isfinite(p["p_plrt"]) else math.nan,
                "p_type": "PLRT",
            })

        # Full-sample Firth logit (only always-observed variables: female_f + fn_legal_hr + fr_ge_indicator_vs_rest)
        ff = sdf.copy()
        ff["fr_ge_obs"] = ff["is_fr_ge"].astype(float)
        ff["legal_hr_obs"] = (ff["dominant_function_pre_ceo"] == "legal_hr").astype(float)
        cols_min = ["female_f", "fr_ge_obs", "legal_hr_obs"]
        X_m = np.column_stack([np.ones(len(ff))] + [ff[c].values for c in cols_min])
        y_m = ff["is_ceo"].astype(float).values
        res_m = firth_logit(X_m, y_m, ["intercept"] + cols_min)
        for p in res_m["params"]:
            model_rows.append({
                "spec": sname, "model": "firth_logit_full", "n": res_m["n"], "events": res_m["events"],
                "converged": res_m["converged"], "term": p["term"],
                "coef": round(p["coef"], 3), "se": round(p["se"], 3),
                "odds_ratio": round(p["odds_ratio"], 2),
                "ci_low": round(p["or_ci_low"], 2), "ci_high": round(p["or_ci_high"], 2),
                "p_value": round(p["p_plrt"], 5) if math.isfinite(p["p_plrt"]) else math.nan,
                "p_type": "PLRT",
            })

        # LPM with firm fixed effects (Spec A & C have exact matched companies; Spec B clusters by parent_group_id)
        if sname in ("specA_top25_matched", "specC_excl_sonasid_cosumar"):
            fe = pd.get_dummies(cc["company_id"], drop_first=True, prefix="fe", dtype=float)
            Xl = pd.concat([pd.Series(1.0, index=cc.index, name="intercept"), cc[cov_cols].astype(float), fe], axis=1)
            clust_col = "company_id"
        else:
            Xl = sm.add_constant(cc[cov_cols].astype(float))
            clust_col = "cluster_id"
        try:
            lpm = sm.OLS(cc["is_ceo"].astype(float), Xl).fit(cov_type="cluster", cov_kwds={"groups": cc[clust_col]})
            for term in ["intercept"] + cov_cols:
                t_key = term if term in lpm.params.index else "const"
                if t_key not in lpm.params.index:
                    continue
                b = float(lpm.params[t_key])
                se = float(lpm.bse[t_key])
                model_rows.append({
                    "spec": sname, "model": "lpm_firm_fe" if sname != "specB_all_masi" else "lpm_cluster_group",
                    "n": len(cc), "events": int(cc["is_ceo"].sum()), "converged": True,
                    "term": term, "coef": round(b, 3), "se": round(se, 3),
                    "odds_ratio": math.nan, "ci_low": round(b - 1.96 * se, 3), "ci_high": round(b + 1.96 * se, 3),
                    "p_value": round(float(lpm.pvalues[t_key]), 5), "p_type": "OLS_cluster",
                })
        except Exception:
            pass

    df_models = pd.DataFrame(model_rows)
    df_models.to_csv(TABLES_DIR / "m3_firth_and_lpm_models.csv", index=False, encoding="utf-8")

    # --- 3B-bis. Generational control (constant subsample before/after cohort_grad_proxy) ---
    gen_model_rows = []
    for sname in ("specA_top25_matched", "specB_all_masi"):
        sdf = specs[sname].copy()
        sdf["cohort_grad_dec"] = (sdf["cohort_grad_proxy"] - 1995.0) / 10.0
        cc_gen = sdf.dropna(subset=["cohort_grad_proxy", "fr_ge", "ma_ge", "cons_stint", "pub_stint", "fn_legal_hr"]).copy()
        ff_gen = sdf.dropna(subset=["cohort_grad_proxy"]).copy()
        ff_gen["fr_ge_obs"] = ff_gen["is_fr_ge"].astype(float)
        ff_gen["ma_ge_obs"] = ff_gen["is_ma_ge"].astype(float)
        ff_gen["legal_hr_obs"] = (ff_gen["dominant_function_pre_ceo"] == "legal_hr").astype(float)

        # 1) Constant complete-case generational subsample: NO age vs WITH age
        for mname, mcols in [
            ("firth_gen_sub_no_age", cov_cols),
            ("firth_gen_sub_with_age", cov_cols + ["cohort_grad_dec"]),
        ]:
            Xg = np.column_stack([np.ones(len(cc_gen))] + [cc_gen[c].astype(float).values for c in mcols])
            yg = cc_gen["is_ceo"].astype(float).values
            res_g = firth_logit(Xg, yg, ["intercept"] + mcols)
            for p in res_g["params"]:
                gen_model_rows.append({
                    "spec": sname, "model": mname, "n": res_g["n"], "events": res_g["events"],
                    "converged": res_g["converged"], "term": p["term"],
                    "coef": round(p["coef"], 3), "se": round(p["se"], 3),
                    "odds_ratio": round(p["odds_ratio"], 2),
                    "ci_low": round(p["or_ci_low"], 2), "ci_high": round(p["or_ci_high"], 2),
                    "p_value": round(p["p_plrt"], 5) if math.isfinite(p["p_plrt"]) else math.nan,
                    "p_type": "PLRT",
                })

        # 2) LPM on the exact same cc_gen subsample (firm FE for Spec A, cluster_id for Spec B)
        for mname, mcols in [
            ("lpm_gen_sub_no_age", cov_cols),
            ("lpm_gen_sub_with_age", cov_cols + ["cohort_grad_dec"]),
        ]:
            if sname == "specA_top25_matched":
                fe = pd.get_dummies(cc_gen["company_id"], drop_first=True, prefix="fe", dtype=float)
                Xl = pd.concat([pd.Series(1.0, index=cc_gen.index, name="intercept"), cc_gen[mcols].astype(float), fe], axis=1)
                clust_col = "company_id"
            else:
                Xl = sm.add_constant(cc_gen[mcols].astype(float))
                clust_col = "cluster_id"
            try:
                lpm = sm.OLS(cc_gen["is_ceo"].astype(float), Xl).fit(cov_type="cluster", cov_kwds={"groups": cc_gen[clust_col]})
                for term in ["intercept"] + mcols:
                    t_key = term if term in lpm.params.index else "const"
                    if t_key not in lpm.params.index:
                        continue
                    b = float(lpm.params[t_key])
                    se = float(lpm.bse[t_key])
                    gen_model_rows.append({
                        "spec": sname, "model": mname, "n": len(cc_gen), "events": int(cc_gen["is_ceo"].sum()),
                        "converged": True, "term": term, "coef": round(b, 3), "se": round(se, 3),
                        "odds_ratio": math.nan, "ci_low": round(b - 1.96 * se, 3), "ci_high": round(b + 1.96 * se, 3),
                        "p_value": round(float(lpm.pvalues[t_key]), 5), "p_type": "OLS_cluster",
                    })
            except Exception:
                pass

        # 3) Broad generational power sensitivity (all records with cohort_grad_proxy known)
        broad_cols = ["female_f", "fr_ge_obs", "ma_ge_obs", "legal_hr_obs"]
        for mname, mcols in [
            ("firth_gen_broad_no_age", broad_cols),
            ("firth_gen_broad_with_age", broad_cols + ["cohort_grad_dec"]),
        ]:
            Xb = np.column_stack([np.ones(len(ff_gen))] + [ff_gen[c].astype(float).values for c in mcols])
            yb = ff_gen["is_ceo"].astype(float).values
            res_b = firth_logit(Xb, yb, ["intercept"] + mcols)
            for p in res_b["params"]:
                gen_model_rows.append({
                    "spec": sname, "model": mname, "n": res_b["n"], "events": res_b["events"],
                    "converged": res_b["converged"], "term": p["term"],
                    "coef": round(p["coef"], 3), "se": round(p["se"], 3),
                    "odds_ratio": round(p["odds_ratio"], 2),
                    "ci_low": round(p["or_ci_low"], 2), "ci_high": round(p["or_ci_high"], 2),
                    "p_value": round(p["p_plrt"], 5) if math.isfinite(p["p_plrt"]) else math.nan,
                    "p_type": "PLRT",
                })

    df_gen_models = pd.DataFrame(gen_model_rows)
    df_gen_models.to_csv(TABLES_DIR / "m3_generational_firth.csv", index=False, encoding="utf-8")

    # --- 3C. Mechanism (a): Gender functional glass ceiling + Kitagawa decomposition ---
    masi_hist_ceo = df[(df["role_type"] == "CEO") & (df["in_longitudinal_panel_2000_2026_b"]) & (df["is_masi_2026_b"])].copy()
    fn_list = ["legal_hr", "strategy_consulting", "commercial_marketing", "operations_engineering", "finance_audit", "general_management"]
    g_rows = []
    # For each function: female share in N-1, share of N-1 women, share of MASI 2026 CEOs, share of MASI 2000-2026 CEOs
    n1_tot_f = int(n1["is_female"].sum())
    for fn in fn_list:
        s_n1 = n1[n1["dominant_function_pre_ceo"] == fn]
        s_c26 = ceo_masi[ceo_masi["dominant_function_pre_ceo"] == fn]
        s_ch = masi_hist_ceo[masi_hist_ceo["dominant_function_pre_ceo"] == fn]
        n1_f = int(s_n1["is_female"].sum())
        # Implied female-to-CEO representation ratio: P(CEO_fn | N-1) * P(F | N-1, fn)
        ceo_share_hist = len(s_ch) / len(masi_hist_ceo) if len(masi_hist_ceo) else 0.0
        g_rows.append({
            "function": fn,
            "n1_total": len(s_n1),
            "n1_female": n1_f,
            "n1_female_pct": round(100 * n1_f / len(s_n1), 1) if len(s_n1) else 0.0,
            "share_of_n1_women_pct": round(100 * n1_f / n1_tot_f, 1) if n1_tot_f else 0.0,
            "ceo_masi_2026_n": len(s_c26),
            "ceo_masi_2026_share_pct": round(100 * len(s_c26) / len(ceo_masi), 1) if len(ceo_masi) else 0.0,
            "ceo_masi_hist_n": len(s_ch),
            "ceo_masi_hist_share_pct": round(100 * ceo_share_hist, 1),
            "ceo_masi_hist_female_n": int(s_ch["is_female"].sum()),
        })
    # Counterfactual: if women N-1 had the exact same functional distribution as men N-1, or vice versa,
    # compute expected female share among MASI CEOs purely from functional pipeline weights: sum_fn P(F|N1,fn) * P(fn|CEO_MASI_hist)
    n1_fn_f_rate = {r["function"]: r["n1_female_pct"] / 100.0 for r in g_rows}
    expected_f_from_fn = sum(n1_fn_f_rate[r["function"]] * (r["ceo_masi_hist_share_pct"] / 100.0) for r in g_rows)
    # Normalize over the 6 functions (excluding founder/public_admin)
    fn_weight_sum = sum(r["ceo_masi_hist_share_pct"] / 100.0 for r in g_rows)
    expected_f_norm = expected_f_from_fn / fn_weight_sum if fn_weight_sum > 0 else math.nan
    actual_n1_f = n1["is_female"].mean()
    actual_masi_ceo_f = ceo_masi["is_female"].mean()
    g_rows.append({
        "function": "PIPELINE_COUNTERFACTUAL",
        "n1_total": len(n1), "n1_female": n1_tot_f,
        "n1_female_pct": round(100 * actual_n1_f, 1),
        "share_of_n1_women_pct": round(100 * expected_f_norm, 1) if math.isfinite(expected_f_norm) else math.nan,
        "ceo_masi_2026_n": len(ceo_masi),
        "ceo_masi_2026_share_pct": round(100 * actual_masi_ceo_f, 1),
        "ceo_masi_hist_n": len(masi_hist_ceo),
        "ceo_masi_hist_share_pct": round(100 * fn_weight_sum, 1),
        "ceo_masi_hist_female_n": int(masi_hist_ceo["is_female"].sum()),
    })
    df_gender = pd.DataFrame(g_rows)
    df_gender.to_csv(TABLES_DIR / "m3_gender_functional_ceiling.csv", index=False, encoding="utf-8")

    # --- 3D. Mechanism (b): Consulting / IB paradox (function vs generation) ---
    cp_rows = []
    for fn in fn_list:
        sn = n1[(n1["dominant_function_pre_ceo"] == fn) & n1["cons_stint"].notna()]
        sc = ceo_masi[(ceo_masi["dominant_function_pre_ceo"] == fn) & ceo_masi["cons_stint"].notna()]
        cp_rows.append({
            "dimension": "by_function", "stratum": fn,
            "n1_k": int(sn["cons_stint"].sum()), "n1_n": len(sn),
            "n1_pct": round(100 * sn["cons_stint"].mean(), 1) if len(sn) else math.nan,
            "ceo_k": int(sc["cons_stint"].sum()), "ceo_n": len(sc),
            "ceo_pct": round(100 * sc["cons_stint"].mean(), 1) if len(sc) else math.nan,
        })
    # By nomination cohort (generation proxy!) for N-1 and MASI CEOs (all 2000-2026 panel)
    def gen_bin(y):
        if pd.isna(y): return "date_inconnue"
        if y < 2015: return "<2015"
        if y <= 2020: return "2015-2020"
        return "2021-2026"
    n1["gen_bin"] = n1["start_year"].map(gen_bin)
    masi_hist_ceo["gen_bin"] = masi_hist_ceo["start_year"].map(gen_bin)
    for gb in ["<2015", "2015-2020", "2021-2026", "date_inconnue"]:
        sn = n1[(n1["gen_bin"] == gb) & n1["cons_stint"].notna()]
        sc = masi_hist_ceo[(masi_hist_ceo["gen_bin"] == gb) & masi_hist_ceo["cons_stint"].notna()]
        cp_rows.append({
            "dimension": "by_start_cohort", "stratum": gb,
            "n1_k": int(sn["cons_stint"].sum()), "n1_n": len(sn),
            "n1_pct": round(100 * sn["cons_stint"].mean(), 1) if len(sn) else math.nan,
            "ceo_k": int(sc["cons_stint"].sum()), "ceo_n": len(sc),
            "ceo_pct": round(100 * sc["cons_stint"].mean(), 1) if len(sc) else math.nan,
        })
    # Age proxy (where birth_year known)
    for grp_lbl, gdf in [("COMEX_N1", n1), ("CEO_Top25", ceo_top25), ("CEO_MASI", ceo_masi)]:
        by = gdf.dropna(subset=["birth_year_num"])
        by_cons = by[by["cons_stint"] == 1]
        by_nocons = by[by["cons_stint"] == 0]
        cp_rows.append({
            "dimension": "birth_year_summary", "stratum": grp_lbl,
            "n1_k": int(len(by_cons)), "n1_n": int(len(by)),
            "n1_pct": round(float(by["birth_year_num"].mean()), 1) if len(by) else math.nan,
            "ceo_k": int(len(by_nocons)), "ceo_n": int(len(gdf)),
            "ceo_pct": round(float(by_cons["birth_year_num"].mean()), 1) if len(by_cons) else math.nan,
        })
    # Combined in-memory cohort_grad_proxy summary (graduation_year else birth_year + 23)
    for grp_lbl, gdf in [("COMEX_N1", n1), ("CEO_Top25", ceo_top25), ("CEO_MASI", ceo_masi)]:
        gp = gdf.dropna(subset=["cohort_grad_proxy"])
        gp_cons = gp[gp["cons_stint"] == 1]
        gp_nocons = gp[gp["cons_stint"] == 0]
        cp_rows.append({
            "dimension": "cohort_grad_proxy_summary", "stratum": grp_lbl,
            "n1_k": int(len(gp_cons)), "n1_n": int(len(gp)),
            "n1_pct": round(float(gp["cohort_grad_proxy"].median()), 1) if len(gp) else math.nan,
            "ceo_k": int(len(gp_nocons)), "ceo_n": int(len(gdf)),
            "ceo_pct": round(float(gp_cons["cohort_grad_proxy"].median()), 1) if len(gp_cons) else math.nan,
        })
    df_cp = pd.DataFrame(cp_rows)
    df_cp.to_csv(TABLES_DIR / "m3_consulting_paradox.csv", index=False, encoding="utf-8")

    return {
        "bivariate": df_biv,
        "models": df_models,
        "generational_models": df_gen_models,
        "gender_ceiling": df_gender,
        "consulting_paradox": df_cp,
        "expected_female_from_fn_pct": round(100 * expected_f_norm, 1) if math.isfinite(expected_f_norm) else math.nan,
        "actual_n1_female_pct": round(100 * actual_n1_f, 1),
        "actual_masi_ceo_female_pct": round(100 * actual_masi_ceo_f, 1),
    }


if __name__ == "__main__":
    res = run()
    print("Module 3 OK")
    print(res["bivariate"][res["bivariate"]["spec"] == "specA_top25_matched"][["feature", "ceo_pct", "n1_pct", "fisher_p"]].to_string(index=False))
    print("\nFirth cc Spec A:")
    print(res["models"][(res["models"]["spec"] == "specA_top25_matched") & (res["models"]["model"] == "firth_logit_cc")][["term", "coef", "odds_ratio", "p_value", "converged"]].to_string(index=False))
