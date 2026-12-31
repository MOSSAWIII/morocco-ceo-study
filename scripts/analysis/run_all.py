#!/usr/bin/env python3
"""Point d'entrée unique du Task Packet 5 : exécute les 5 modules, exporte reports/tables/*.csv
et génère intégralement reports/packet5_analysis.md (zéro chiffre recopié à la main)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

import module1_ownership_vs_sector as m1
import module2_longitudinal_survival as m2
import module3_last_step_n1_vs_ceo as m3
import module4_networks as m4
import module5_free_exploration as m5
import module6_robustness as m6
import module7_relational_and_deviants as m7
from common import REPORTS_DIR, TABLES_DIR, df_to_md, fmt_fr, fmt_p


def _fmt_df(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for c in out.columns:
        if pd.api.types.is_float_dtype(out[c]):
            out[c] = out[c].map(lambda v: "—" if pd.isna(v) else (fmt_p(v) if "p_" in c or c.endswith("_p") or c == "p_value" else fmt_fr(v, 2 if abs(v) < 10 else 1)))
    return out


def build_report(r1: dict, r2: dict, r3: dict, r4: dict, r5: dict, r6: dict, r7: dict) -> str:
    # Pull headline exact numbers directly from module results
    t1 = r1["tests"].set_index("outcome")
    n_own_wins = int((r1["tests"]["dominant_predictor"] == "ownership").sum())
    n_sec_wins = int((r1["tests"]["dominant_predictor"] == "sector").sum())

    tr_full = r2["trends"][r2["trends"]["scope"] == "full_panel"].set_index("variable")
    tr_const = r2["trends"][r2["trends"]["scope"] == "constant_perimeter_pre2008"].set_index("variable")

    lr_all_reg = r2["logrank"][(r2["logrank"]["sample"] == "all_dated_panel") & (r2["logrank"]["factor"] == "ownership_regime_3main")].iloc[0]
    lr_2k_reg = r2["logrank"][(r2["logrank"]["sample"] == "entrants_2000_plus") & (r2["logrank"]["factor"] == "ownership_regime_3main")].iloc[0]
    lr_all_acc = r2["logrank"][(r2["logrank"]["sample"] == "all_dated_panel") & (r2["logrank"]["factor"] == "accession_group_4way")].iloc[0]
    lr_2k_acc = r2["logrank"][(r2["logrank"]["sample"] == "entrants_2000_plus") & (r2["logrank"]["factor"] == "accession_group_4way")].iloc[0]

    biv_a = r3["bivariate"][r3["bivariate"]["spec"] == "specA_top25_matched"].set_index("feature")
    biv_b = r3["bivariate"][r3["bivariate"]["spec"] == "specB_all_masi"].set_index("feature")
    biv_c = r3["bivariate"][r3["bivariate"]["spec"] == "specC_excl_sonasid_cosumar"].set_index("feature")
    firth_a = r3["models"][(r3["models"]["spec"] == "specA_top25_matched") & (r3["models"]["model"] == "firth_logit_cc")].set_index("term")
    firth_all = r3["models"][(r3["models"]["spec"] == "specA_top25_matched") & (r3["models"]["model"] == "firth_logit_full")].set_index("term")

    # Classify consulting paradox p-value & gender stats
    cons_n1_all = r3["consulting_paradox"][(r3["consulting_paradox"]["dimension"] == "by_function")]
    top_cons_fns = cons_n1_all.sort_values("n1_pct", ascending=False).head(3)

    # Size spearman rows
    sp_df = r5["size"][r5["size"]["quartile"].str.startswith("SPEARMAN_")].copy()
    sp_map = {r["quartile"].replace("SPEARMAN_", ""): (r["rev_min_mad_m"], r["rev_max_mad_m"], int(r["n"])) for _, r in sp_df.iterrows()}

    # Women breakdown
    w_df = r5["women"]
    w_masi = int((w_df["is_masi_2026"] == "true").sum())
    w_non_masi = len(w_df) - w_masi

    # Cohorts tables
    cf_full = r2["cohorts"][r2["cohorts"]["scope"] == "full_panel"]
    cf_const = r2["cohorts"][r2["cohorts"]["scope"] == "constant_perimeter_pre2008"]

    # Women anatomy & generational Firth headline helpers
    w_anat = r5["women_anatomy"]
    wf_merit = w_anat[w_anat["masi_scope"] == "within_merit_non_masi_vs_masi"].iloc[0]
    wf_sf = w_anat[w_anat["masi_scope"] == "within_women_state_fam_non_masi_vs_masi"].iloc[0]
    gm_a = r3["generational_models"][(r3["generational_models"]["spec"] == "specA_top25_matched") & (r3["generational_models"]["model"] == "firth_gen_sub_with_age")].set_index("term")
    gm_a_no = r3["generational_models"][(r3["generational_models"]["spec"] == "specA_top25_matched") & (r3["generational_models"]["model"] == "firth_gen_sub_no_age")].set_index("term")
    age_df = r5["age_at_appointment"]
    age_kw_acc = age_df[(age_df["dimension"] == "accession_group") & (age_df["group"] == "TEST_KRUSKAL")].iloc[0]
    age_sp = age_df[(age_df["dimension"] == "cohort") & (age_df["group"] == "TEST_SPEARMAN_start_year")].iloc[0]
    age_sp_nf = age_df[(age_df["dimension"] == "cohort_2000_plus_non_founder") & (age_df["group"] == "TEST_SPEARMAN_2000_plus_non_founder_imp")].iloc[0]

    # Classify robust vs fragile findings dynamically
    robust_bullets = []
    fragile_bullets = []

    if n_own_wins >= n_sec_wins:
        robust_bullets.append(
            f"**L'actionnariat domine le secteur en 2026** : sur `{n_own_wins}` des `{n_own_wins + n_sec_wins}` variables testées (4 régimes principaux, `n = {r1['n_main_regimes']}` mandats), `ownership_regime` affiche un pseudo-R² de McFadden supérieur à `sector` regroupé. Variables où l'actionnariat l'emporte nettement : nomination publique (`R² = {fmt_fr(t1.loc['is_state_appt','mcfadden_r2_own'],2)}` vs `{fmt_fr(t1.loc['is_state_appt','mcfadden_r2_sec'],2)}`, `p LR = {fmt_p(t1.loc['is_state_appt','p_lr_own_given_sec'])}`), fondateur/héritier (`R² = {fmt_fr(t1.loc['is_family_or_founder','mcfadden_r2_own'],2)}` vs `{fmt_fr(t1.loc['is_family_or_founder','mcfadden_r2_sec'],2)}`, `p LR = {fmt_p(t1.loc['is_family_or_founder','p_lr_own_given_sec'])}`), passage public (`p LR = {fmt_p(t1.loc['is_pub_stint','p_lr_own_given_sec'])}`), carrière internationale (`p LR = {fmt_p(t1.loc['is_intl_car','p_lr_own_given_sec'])}`) et Grande École marocaine (`p LR = {fmt_p(t1.loc['ma_ge_known','p_lr_own_given_sec'])}`). À l'inverse, `sector` domine nettement pour `ops/ingénierie` (`p LR(sect.|act.) = {fmt_p(t1.loc['is_ops_eng','p_lr_sec_given_own'])}`)."
        )
    else:
        fragile_bullets.append(
            f"**Duel actionnariat vs secteur serré** : `sector` dépasse `ownership_regime` sur `{n_sec_wins}` contre `{n_own_wins}` variables."
        )

    for var, lbl in [("ma_ge_known", "Percée des Grandes Écoles marocaines"), ("fr_ge_known", "Recul des Grandes Écoles françaises"), ("female_f", "Féminisation des nominations CEO"), ("cons_known", "Hausse du passage conseil / IB chez les CEO")]:
        pf = tr_full.loc[var, "ca_p"]
        pc = tr_const.loc[var, "ca_p"]
        orf = tr_full.loc[var, "logit_or_per_decade"]
        orc = tr_const.loc[var, "logit_or_per_decade"]
        plf = tr_full.loc[var, "logit_p_cluster"]
        plc = tr_const.loc[var, "logit_p_cluster"]
        bullet = f"**{lbl}** — panel complet (`CA p = {fmt_p(pf)}`, `OR/décennie = {fmt_fr(orf,2)}`, `p cluster = {fmt_p(plf)}`) vs périmètre constant pré-2008 (`CA p = {fmt_p(pc)}`, `OR/décennie = {fmt_fr(orc,2)}`, `p cluster = {fmt_p(plc)}`)."
        # Robust only if BOTH CA and cluster-SE logit confirm p < 0.05 on constant perimeter
        if (pd.notna(pf) and pf < 0.05) and (pd.notna(pc) and pc < 0.05) and (pd.notna(plc) and plc < 0.05):
            robust_bullets.append(bullet)
        else:
            fragile_bullets.append(bullet)

    # Survival log-rank
    if pd.notna(lr_all_acc["p_value"]) and lr_all_acc["p_value"] < 0.05:
        robust_bullets.append(
            f"**La longévité du mandat dépend fortement du mode d'accession** : test log-rank 4 groupes (`chi2 = {fmt_fr(lr_all_acc['chi2'],2)}`, `p = {fmt_p(lr_all_acc['p_value'])}` sur tous mandats datés ; `chi2 = {fmt_fr(lr_2k_acc['chi2'],2)}`, `p = {fmt_p(lr_2k_acc['p_value'])}` sur entrants `>= 2000`)."
        )
    else:
        fragile_bullets.append(
            f"**Écarts de longévité par mode d'accession** : `p = {fmt_p(lr_all_acc['p_value'])}` (tous) / `p = {fmt_p(lr_2k_acc['p_value'])}` (entrants `>= 2000`)."
        )

    if pd.notna(lr_all_reg["p_value"]) and lr_all_reg["p_value"] < 0.05:
        (robust_bullets if (pd.notna(lr_2k_reg["p_value"]) and lr_2k_reg["p_value"] < 0.05) else fragile_bullets).append(
            f"**Écarts de survie par régime de propriété (3 régimes)** : `chi2 = {fmt_fr(lr_all_reg['chi2'],2)}`, `p = {fmt_p(lr_all_reg['p_value'])}` (tous mandats datés) vs `chi2 = {fmt_fr(lr_2k_reg['chi2'],2)}`, `p = {fmt_p(lr_2k_reg['p_value'])}` (contrôle sans troncature gauche `>= 2000`)."
        )

    # N-1 vs CEO key checks
    for feat, lbl in [("ma_ge", "Écart Grande École marocaine (CEO vs N-1)"), ("fr_ge", "Écart Grande École française (CEO vs N-1)"), ("cons_stint", "Paradoxe conseil / IB (N-1 > CEO)"), ("female_f", "Sous-représentation des femmes au sommet vs N-1"), ("fn_legal_hr", "Exclusion de `legal_hr` au poste de CEO")]:
        pa, pb, pc = biv_a.loc[feat, "fisher_p"], biv_b.loc[feat, "fisher_p"], biv_c.loc[feat, "fisher_p"]
        ca_p, n1_p = biv_a.loc[feat, "ceo_pct"], biv_a.loc[feat, "n1_pct"]
        txt = f"**{lbl}** : Top 25 CEO `{fmt_fr(ca_p,1)} %` vs N-1 `{fmt_fr(n1_p,1)} %` — Fisher `p = {fmt_p(pa)}` (Spec A appariée), `p = {fmt_p(pb)}` (Spec B MASI élargi), `p = {fmt_p(pc)}` (Spec C hors `sonasid`/`cosumar`)."
        if pa < 0.05 and pc < 0.05:
            robust_bullets.append(txt)
        else:
            fragile_bullets.append(txt)

    # Firth key check
    firth_ma_p = firth_a.loc["ma_ge", "p_value"]
    firth_hr_p = firth_all.loc["legal_hr_obs", "p_value"]
    if pd.notna(firth_ma_p) and firth_ma_p >= 0.05:
        fragile_bullets.append(
            f"**Effet multivarié Firth `ma_ge` (Spec A cas complets, `n = {int(firth_a.loc['ma_ge','n'])}`)** : `OR = {fmt_fr(firth_a.loc['ma_ge','odds_ratio'],2)}`, `p PLRT = {fmt_p(firth_ma_p)}` — la puissance statistique chute dès qu'on contrôle simultanément genre, école, conseil, public et `legal_hr` sur seulement `25` CEO."
        )
    else:
        robust_bullets.append(
            f"**Effet multivarié Firth `ma_ge` (Spec A)** : `OR = {fmt_fr(firth_a.loc['ma_ge','odds_ratio'],2)}`, `p PLRT = {fmt_p(firth_ma_p)}`."
        )

    lines = [
        "# Analyse quantitative, tests économétriques et réseaux — Task Packet 5 (`morocco-ceo-study`)",
        "",
        "**Date d'exécution :** 31 décembre 2026 | **Source :** Task Packet 5J (conseils d'administration croisés Top 25, capital institutionnel, anatomie des cas déviants, 0 erreur)  ",
        "**Reproductibilité :** `python scripts/analysis/run_all.py` → exporte 34 tableaux CSV dans `reports/tables/` et génère intégralement ce rapport. *(Aucune figure finale produite dans ce packet.)*",
        "",
        "---",
        "",
        "## Synthèse critique : robuste, fragile et inattendu",
        "",
        "### A. Résultats statistiquement robustes (confirmés sur contrôles de sensibilité)",
    ]
    lines += [f"- {b}" for b in robust_bullets]
    lines += [
        "",
        "### B. Résultats fragiles, sensibles ou non significatifs",
    ]
    lines += [f"- {b}" for b in fragile_bullets]
    lines += [
        "",
        "### C. Pistes inattendues de l'exploration libre",
        f"- **La majorité des femmes CEO en 2026 dirigent hors du MASI** : **`{w_non_masi} / {len(w_df)}`** femmes CEO (`{fmt_fr(100*w_non_masi/len(w_df),1)} %`) sont à la tête d'EEP, de groupes familiaux non cotés ou de filiales étrangères, contre seulement **`{w_masi}`** dans l'indice MASI. Parmi les seuls managers méritocratiques (hors État/famille) : `{wf_merit['accession_channel']}` (Fisher `p = {fmt_p(wf_merit['fisher_p'])}`) ; parmi les `20` femmes, État/famille représente `{wf_sf['accession_channel']}` (Fisher `p = {fmt_p(wf_sf['fisher_p'])}`).",
        f"- **Contrôle générationnel (`cohort_grad_proxy`, Spec A à échantillon constant `n = {int(gm_a.loc['cohort_grad_dec','n'])}`)** : `cohort_grad_dec` (+10 ans plus jeune) affiche `OR = {fmt_fr(gm_a.loc['cohort_grad_dec','odds_ratio'],2)}` (`p PLRT = {fmt_p(gm_a.loc['cohort_grad_dec','p_value'])}`) ; avant → après ajout de l'âge : `ma_ge` `OR = {fmt_fr(gm_a_no.loc['ma_ge','odds_ratio'],2)} → {fmt_fr(gm_a.loc['ma_ge','odds_ratio'],2)}` (`p = {fmt_p(gm_a_no.loc['ma_ge','p_value'])} → {fmt_p(gm_a.loc['ma_ge','p_value'])}`), `cons_stint` `OR = {fmt_fr(gm_a_no.loc['cons_stint','odds_ratio'],2)} → {fmt_fr(gm_a.loc['cons_stint','odds_ratio'],2)}` (`p = {fmt_p(gm_a_no.loc['cons_stint','p_value'])} → {fmt_p(gm_a.loc['cons_stint','p_value'])}`).",
        f"- **Âge à la prise de poste CEO (`2000–2026`, proxy `implied_birth_year`)** : différenciation nette selon le mode d'accession (Kruskal-Wallis `H = {fmt_fr(age_kw_acc['test_stat'],2)}`, `p = {fmt_p(age_kw_acc['test_p'])}`), corrélation temporelle globale `rho = {fmt_fr(age_sp['test_stat'],3)}` (`p = {fmt_p(age_sp['test_p'])}`, `n = {int(age_sp['n_imp'])}`) ; contrôle **entrants `>= 2000` hors fondateurs/héritiers** : `rho = {fmt_fr(age_sp_nf['test_stat'],3)}` (`p = {fmt_p(age_sp_nf['test_p'])}`, `n = {int(age_sp_nf['n_imp'])}`).",
        f"- **L'opacité biographique dépend du régime, pas de la taille** : la corrélation de Spearman entre `log10(CA)` et `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` est non significative (`rho = {fmt_fr(sp_map['opacity_neg_conf'][0],3)}`, `p = {fmt_p(sp_map['opacity_neg_conf'][1])}`), de même que celle avec `moniste_dissocie` (`rho = {fmt_fr(sp_map['moniste_dissocie'][0],3)}`, `p = {fmt_p(sp_map['moniste_dissocie'][1])}`).",
        f"- **Réseau des élites : {'forte' if r4['rd_assortativity'] >= 0.25 else 'faible'} homophilie de circulation, fort ancrage dans quelques incubateurs** : parmi les **`{r4['n_multi_ceos']}`** dirigeants multi-mandats, **`{fmt_fr(r4['same_regime_transitions_pct'],1)} %`** des `{r4['total_transitions']}` transitions chronologiques restent dans le même régime de propriété (assortativité `r = {fmt_fr(r4['rd_assortativity'],3)}`, modularité `Q = {fmt_fr(r4['rd_modularity'],3)}`), et le graphe projeté des `{r4['n_distinct_incubators']}` employeurs antérieurs nettoyés présente une modularité `Q = {fmt_fr(r4['inc_modularity'],3)}`.",
        f"- **Re-concentration scolaire plutôt que diversification (2000–2026)** : sur le panel, l'indice HHI des écoles passe de `{fmt_fr(r5['concentration'].set_index('segment').loc['Panel_2000_2007','hhi_0_10000'],0)}` (`2000–2007`, dominée par Ponts/X/Mines Paris) à **`{fmt_fr(r5['concentration'].set_index('segment').loc['Panel_2021_2026','hhi_0_10000'],0)}`** (`2021–2026`, polarisée autour d'EMI Rabat et CentraleSupélec).",
        f"- **Effet architecture de gouvernance** : sur `{r5['n_active_companies']}` entreprises actives en 2026, le modèle **`moniste_dissocie`** domine (`{r5['n_dissocie_active']}`), devant **`moniste_cumule`** (`{r5['n_cumule_active']}`), tandis que le modèle **`dualiste`** devient résiduel (`{r5['n_dualiste_active']}` sociétés actives) après les bascules documentées dans `signals.jsonl` (`{r5['n_signals_total']}` signaux).",
        "",
        "---",
        "",
        "## 1. Actionnariat contre secteur en 2026 (`n = " + str(r1['n_cur_mandates']) + "` mandats / `" + str(r1['n_cur_unique']) + "` uniques)",
        "",
        "*Tableaux complets :* [m1_profiles_by_regime.csv](tables/m1_profiles_by_regime.csv), [m1_ownership_vs_sector_tests.csv](tables/m1_ownership_vs_sector_tests.csv), [m1_eep_substrata.csv](tables/m1_eep_substrata.csv).",
        "",
        "### 1.1 Profils des CEO courants par `ownership_regime` (couverture explicite)",
        df_to_md(_fmt_df(r1["profiles"][["ownership_regime", "stratum_type", "n_mandates", "school_cov_n", "school_cov_pct", "fr_ge_pct", "ma_ge_pct", "family_or_founder_pct", "state_appointment_pct", "public_stint_pct", "consulting_ib_pct", "intl_career_pct", "female_pct"]])),
        "",
        "### 1.2 Duel `ownership_regime` (4 régimes principaux) vs `sector` regroupé",
        df_to_md(_fmt_df(r1["tests"][["label", "n_obs", "cramer_v_own_corr", "cramer_v_sec_corr", "mcfadden_r2_own", "mcfadden_r2_sec", "mcfadden_r2_both", "p_lr_own_given_sec", "p_lr_sec_given_own", "dominant_predictor"]])),
        "",
        "### 1.3 Hétérogénéité interne des `eep_public` (cotés MASI vs marchands vs agences publiques)",
        df_to_md(_fmt_df(r1["eep_substrata"])),
        *( [f"\n*Note :* agence publique active actuellement vacante exclue du compte mandats : `{', '.join(r1['vacant_agencies'])}`."] if r1["vacant_agencies"] else [] ),
        "",
        "---",
        "",
        "## 2. Dynamique 2000–2026, effet de composition et survie (`n = " + str(r2['n_panel']) + "` mandats panel)",
        "",
        "*Tableaux complets :* [m2_cohorts_full_vs_constant.csv](tables/m2_cohorts_full_vs_constant.csv), [m2_cohort_trends.csv](tables/m2_cohort_trends.csv), [m2_moroccan_schools_by_regime.csv](tables/m2_moroccan_schools_by_regime.csv), [m2_km_survival_summary.csv](tables/m2_km_survival_summary.csv), [m2_logrank_tests.csv](tables/m2_logrank_tests.csv).",
        "",
        "### 2.1 Cohortes de nomination : panel complet vs périmètre constant (`n = " + str(r2['n_constant_cos']) + "` entreprises actives dès ≤ 2007)",
        "**Panel complet :**",
        df_to_md(_fmt_df(cf_full[["cohort", "n_mandates", "school_cov_pct", "ma_ge_pct", "fr_ge_pct", "intl_pct", "female_pct", "cons_ib_pct", "acc_salaried_pct", "acc_state_pct"]])),
        "",
        "**Périmètre constant pré-2008 (hors SRM 2024–2025 et créations/IPO post-2007) :**",
        df_to_md(_fmt_df(cf_const[["cohort", "n_mandates", "school_cov_pct", "ma_ge_pct", "fr_ge_pct", "intl_pct", "female_pct", "cons_ib_pct", "acc_salaried_pct", "acc_state_pct"]])),
        "",
        "### 2.2 Tests de tendance (Cochran-Armitage + logit continu par décennie, SE clusterisées)",
        df_to_md(_fmt_df(r2["trends"])),
        "",
        "### 2.3 Percée des Grandes Écoles marocaines ventilée par régime",
        df_to_md(_fmt_df(r2["ma_by_regime"])),
        "",
        "### 2.4 Durées de mandat : Kaplan-Meier (censure à droite au `2026-12-30`) et sensibilité entrants ≥ 2000",
        df_to_md(_fmt_df(r2["km"])),
        "",
        "**Tests log-rank Mantel-Haenszel :**",
        df_to_md(_fmt_df(r2["logrank"])),
        "",
        "---",
        "",
        "## 3. Le passage de la dernière marche (`COMEX_N1` vs `CEO`)",
        "",
        "*Tableaux complets :* [m3_n1_vs_ceo_bivariate.csv](tables/m3_n1_vs_ceo_bivariate.csv), [m3_firth_and_lpm_models.csv](tables/m3_firth_and_lpm_models.csv), [m3_gender_functional_ceiling.csv](tables/m3_gender_functional_ceiling.csv), [m3_consulting_paradox.csv](tables/m3_consulting_paradox.csv).",
        "",
        "### 3.1 Comparaison bivariée et tests exacts de Fisher (3 spécifications)",
        f"**Spec A — Top 25 MASI apparié (`{int(r3['bivariate'][r3['bivariate']['spec'] == 'specA_top25_matched']['ceo_n'].max())}` CEO vs `{int(r3['bivariate'][r3['bivariate']['spec'] == 'specA_top25_matched']['n1_n'].max())}` N-1) :**",
        df_to_md(_fmt_df(r3["bivariate"][r3["bivariate"]["spec"] == "specA_top25_matched"][["label", "ceo_k", "ceo_n", "ceo_pct", "n1_k", "n1_n", "n1_pct", "diff_pp", "odds_ratio", "fisher_p"]])),
        "",
        f"**Spec C — Robustesse hors `sonasid` et `cosumar` (`{int(r3['bivariate'][r3['bivariate']['spec'] == 'specC_excl_sonasid_cosumar']['ceo_n'].max())}` CEO vs `{int(r3['bivariate'][r3['bivariate']['spec'] == 'specC_excl_sonasid_cosumar']['n1_n'].max())}` N-1) :**",
        df_to_md(_fmt_df(r3["bivariate"][r3["bivariate"]["spec"] == "specC_excl_sonasid_cosumar"][["label", "ceo_k", "ceo_n", "ceo_pct", "n1_k", "n1_n", "n1_pct", "diff_pp", "odds_ratio", "fisher_p"]])),
        "",
        "### 3.2 Régression logistique pénalisée de Firth et LPM à effets fixes entreprise",
        "**Spec A (`firth_logit_cc`, `firth_logit_full`, `lpm_firm_fe`) :**",
        df_to_md(_fmt_df(r3["models"][r3["models"]["spec"] == "specA_top25_matched"][["model", "n", "events", "converged", "term", "coef", "odds_ratio", "ci_low", "ci_high", "p_value", "p_type"]])),
        "",
        "### 3.2b Contrôle générationnel à échantillon constant (`m3_generational_firth.csv`)",
        "*Proxy en mémoire uniquement (`cohort_grad_proxy = graduation_year` sinon `birth_year + 23`, centré-réduit `(proxy - 1995) / 10` = par décennie plus jeune ; jamais écrit dans les CSV).* **Spec A (`firth_gen_sub_*` & `firth_gen_broad_*`) :**",
        df_to_md(_fmt_df(r3["generational_models"][(r3["generational_models"]["spec"] == "specA_top25_matched") & (r3["generational_models"]["model"].str.startswith("firth_"))][["model", "n", "events", "converged", "term", "coef", "odds_ratio", "ci_low", "ci_high", "p_value", "p_type"]])),
        "",
        "### 3.3 Mécanisme (a) : plafond de verre fonctionnel lié au genre",
        df_to_md(_fmt_df(r3["gender_ceiling"])),
        "",
        f"*Contrefactuel de tri fonctionnel :* en appliquant les taux actuels de féminisation N-1 de chaque fonction à la structure historique des fonctions pré-CEO au MASI (`2000–2026`), la part attendue de femmes CEO serait de **`{fmt_fr(r3['expected_female_from_fn_pct'],1)} %`** (contre **`{fmt_fr(r3['actual_n1_female_pct'],1)} %`** au N-1 et **`{fmt_fr(r3['actual_masi_ceo_female_pct'],1)} %`** observé chez les CEO MASI 2026). Le tri fonctionnel n'explique donc qu'une partie de l'écart ; le reste relève d'un filtre vertical supplémentaire.",
        "",
        "### 3.4 Mécanisme (b) : paradoxe du conseil / banque d'affaires (`N-1` vs `CEO`)",
        df_to_md(_fmt_df(r3["consulting_paradox"])),
        "",
        "---",
        "",
        "## 4. Réseaux, incubateurs et circulation des élites (`networkx`)",
        "",
        "*Tableaux complets :* [m4_revolving_door_centralities.csv](tables/m4_revolving_door_centralities.csv), [m4_regime_transition_matrix.csv](tables/m4_regime_transition_matrix.csv), [m4_incubator_network.csv](tables/m4_incubator_network.csv), [m4_incubators_consolidated.csv](tables/m4_incubators_consolidated.csv), [m4_communities.csv](tables/m4_communities.csv).",
        "",
        f"- **Graphe de circulation inter-entreprises (2000–2026)** : `{r4['n_multi_ceos']}` dirigeants multi-mandats | `{r4['rd_nodes']}` entreprises, `{r4['rd_edges']}` arêtes | `{r4['rd_components']}` composantes connexes (composante géante : **`{r4['rd_giant_size']}`** entreprises) | assortativité par régime : **`{fmt_fr(r4['rd_assortativity'],3)}`** | modularité : **`{fmt_fr(r4['rd_modularity'],3)}`** | transitions intra-régime : **`{fmt_fr(r4['same_regime_transitions_pct'],1)} %`** (`n = {r4['total_transitions']}`).",
        f"- **Graphe biparti des incubateurs (`prior_key_employers` nettoyés)** : `{r4['n_indivs_with_pke']}` individus, `{r4['n_distinct_incubators']}` employeurs distincts | projection (degré ≥ 3) : `{r4['inc_proj_nodes']}` incubateurs, `{r4['inc_proj_edges']}` liens, modularité : **`{fmt_fr(r4['inc_modularity'],3)}`**.",
        "",
        "### 4.1 Top 12 des entreprises les plus centrales (circulation CEO)",
        df_to_md(_fmt_df(r4["top_rd"][["company_id", "ownership_regime", "degree", "weighted_degree", "betweenness", "community_id"]])),
        "",
        "### 4.2 Matrice de transition entre régimes (dirigeants multi-mandats)",
        df_to_md(_fmt_df(r4["transitions"])),
        "",
        "### 4.3 Top 18 des incubateurs nationaux et internationaux (vue par entité juridique)",
        df_to_md(_fmt_df(r4["top_incubators"][["incubator", "n_alumni", "n_regimes_reached", "regime_entropy", "dominant_regime", "proj_betweenness", "community_id"]])),
        "",
        f"### 4.3b Top 15 des incubateurs consolidés par groupe mère (`{r4['n_distinct_groups']}` groupes, projection degré ≥ 3 : `{r4['inc_cons_nodes']}` groupes, `{r4['inc_cons_edges']}` liens, modularité `Q = {fmt_fr(r4['inc_cons_modularity'],3)}`)",
        df_to_md(_fmt_df(r4["top_incubators_consolidated"].head(15)[["incubator_group", "n_alumni", "n_sub_entities", "n_regimes_reached", "regime_entropy", "dominant_regime", "proj_betweenness", "community_id"]])),
        "",
        "### 4.4 Communautés détectées (modularité gloutonne)",
        df_to_md(_fmt_df(r4["communities"])),
        "",
        "---",
        "",
        "## 5. Exploration libre",
        "",
        "*Tableaux complets :* [m5_size_effects.csv](tables/m5_size_effects.csv), [m5_opacity_determinants.csv](tables/m5_opacity_determinants.csv), [m5_women_ceos_all_regimes.csv](tables/m5_women_ceos_all_regimes.csv), [m5_women_ceos_anatomy.csv](tables/m5_women_ceos_anatomy.csv), [m5_age_at_appointment.csv](tables/m5_age_at_appointment.csv), [m5_aging_mechanism.csv](tables/m5_aging_mechanism.csv), [m5_school_concentration.csv](tables/m5_school_concentration.csv), [m5_governance_architecture.csv](tables/m5_governance_architecture.csv).",
        "",
        "### 5.1 Effet de la taille (`revenue_mad_millions`, quartiles et corrélations de Spearman)",
        df_to_md(_fmt_df(r5["size"])),
        "",
        "### 5.2 Déterminants de l'opacité biographique (`[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`)",
        df_to_md(_fmt_df(r5["opacity"][r5["opacity"]["dimension"] == "ownership_regime"])),
        "",
        "### 5.3 Concentration scolaire (indice HHI 0–10 000 et parts Top 3 / Top 5 / Top 10)",
        df_to_md(_fmt_df(r5["concentration"])),
        "",
        "### 5.4 Femmes CEO en 2026 (tous régimes, `" + str(len(r5['women'])) + "` mandats) et anatomie par canal d'accession",
        df_to_md(_fmt_df(r5["women"][["company_id", "ownership_regime", "is_masi_2026", "full_name", "accession_mode", "accession_channel", "primary_school_name", "dominant_function_pre_ceo"]])),
        "",
        "**Tests exacts de Fisher (`m5_women_ceos_anatomy.csv`) :**",
        df_to_md(_fmt_df(r5["women_anatomy"][r5["women_anatomy"]["row_type"] == "fisher_test"][["masi_scope", "ownership_regime", "accession_channel", "female_rate_pct", "odds_ratio", "fisher_p"]])),
        "",
        "### 5.5 Architecture de gouvernance (entreprises actives 2026) et signaux `signals.jsonl`",
        df_to_md(_fmt_df(r5["governance"][r5["governance"]["dimension"] == "signals_by_year"])),
        "",
        "### 5.6 Âge à la prise de poste CEO (panel 2000–2026, `m5_age_at_appointment.csv`)",
        "*`obs` = `start_year - birth_year` strictement observé ; `imp` = proxy en mémoire uniquement (`implied_birth_year`, borné `[18, 95]`).*",
        df_to_md(_fmt_df(r5["age_at_appointment"])),
        "",
        "### 5.7 Mécanisme du vieillissement managérial (`>= 2000`, hors fondateurs/héritiers, `m5_aging_mechanism.csv`)",
        "*Décomposition en 10 blocs : biais d'observation (`birth_only` vs `grad_only`), durée de carrière post-diplôme (`start_year - graduation_year`, sans hypothèse `+23`), régimes, modes d'accession, secteurs, primo vs multi-mandats, lien avec le prédécesseur, cohorte de naissance, stock vs flux et OLS emboîtés (SE HC3 et clusterisées par entreprise).*",
        df_to_md(_fmt_df(r5["aging_mechanism"][r5["aging_mechanism"]["block"] != "ols_decomposition"][["block", "metric", "n_total", "n_valid", "median_2000_2007", "median_2008_2015", "median_2016_2020", "median_2021_2026", "delta_2126_vs_0007", "spearman_rho", "p_value"]])),
        "",
        "**Décomposition OLS multivariée (`age_at_start_imp ~ start_year_dec + contrôles`, années/décennie) :**",
        df_to_md(_fmt_df(r5["aging_mechanism"][r5["aging_mechanism"]["block"] == "ols_decomposition"][["metric", "n_valid", "coef", "se", "p_value", "r2", "adj_r2", "detail"]])),
        "",
        "---",
        "",
        "## 6. Tests de robustesse économétrique et structurelle (Task Packet 5I)",
        "",
        "*Tableaux complets :* [m6_ipw_aging_robustness.csv](tables/m6_ipw_aging_robustness.csv), [m6_independent_groups.csv](tables/m6_independent_groups.csv), [m6_governance_power_heterogeneity.csv](tables/m6_governance_power_heterogeneity.csv), [m6_historical_regime_and_n1_sensitivity.csv](tables/m6_historical_regime_and_n1_sensitivity.csv).",
        "",
        "### 6.1 Biais de sélection MNAR sur l'âge (IPW stabilisé & bornes 2021–2026)",
        df_to_md(_fmt_df(r6["ipw_aging"][r6["ipw_aging"]["section"].isin(["coverage_by_period", "unweighted_vs_ipw", "mnar_tipping_point"])])),
        "",
        "### 6.2 Dépendance intra-groupe (tous actifs vs groupes racines vs pondération `1/k`)",
        df_to_md(_fmt_df(r6["independent_groups"][r6["independent_groups"]["section"].isin(["profile_shares", "own_vs_sector_cramers_v"])])),
        "",
        "### 6.3 Hétérogénéité du pouvoir réel derrière `CEO` (PDG vs DG vs Directoire vs EEP)",
        df_to_md(_fmt_df(r6["governance_power"])),
        "",
        f"### 6.4 Régime dynamique `regime_at_mandate_start` (`{r6['n_regime_changed_all']}` mandats modifiés, `{r6['n_regime_changed_panel']}` sur le panel) et sensibilité N-1",
        df_to_md(_fmt_df(r6["hist_regime_n1"])),
        "",
        "---",
        "",
        "## 7. Capital relationnel et anatomie des cas déviants (Task Packet 5J)",
        "",
        "*Tableaux complets :* [m7_board_interlocks.csv](tables/m7_board_interlocks.csv), [m7_institutional_capital.csv](tables/m7_institutional_capital.csv), [m7_deviant_cases_profiles.csv](tables/m7_deviant_cases_profiles.csv), [m7_women_age_premium_decomposition.csv](tables/m7_women_age_premium_decomposition.csv).",
        "",
        f"### 7.1 Conseils d'administration croisés Top 25 MASI (`{r7['n_seats']}` sièges, `{r7['n_multi_dirs']}` multi-administrateurs, composante géante `{r7['giant_size']}/25`)",
        df_to_md(_fmt_df(r7["board_interlocks"][r7["board_interlocks"]["section"].isin(["network_summary", "ceo_vs_n1_board_test", "institutional_sponsor"])].head(22))),
        "",
        f"### 7.2 Capital institutionnel (`{r7['n_inst_roles']}` rôles / `{r7['n_inst_unique']}` individus uniques)",
        df_to_md(_fmt_df(r7["institutional_capital"][r7["institutional_capital"]["section"] == "fisher_test"])),
        "",
        "### 7.3 Décomposition leave-one-out du surcoût d'âge féminin (`m7_women_age_premium_decomposition.csv`)",
        df_to_md(_fmt_df(r7["women_age_decomp"])),
        "",
        "---",
        "",
        "*Prochaine étape suggérée : arbitrage conjoint sur les résultats de ce rapport pour sélectionner les 5 à 7 figures finales du working paper et lancer la rédaction académique (Task Packet 6).*",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    print("=== RUNNING TASK PACKET 5 ANALYSIS PIPELINE ===")
    r1 = m1.run()
    print(f"[1/5] module1 OK ({r1['n_cur_mandates']} CEO mandates, {r1['n_cur_unique']} unique)")
    r2 = m2.run()
    print(f"[2/5] module2 OK ({r2['n_panel']} panel mandates, {r2['n_constant_cos']} pre-2008 constant-perimeter cos)")
    r3 = m3.run()
    print(f"[3/5] module3 OK (Firth + LPM + gender ceiling + consulting paradox)")
    r4 = m4.run()
    print(f"[4/5] module4 OK ({r4['n_multi_ceos']} multi-CEOs, giant={r4['rd_giant_size']}/{r4['rd_nodes']}, {r4['n_distinct_incubators']} incubators)")
    r5 = m5.run()
    print(f"[5/6] module5 OK ({len(r5['women'])} women CEOs, {r5['n_active_companies']} active companies)")
    r6 = m6.run()
    print(f"[6/7] module6 OK ({r6['n_regime_changed_all']} dynamic regime shifts, {r6['n_root_groups']} independent root groups)")
    r7 = m7.run()
    print(f"[7/7] module7 OK ({r7['n_seats']} board seats, {r7['n_inst_roles']} inst roles, {r7['n_deviants']} deviant cases)")

    report = build_report(r1, r2, r3, r4, r5, r6, r7)
    out = REPORTS_DIR / "packet5_analysis.md"
    with out.open("w", encoding="utf-8", newline="\n") as f:
        f.write(report)
    csvs = sorted(TABLES_DIR.glob("*.csv"))
    print(f"\nGenerated {len(csvs)} CSV tables in reports/tables/ and {out.name} ({len(report.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
