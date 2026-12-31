#!/usr/bin/env python3
"""Module 7 : Capital relationnel (Conseils croisés & Institutions) et anatomie des cas déviants (Task Packet 5J).

Exporte 4 tables dans reports/tables/ :
1. m7_board_interlocks.csv                 — Réseau d'interlocking sur le Top 25 MASI (tailles, %F, %indép., multi-sièges, sponsors, networkx, Fisher CEO vs N-1).
2. m7_institutional_capital.csv            — Capital institutionnel (CGEM, ministres, cabinets, CSMD/CESE, régulateurs) par rôle et régime + tests Fisher.
3. m7_deviant_cases_profiles.csv           — Anatomie cas par cas des exceptions statistiques (femmes managers, hors GE, legal_hr, strategy, ma_ge Top 25, jeunes).
4. m7_women_age_premium_decomposition.csv  — Décomposition leave-one-out du surcoût d'âge féminin (+4,6 ans dans OLS M3).
"""
from __future__ import annotations

import math
from collections import Counter, defaultdict

import networkx as nx
import numpy as np
import pandas as pd
import statsmodels.api as sm

from common import (
    DATA_DIR, TABLES_DIR, build_merged, ensure_tables_dir,
    fisher_or_chi2, load_all,
)


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, _ = load_all()
    df = build_merged(companies, individuals, mandates)
    bs = pd.read_csv(DATA_DIR / "board_seats.csv", dtype=str, keep_default_na=False)
    ir = pd.read_csv(DATA_DIR / "institutional_roles.csv", dtype=str, keep_default_na=False)

    c_by = companies.set_index("company_id").to_dict("index")
    i_by = individuals.set_index("individual_id").to_dict("index")
    top25_cids = set(companies[companies["in_n1_control_sample_b"]]["company_id"])

    # Helper maps: how many Top 25 boards each individual_id sits on, and institutional categories
    ind_board_cos: dict[str, set[str]] = defaultdict(set)
    for _, r in bs.iterrows():
        iid = r["individual_id"].strip()
        if iid:
            ind_board_cos[iid].add(r["company_id"])
    ind_inst_cats: dict[str, set[str]] = defaultdict(set)
    for _, r in ir.iterrows():
        ind_inst_cats[r["individual_id"]].add(r["institution_category"])

    # =========================================================================
    # 1. m7_board_interlocks.csv
    # =========================================================================
    bl_rows: list[dict] = []
    dir_cos: dict[str, set[str]] = defaultdict(set)
    dir_names: dict[str, str] = {}
    dir_reps: dict[str, set[str]] = defaultdict(set)
    dir_iids: dict[str, str] = {}
    for _, r in bs.iterrows():
        d = r["director_id"]
        dir_cos[d].add(r["company_id"])
        dir_names[d] = r["director_name"]
        if r["individual_id"]:
            dir_iids[d] = r["individual_id"]
        for rep in r["representing_entity"].split(";"):
            if rep.strip():
                dir_reps[d].add(rep.strip())

    multi_dirs = {d for d, cs in dir_cos.items() if len(cs) >= 2}

    # Build company-projection interlock graph (weighted by shared directors)
    G = nx.Graph()
    for cid in sorted(top25_cids):
        G.add_node(cid, regime=c_by[cid]["ownership_regime"])
    for d in multi_dirs:
        cl = sorted(dir_cos[d])
        for a in range(len(cl)):
            for b in range(a + 1, len(cl)):
                u, v = cl[a], cl[b]
                if G.has_edge(u, v):
                    G[u][v]["weight"] += 1
                else:
                    G.add_edge(u, v, weight=1)
    betw = nx.betweenness_centrality(G) if G.number_of_edges() > 0 else {n: 0.0 for n in G.nodes()}
    comps_g = sorted(nx.connected_components(G), key=len, reverse=True)
    giant_size = len(comps_g[0]) if comps_g else 0

    bl_rows.append({
        "section": "network_summary", "entity": "top25_interlock_graph",
        "count": G.number_of_nodes(), "count_secondary": G.number_of_edges(),
        "pct_a": round(100 * nx.density(G), 1), "pct_b": round(100 * giant_size / max(1, G.number_of_nodes()), 1),
        "p_value": math.nan,
        "detail": f"n_seats={len(bs)} | uniq_dirs={len(dir_cos)} | multi_dirs={len(multi_dirs)} | giant={giant_size}/{G.number_of_nodes()} | n_comp={len(comps_g)}",
    })

    # Per-company board metrics
    for cid in sorted(top25_cids):
        sub = bs[bs["company_id"] == cid]
        n = len(sub)
        fk = sub[sub["is_female"].isin(["true", "false"])]
        ik = sub[sub["is_independent"].isin(["true", "false"])]
        n_inter = sum(1 for d in sub["director_id"] if d in multi_dirs)
        bl_rows.append({
            "section": "company_board", "entity": cid,
            "count": n, "count_secondary": n_inter,
            "pct_a": round(100 * float((fk["is_female"] == "true").mean()), 1) if len(fk) else math.nan,
            "pct_b": round(100 * float((ik["is_independent"] == "true").mean()), 1) if len(ik) else math.nan,
            "p_value": math.nan,
            "detail": f"degree={G.degree(cid)} | betw={betw.get(cid,0):.3f} | type={sub['board_type'].iloc[0]}",
        })

    # Top 20 multi-board directors
    for d, cs in sorted(dir_cos.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:20]:
        if len(cs) < 2:
            break
        bl_rows.append({
            "section": "multi_board_director", "entity": dir_names[d],
            "count": len(cs), "count_secondary": 1 if dir_iids.get(d) else 0,
            "pct_a": math.nan, "pct_b": math.nan, "p_value": math.nan,
            "detail": f"id={dir_iids.get(d,'—')} | reps={';'.join(sorted(dir_reps[d]))} | boards={';'.join(sorted(cs))}",
        })

    # Top 15 institutional sponsors
    rep_cos: dict[str, set[str]] = defaultdict(set)
    rep_seats = Counter()
    for _, r in bs.iterrows():
        for e in r["representing_entity"].split(";"):
            e = e.strip()
            if e:
                rep_seats[e] += 1
                rep_cos[e].add(r["company_id"])
    for ent, cnt in rep_seats.most_common(15):
        bl_rows.append({
            "section": "institutional_sponsor", "entity": ent,
            "count": cnt, "count_secondary": len(rep_cos[ent]),
            "pct_a": round(100 * len(rep_cos[ent]) / 25, 1), "pct_b": math.nan, "p_value": math.nan,
            "detail": ";".join(sorted(rep_cos[ent])),
        })

    # Exact Fisher test: CEO Top 25 vs COMEX_N1 sitting on >=1 board / >=1 EXTERNAL board / >=2 boards
    cur_t25_ceo = df[df["is_current_b"] & (df["role_type"] == "CEO") & df["company_id"].isin(top25_cids)]
    cur_n1 = df[df["is_current_b"] & (df["role_type"] == "COMEX_N1")]
    for lbl, pred in (
        ("any_top25_board", lambda row: len(ind_board_cos.get(row["individual_id"], set())) >= 1),
        ("external_top25_board", lambda row: len(ind_board_cos.get(row["individual_id"], set()) - {row["company_id"]}) >= 1),
        ("multi_top25_boards_ge2", lambda row: len(ind_board_cos.get(row["individual_id"], set())) >= 2),
    ):
        ck = sum(1 for _, r in cur_t25_ceo.iterrows() if pred(r))
        cn = len(cur_t25_ceo)
        nk = sum(1 for _, r in cur_n1.iterrows() if pred(r))
        nn = len(cur_n1)
        od, pv, _ = fisher_or_chi2(ck, cn - ck, nk, nn - nk)
        bl_rows.append({
            "section": "ceo_vs_n1_board_test", "entity": lbl,
            "count": ck, "count_secondary": nk,
            "pct_a": round(100 * ck / cn, 1) if cn else math.nan,
            "pct_b": round(100 * nk / nn, 1) if nn else math.nan,
            "p_value": round(pv, 5) if math.isfinite(pv) else math.nan,
            "detail": f"CEO {ck}/{cn} vs N1 {nk}/{nn} | OR={od:.2f}" if math.isfinite(od) else f"CEO {ck}/{cn} vs N1 {nk}/{nn}",
        })

    df_bl = pd.DataFrame(bl_rows)
    df_bl.to_csv(TABLES_DIR / "m7_board_interlocks.csv", index=False, encoding="utf-8")

    # =========================================================================
    # 2. m7_institutional_capital.csv
    # =========================================================================
    cur_masi_ceo = df[df["is_current_b"] & (df["role_type"] == "CEO") & df["is_masi_2026_b"]]
    cur_eep_ceo = df[df["is_current_b"] & (df["role_type"] == "CEO") & (df["ownership_regime"] == "eep_public")]
    cats = ["any_inst_role", "cgem_patronat", "government_minister", "ministerial_cabinet", "royal_commission_csmd", "regulator_central_bank"]

    def _has_cat(iid: str, cat: str) -> bool:
        s = ind_inst_cats.get(iid, set())
        return bool(s) if cat == "any_inst_role" else (cat in s)

    ic_rows: list[dict] = []
    groups = [
        ("CEO_Top25", cur_t25_ceo["individual_id"].unique()),
        ("CEO_MASI", cur_masi_ceo["individual_id"].unique()),
        ("CEO_EEP", cur_eep_ceo["individual_id"].unique()),
        ("COMEX_N1", cur_n1["individual_id"].unique()),
        ("CEO_MASI_EEP_listed_private", df[df["is_current_b"] & (df["role_type"] == "CEO") & df["is_masi_2026_b"] & (df["ownership_regime"] == "listed_private")]["individual_id"].unique()),
        ("CEO_MASI_EEP_foreign_sub", df[df["is_current_b"] & (df["role_type"] == "CEO") & df["is_masi_2026_b"] & (df["ownership_regime"] == "foreign_subsidiary")]["individual_id"].unique()),
    ]
    for glbl, ids in groups:
        n = len(ids)
        for cat in cats:
            k = sum(1 for iid in ids if _has_cat(iid, cat))
            ic_rows.append({
                "section": "prevalence", "group": glbl, "category": cat,
                "k": k, "n": n, "pct": round(100 * k / n, 1) if n else math.nan,
                "odds_ratio": math.nan, "fisher_p": math.nan, "detail": "",
            })

    # Fisher exact comparisons
    t25_ids = list(cur_t25_ceo["individual_id"].unique())
    masi_ids = list(cur_masi_ceo["individual_id"].unique())
    eep_ids = list(cur_eep_ceo["individual_id"].unique())
    n1_ids = list(cur_n1["individual_id"].unique())
    lp_ids = list(df[df["is_current_b"] & (df["role_type"] == "CEO") & df["is_masi_2026_b"] & (df["ownership_regime"] == "listed_private")]["individual_id"].unique())
    for_ids = list(df[df["is_current_b"] & (df["role_type"] == "CEO") & df["is_masi_2026_b"] & (df["ownership_regime"] == "foreign_subsidiary")]["individual_id"].unique())

    for cmp_lbl, a_ids, b_ids in (
        ("CEO_Top25_vs_COMEX_N1", t25_ids, n1_ids),
        ("CEO_MASI_vs_COMEX_N1", masi_ids, n1_ids),
        ("EEP_vs_listed_private_MASI", eep_ids, lp_ids),
        ("listed_private_vs_foreign_MASI", lp_ids, for_ids),
    ):
        for cat in ("any_inst_role", "cgem_patronat", "government_minister", "regulator_central_bank"):
            ak = sum(1 for i in a_ids if _has_cat(i, cat))
            bk = sum(1 for i in b_ids if _has_cat(i, cat))
            od, pv, _ = fisher_or_chi2(ak, len(a_ids) - ak, bk, len(b_ids) - bk)
            ic_rows.append({
                "section": "fisher_test", "group": cmp_lbl, "category": cat,
                "k": ak, "n": len(a_ids), "pct": round(100 * ak / len(a_ids), 1) if a_ids else math.nan,
                "odds_ratio": round(od, 2) if math.isfinite(od) else math.nan,
                "fisher_p": round(pv, 5) if math.isfinite(pv) else math.nan,
                "detail": f"{ak}/{len(a_ids)} vs {bk}/{len(b_ids)}",
            })
    df_ic = pd.DataFrame(ic_rows)
    df_ic.to_csv(TABLES_DIR / "m7_institutional_capital.csv", index=False, encoding="utf-8")

    # =========================================================================
    # 3. m7_deviant_cases_profiles.csv
    # =========================================================================
    all_ceo = df[df["role_type"] == "CEO"].copy()
    act_ceo = all_ceo[all_ceo["is_current_b"]].copy()
    panel_ceo = all_ceo[all_ceo["in_longitudinal_panel_2000_2026_b"]].copy()

    dev_rows: list[dict] = []

    def _add_dev(cat: str, row) -> None:
        iid = row["individual_id"]
        dev_rows.append({
            "deviant_type": cat,
            "company_id": row["company_id"],
            "ownership_regime": row["ownership_regime"],
            "is_masi_2026": row["is_masi_2026"],
            "is_current_2026": row["is_current_2026"],
            "individual_id": iid,
            "full_name": row["full_name"],
            "gender": row["gender"],
            "accession_mode": row["accession_mode"],
            "start_date": row["start_date"],
            "age_at_start_imp": round(float(row["age_at_start_imp"]), 1) if pd.notna(row["age_at_start_imp"]) else math.nan,
            "primary_school_name": row["primary_school_name"],
            "primary_school_category": row["primary_school_category"],
            "dominant_function_pre_ceo": row["dominant_function_pre_ceo"],
            "parent_group_id": row["parent_group_id"],
            "n_top25_boards": len(ind_board_cos.get(iid, set())),
            "inst_categories": ";".join(sorted(ind_inst_cats.get(iid, set()))),
            "prior_key_employers": row["prior_key_employers"],
        })

    # 1. Women non-family CEOs (panel 2000-2026 + active 2026)
    seen_wf = set()
    for _, r in panel_ceo[(panel_ceo["is_female"]) & (~panel_ceo["accession_mode"].isin(["founder", "family_heir"]))].iterrows():
        _add_dev("woman_non_family_ceo", r); seen_wf.add(r["mandate_id"])
    for _, r in act_ceo[(act_ceo["is_female"]) & (~act_ceo["accession_mode"].isin(["founder", "family_heir"]))].iterrows():
        if r["mandate_id"] not in seen_wf:
            _add_dev("woman_non_family_ceo", r)

    # 2. Non-Grande-Ecole active MASI/EEP CEOs
    non_ge = {"ma_university", "fr_university", "other_or_self_taught"}
    for _, r in act_ceo[(act_ceo["is_masi_2026_b"] | (act_ceo["ownership_regime"] == "eep_public")) & act_ceo["primary_school_category"].isin(non_ge)].iterrows():
        _add_dev("non_ge_masi_eep_ceo", r)

    # 3. legal_hr & strategy_consulting CEOs
    for _, r in all_ceo[all_ceo["dominant_function_pre_ceo"] == "legal_hr"].iterrows():
        _add_dev("legal_hr_ceo", r)
    for _, r in act_ceo[act_ceo["dominant_function_pre_ceo"] == "strategy_consulting"].iterrows():
        _add_dev("strategy_consulting_ceo", r)

    # 4. ma_ge CEOs in Top 25 MASI
    for _, r in act_ceo[act_ceo["in_n1_control_sample_b"] & act_ceo["is_ma_ge"]].iterrows():
        _add_dev("ma_ge_top25_ceo", r)

    # 5. Young non-family CEOs (appointed < 38 yrs)
    for _, r in panel_ceo[(~panel_ceo["accession_mode"].isin(["founder", "family_heir"])) & (panel_ceo["age_at_start_imp"] < 38)].iterrows():
        _add_dev("young_non_family_ceo_lt38", r)

    df_dev = pd.DataFrame(dev_rows)
    df_dev.to_csv(TABLES_DIR / "m7_deviant_cases_profiles.csv", index=False, encoding="utf-8")

    # =========================================================================
    # 4. m7_women_age_premium_decomposition.csv (Dissect +4.61 yr female premium in M3)
    # =========================================================================
    m3_df = panel_ceo[
        (panel_ceo["start_year"] >= 2000)
        & (~panel_ceo["accession_mode"].isin(["founder", "family_heir"]))
        & (panel_ceo["ownership_regime"].isin(["listed_private", "eep_public", "foreign_subsidiary"]))
        & panel_ceo["age_at_start_imp"].notna()
    ].copy()
    m3_df["start_year_dec"] = (m3_df["start_year"] - 2000.0) / 10.0
    m3_df["is_eep"] = (m3_df["ownership_regime"] == "eep_public").astype(float)
    m3_df["is_for"] = (m3_df["ownership_regime"] == "foreign_subsidiary").astype(float)
    m3_df["is_ext"] = (m3_df["accession_mode"] == "external_private_hire").astype(float)
    m3_df["is_state"] = (m3_df["accession_mode"] == "state_appointment").astype(float)
    m3_df["is_fpt"] = (m3_df["accession_mode"] == "foreign_parent_transfer").astype(float)
    m3_df["is_ma_ge_f"] = m3_df["is_ma_ge"].astype(float)
    m3_df["is_fem_f"] = m3_df["is_female"].astype(float)

    # Prior CEO count for is_serial
    all_dated = panel_ceo.dropna(subset=["start_year"])
    pc_map = {
        row["mandate_id"]: int(((all_dated["individual_id"] == row["individual_id"]) & (all_dated["mandate_id"] != row["mandate_id"]) & (all_dated["start_year"] < row["start_year"])).sum())
        for _, row in m3_df.iterrows()
    }
    m3_df["is_serial"] = (m3_df["mandate_id"].map(pc_map) >= 1).astype(float)
    pre08 = set(all_dated[all_dated["start_year"] <= 2007]["company_id"])
    m3_df["is_const_pre2008"] = m3_df["company_id"].isin(pre08).astype(float)

    m3_cols = ["start_year_dec", "is_eep", "is_for", "is_ext", "is_state", "is_fpt", "is_serial", "is_ma_ge_f", "is_fem_f", "is_const_pre2008"]

    def _fit_m3(sub: pd.DataFrame) -> tuple[float, float, int]:
        fit = sm.OLS(sub["age_at_start_imp"].astype(float), sm.add_constant(sub[m3_cols].astype(float))).fit(cov_type="HC3")
        return float(fit.params["is_fem_f"]), float(fit.pvalues["is_fem_f"]), int(fit.nobs)

    wp_rows: list[dict] = []
    b_full, p_full, n_full = _fit_m3(m3_df)
    wp_rows.append({
        "section": "m3_baseline", "label": "ALL_M3_managers",
        "regime": "all", "accession_mode": "all", "n": n_full,
        "age_or_coef": round(b_full, 3), "dev_vs_male_med": math.nan, "p_value": round(p_full, 5),
        "detail": "Coefficient is_fem_f dans OLS M3 (HC3)",
    })

    # Regime male vs female medians
    male_med_by_reg = {}
    for reg in ("eep_public", "listed_private", "foreign_subsidiary"):
        sr = m3_df[m3_df["ownership_regime"] == reg]
        mm = float(sr[~sr["is_female"]]["age_at_start_imp"].median())
        male_med_by_reg[reg] = mm
        fm = float(sr[sr["is_female"]]["age_at_start_imp"].median()) if sr["is_female"].any() else math.nan
        wp_rows.append({
            "section": "regime_medians", "label": f"{reg}_F_vs_M",
            "regime": reg, "accession_mode": "all", "n": int(sr["is_female"].sum()),
            "age_or_coef": round(fm, 1) if math.isfinite(fm) else math.nan,
            "dev_vs_male_med": round(fm - mm, 1) if math.isfinite(fm) else math.nan,
            "p_value": math.nan,
            "detail": f"M_med={mm:.1f} | F_n={int(sr['is_female'].sum())} | M_n={int((~sr['is_female']).sum())}",
        })

    # Individual women in M3 + leave-one-out M3 beta
    women_m3 = m3_df[m3_df["is_female"]].sort_values("age_at_start_imp", ascending=False)
    for _, wr in women_m3.iterrows():
        sub_loo = m3_df[m3_df["mandate_id"] != wr["mandate_id"]]
        b_loo, p_loo, n_loo = _fit_m3(sub_loo)
        mm = male_med_by_reg.get(wr["ownership_regime"], math.nan)
        wp_rows.append({
            "section": "woman_case_and_loo", "label": f"{wr['full_name']} ({wr['company_id']})",
            "regime": wr["ownership_regime"], "accession_mode": wr["accession_mode"], "n": n_loo,
            "age_or_coef": round(float(wr["age_at_start_imp"]), 1),
            "dev_vs_male_med": round(float(wr["age_at_start_imp"] - mm), 1) if math.isfinite(mm) else math.nan,
            "p_value": round(p_loo, 5),
            "detail": f"LOO_coef={b_loo:+.3f} (delta={b_loo-b_full:+.3f})",
        })

    # Drop state_appointment women vs drop private women
    sub_no_state_w = m3_df[~(m3_df["is_female"] & (m3_df["accession_mode"] == "state_appointment"))]
    if sub_no_state_w["is_female"].sum() >= 2:
        b_ns, p_ns, n_ns = _fit_m3(sub_no_state_w)
        wp_rows.append({
            "section": "subgroup_sensitivity", "label": "excl_state_appointment_women",
            "regime": "private_only_F", "accession_mode": "non_state", "n": n_ns,
            "age_or_coef": round(b_ns, 3), "dev_vs_male_med": round(b_ns - b_full, 3), "p_value": round(p_ns, 5),
            "detail": f"F_remaining={int(sub_no_state_w['is_female'].sum())}",
        })
    sub_no_priv_w = m3_df[~(m3_df["is_female"] & (m3_df["accession_mode"] != "state_appointment"))]
    if sub_no_priv_w["is_female"].sum() >= 2:
        b_np, p_np, n_np = _fit_m3(sub_no_priv_w)
        wp_rows.append({
            "section": "subgroup_sensitivity", "label": "excl_private_women",
            "regime": "state_only_F", "accession_mode": "state_appointment", "n": n_np,
            "age_or_coef": round(b_np, 3), "dev_vs_male_med": round(b_np - b_full, 3), "p_value": round(p_np, 5),
            "detail": f"F_remaining={int(sub_no_priv_w['is_female'].sum())}",
        })

    df_wp = pd.DataFrame(wp_rows)
    df_wp.to_csv(TABLES_DIR / "m7_women_age_premium_decomposition.csv", index=False, encoding="utf-8")

    return {
        "board_interlocks": df_bl,
        "institutional_capital": df_ic,
        "deviant_cases": df_dev,
        "women_age_decomp": df_wp,
        "n_seats": len(bs),
        "n_multi_dirs": len(multi_dirs),
        "n_inst_roles": len(ir),
        "n_inst_unique": len({r["individual_id"] for _, r in ir.iterrows()}),
        "giant_size": giant_size,
        "n_deviants": len(df_dev),
    }


if __name__ == "__main__":
    res = run()
    print(f"Module 7 OK | seats={res['n_seats']} | multi_dirs={res['n_multi_dirs']} | inst={res['n_inst_roles']} ({res['n_inst_unique']} uniq) | deviants={res['n_deviants']}")
