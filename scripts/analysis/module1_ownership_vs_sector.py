#!/usr/bin/env python3
"""Module 1 : Actionnariat contre secteur en 2026 (n = 229 mandats CEO courants / 221 uniques)."""
from __future__ import annotations

import math
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from common import (
    MAIN_REGIMES, SMALL_REGIMES, TABLES_DIR, build_merged, cramers_v,
    ensure_tables_dir, load_all, wilson_ci,
)


def _group_sector(s: pd.Series, min_n: int = 10) -> pd.Series:
    vc = s.value_counts()
    keep = set(vc[vc >= min_n].index)
    return s.map(lambda x: x if x in keep else "Autres secteurs")


def _fit_logit_ll(X: pd.DataFrame, y: pd.Series) -> tuple[float, float, int]:
    """Return (llf, aic, df_params) using regularized fallback only if MLE fails."""
    Xc = sm.add_constant(X.astype(float), has_constant="add")
    try:
        mod = sm.Logit(y.astype(float), Xc).fit(disp=False, maxiter=200, method="bfgs")
        return float(mod.llf), float(mod.aic), int(Xc.shape[1])
    except Exception:
        try:
            mod = sm.Logit(y.astype(float), Xc).fit_regularized(disp=False, alpha=0.1, maxiter=200)
            return float(mod.llf), float(-2 * mod.llf + 2 * Xc.shape[1]), int(Xc.shape[1])
        except Exception:
            return math.nan, math.nan, int(Xc.shape[1])


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, _ = load_all()
    df = build_merged(companies, individuals, mandates)
    cur = df[(df["role_type"] == "CEO") & (df["is_current_b"])].copy()

    # Derived binary indicators
    cur["is_family_or_founder"] = cur["accession_mode"].isin(["founder", "family_heir"])
    cur["is_state_appt"] = cur["accession_mode"] == "state_appointment"
    cur["is_foreign_transfer"] = cur["accession_mode"] == "foreign_parent_transfer"
    cur["is_internal_or_ext"] = cur["accession_mode"].isin(["internal_promotion", "external_private_hire"])
    cur["is_pub_stint"] = np.where(cur["public_sector_stint"].isin(["true", "false"]), cur["public_sector_stint"] == "true", np.nan)
    cur["is_cons_stint"] = np.where(cur["consulting_or_ib_stint"].isin(["true", "false"]), cur["consulting_or_ib_stint"] == "true", np.nan)
    cur["is_intl_car"] = np.where(cur["international_career"].isin(["true", "false"]), cur["international_career"] == "true", np.nan)
    cur["is_fin_or_gm"] = cur["dominant_function_pre_ceo"].isin(["finance_audit", "general_management"])
    cur["is_ops_eng"] = cur["dominant_function_pre_ceo"] == "operations_engineering"
    cur["fr_ge_known"] = np.where(cur["school_known"], cur["is_fr_ge"].astype(float), np.nan)
    cur["ma_ge_known"] = np.where(cur["school_known"], cur["is_ma_ge"].astype(float), np.nan)
    cur["acc_known"] = cur["accession_mode"] != "unknown"
    cur["fn_known"] = cur["dominant_function_pre_ceo"] != "unknown"

    # --- 1A. Profiles by ownership_regime (mandates n=229 + unique check) ---
    prof_rows = []
    for reg in MAIN_REGIMES + SMALL_REGIMES + ["ALL"]:
        sub = cur if reg == "ALL" else cur[cur["ownership_regime"] == reg]
        n = len(sub)
        n_uniq = sub["individual_id"].nunique()
        def rate(col: str, known_mask: pd.Series | None = None):
            s = sub[col] if known_mask is None else sub.loc[known_mask, col]
            s = s.dropna()
            k = int(s.sum())
            nt = len(s)
            lo, hi = wilson_ci(k, nt)
            return k, nt, round(100 * k / nt, 1) if nt else math.nan, round(100 * lo, 1) if nt else math.nan, round(100 * hi, 1) if nt else math.nan

        fr = rate("fr_ge_known")
        ma = rate("ma_ge_known")
        ff = rate("is_family_or_founder", sub["acc_known"])
        sa = rate("is_state_appt", sub["acc_known"])
        ft = rate("is_foreign_transfer", sub["acc_known"])
        ps = rate("is_pub_stint")
        cs = rate("is_cons_stint")
        ic = rate("is_intl_car")
        fm = rate("is_female")
        oe = rate("is_ops_eng", sub["fn_known"])
        prof_rows.append({
            "ownership_regime": reg,
            "stratum_type": "all" if reg == "ALL" else ("main_test" if reg in MAIN_REGIMES else "small_descriptive"),
            "n_mandates": n,
            "n_unique_ceos": n_uniq,
            "school_cov_n": fr[1],
            "school_cov_pct": round(100 * fr[1] / n, 1) if n else 0.0,
            "fr_ge_pct": fr[2], "fr_ge_n": fr[0], "fr_ge_ci_lo": fr[3], "fr_ge_ci_hi": fr[4],
            "ma_ge_pct": ma[2], "ma_ge_n": ma[0], "ma_ge_ci_lo": ma[3], "ma_ge_ci_hi": ma[4],
            "acc_cov_n": ff[1],
            "family_or_founder_pct": ff[2],
            "state_appointment_pct": sa[2],
            "foreign_transfer_pct": ft[2],
            "ops_eng_pct": oe[2], "ops_eng_cov_n": oe[1],
            "public_stint_pct": ps[2], "public_stint_cov_n": ps[1],
            "consulting_ib_pct": cs[2], "consulting_ib_cov_n": cs[1],
            "intl_career_pct": ic[2], "intl_career_cov_n": ic[1],
            "female_pct": fm[2], "female_n": fm[0],
            "mean_score10": round(float(sub["score10"].mean()), 2),
        })
    df_prof = pd.DataFrame(prof_rows)
    df_prof.to_csv(TABLES_DIR / "m1_profiles_by_regime.csv", index=False, encoding="utf-8")

    # --- 1B. Ownership vs Sector horse race (4 main regimes only, n=222 mandates) ---
    main_df = cur[cur["ownership_regime"].isin(MAIN_REGIMES)].copy()
    main_df["sector_grp"] = _group_sector(main_df["sector"], min_n=10)
    # Deduplicate to 1 row per unique individual? Keep mandates (unit of CEO-firm match) and note unique n
    outcomes = [
        ("fr_ge_known", "Grande École française"),
        ("ma_ge_known", "Grande École marocaine"),
        ("is_family_or_founder", "Fondateur ou héritier familial"),
        ("is_state_appt", "Nomination publique"),
        ("is_pub_stint", "Passage secteur public / EEP"),
        ("is_cons_stint", "Passage conseil / IB"),
        ("is_intl_car", "Carrière internationale"),
        ("is_female", "Femme (genre F)"),
        ("is_ops_eng", "Fonction ops / ingénierie"),
    ]
    test_rows = []
    for col, label in outcomes:
        sub = main_df.copy()
        if col in ("is_family_or_founder", "is_state_appt"):
            sub = sub[sub["acc_known"]]
        elif col == "is_ops_eng":
            sub = sub[sub["fn_known"]]
        sub = sub.dropna(subset=[col]).copy()
        y = sub[col].astype(int)
        # Cramér's V on raw 4 main regimes vs all sectors (>=5) and grouped sectors
        ct_own = pd.crosstab(sub["ownership_regime"], y)
        ct_sec = pd.crosstab(sub["sector_grp"], y)
        vo_raw, vo_corr, po, dof_o = cramers_v(ct_own.values)
        vs_raw, vs_corr, ps, dof_s = cramers_v(ct_sec.values)

        # Nested logits (if enough variation)
        n_evt = int(y.sum())
        if n_evt >= 5 and (len(y) - n_evt) >= 5:
            p_bar = y.mean()
            ll0 = float(np.sum(y * math.log(p_bar) + (1 - y) * math.log(1 - p_bar)))
            Xo = pd.get_dummies(sub["ownership_regime"], drop_first=True, prefix="reg")
            Xs = pd.get_dummies(sub["sector_grp"], drop_first=True, prefix="sec")
            Xos = pd.concat([Xo, Xs], axis=1)
            llo, aico, ko = _fit_logit_ll(Xo, y)
            lls, aics, ks = _fit_logit_ll(Xs, y)
            llos, aicos, kos = _fit_logit_ll(Xos, y)
            r2_o = round(1 - llo / ll0, 3) if math.isfinite(llo) else math.nan
            r2_s = round(1 - lls / ll0, 3) if math.isfinite(lls) else math.nan
            r2_os = round(1 - llos / ll0, 3) if math.isfinite(llos) else math.nan
            # LR tests: adding ownership to sector (C vs B) and adding sector to ownership (C vs A)
            lr_o_given_s = max(0.0, 2 * (llos - lls)) if (math.isfinite(llos) and math.isfinite(lls)) else math.nan
            df_o = kos - ks
            p_o_given_s = float(1 - stats.chi2.cdf(lr_o_given_s, df_o)) if (math.isfinite(lr_o_given_s) and df_o > 0) else math.nan
            lr_s_given_o = max(0.0, 2 * (llos - llo)) if (math.isfinite(llos) and math.isfinite(llo)) else math.nan
            df_s = kos - ko
            p_s_given_o = float(1 - stats.chi2.cdf(lr_s_given_o, df_s)) if (math.isfinite(lr_s_given_o) and df_s > 0) else math.nan
            winner = "ownership" if (math.isfinite(r2_o) and math.isfinite(r2_s) and r2_o > r2_s) else "sector"
        else:
            r2_o = r2_s = r2_os = aico = aics = aicos = p_o_given_s = p_s_given_o = math.nan
            winner = "low_events"

        test_rows.append({
            "outcome": col,
            "label": label,
            "n_obs": len(sub),
            "n_events": n_evt,
            "cramer_v_own_raw": round(vo_raw, 3),
            "cramer_v_own_corr": round(vo_corr, 3),
            "p_chi2_own": round(po, 5) if math.isfinite(po) else math.nan,
            "cramer_v_sec_raw": round(vs_raw, 3),
            "cramer_v_sec_corr": round(vs_corr, 3),
            "p_chi2_sec": round(ps, 5) if math.isfinite(ps) else math.nan,
            "mcfadden_r2_own": r2_o,
            "mcfadden_r2_sec": r2_s,
            "mcfadden_r2_both": r2_os,
            "aic_own": round(aico, 1) if math.isfinite(aico) else math.nan,
            "aic_sec": round(aics, 1) if math.isfinite(aics) else math.nan,
            "aic_both": round(aicos, 1) if math.isfinite(aicos) else math.nan,
            "p_lr_own_given_sec": round(p_o_given_s, 5) if math.isfinite(p_o_given_s) else math.nan,
            "p_lr_sec_given_own": round(p_s_given_o, 5) if math.isfinite(p_s_given_o) else math.nan,
            "dominant_predictor": winner,
        })
    df_tests = pd.DataFrame(test_rows)
    df_tests.to_csv(TABLES_DIR / "m1_ownership_vs_sector_tests.csv", index=False, encoding="utf-8")

    # --- 1C. EEP internal sub-strata ---
    eep = cur[cur["ownership_regime"] == "eep_public"].copy()
    eep["eep_substratum"] = np.where(
        eep["is_masi_2026_b"], "eep_listed_masi",
        np.where(eep["is_public_agency_b"], "eep_public_agency", "eep_unlisted_commercial"),
    )
    eep_rows = []
    for st in ("eep_listed_masi", "eep_unlisted_commercial", "eep_public_agency", "ALL_EEP"):
        sub = eep if st == "ALL_EEP" else eep[eep["eep_substratum"] == st]
        sk = sub[sub["school_known"]]
        pk = sub[sub["public_sector_stint"].isin(["true", "false"])]
        ck = sub[sub["consulting_or_ib_stint"].isin(["true", "false"])]
        ik = sub[sub["international_career"].isin(["true", "false"])]
        eep_rows.append({
            "eep_substratum": st,
            "n_mandates": len(sub),
            "entities": ";".join(sorted(sub["company_id"].tolist())) if len(sub) <= 8 else f"{len(sub)} entités",
            "school_cov_n": len(sk),
            "fr_ge_pct": round(100 * sk["is_fr_ge"].mean(), 1) if len(sk) else math.nan,
            "ma_ge_pct": round(100 * sk["is_ma_ge"].mean(), 1) if len(sk) else math.nan,
            "public_stint_pct": round(100 * (pk["public_sector_stint"] == "true").mean(), 1) if len(pk) else math.nan,
            "consulting_ib_pct": round(100 * (ck["consulting_or_ib_stint"] == "true").mean(), 1) if len(ck) else math.nan,
            "intl_career_pct": round(100 * (ik["international_career"] == "true").mean(), 1) if len(ik) else math.nan,
            "female_n": int(sub["is_female"].sum()),
            "female_pct": round(100 * sub["is_female"].mean(), 1) if len(sub) else math.nan,
            "mean_score10": round(float(sub["score10"].mean()), 2) if len(sub) else math.nan,
        })
    df_eep = pd.DataFrame(eep_rows)
    df_eep.to_csv(TABLES_DIR / "m1_eep_substrata.csv", index=False, encoding="utf-8")

    # Quick headline note: active vacant agency (agence_bouregreg)
    vacant_agencies = sorted(companies[(companies["ownership_regime"] == "eep_public") & (companies["is_public_agency_b"]) & (companies["status_2026"] == "active") & (~companies["company_id"].isin(cur["company_id"]))]["company_id"].tolist())
    return {
        "n_cur_mandates": len(cur),
        "n_cur_unique": int(cur["individual_id"].nunique()),
        "n_main_regimes": len(main_df),
        "vacant_agencies": vacant_agencies,
        "profiles": df_prof,
        "tests": df_tests,
        "eep_substrata": df_eep,
    }


if __name__ == "__main__":
    res = run()
    print("Module 1 OK:", res["n_cur_mandates"], "mandates,", res["n_cur_unique"], "unique")
    print(res["tests"][["outcome", "cramer_v_own_corr", "cramer_v_sec_corr", "mcfadden_r2_own", "mcfadden_r2_sec", "p_lr_own_given_sec", "p_lr_sec_given_own"]].to_string(index=False))
