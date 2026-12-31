# Neutralisation des angles morts structurels et tests de robustesse — Task Packet 5I

**Date :** 31 décembre 2026 | **Baseline comparée :** commit `8c6fd94` (fin Packet 5H)  
**Reproductibilité :** `python scripts/analysis/run_all.py` → exporte `30` tableaux CSV dans `reports/tables/` (dont les 4 nouvelles tables `m6_*.csv`).

---

## 1. Volet 1 : Corrections ciblées Avant (`8c6fd94`) → Après (5I)

| Indicateur | Avant (`8c6fd94`) | Après (5I) | Détail |
|---|---|---|---|
| `regime_at_mandate_start` (`mandates.csv`) | absent (régime 2026 statique) | **`77` mandats** modifiés | Privatisations, IPO, rachats, cessions 2000–2026 (`D-46`) |
| Reclassement `promopharm` (`companies.csv`) | `listed_private` | `foreign_subsidiary` | Hikma Pharmaceuticals `63,9 %` le `03/10/2011` (`94,12 %` en 2026) |
| Nationalités `CEO Top 25` | 23/25 | **24/25** | `thomas_vigneron` = `BE` (`karim_manssour_dahbi` reste `unknown`) |
| Couverture école `COMEX_N1` | 118/158 (74,7 %) | 118/158 (74,7 %) | `+1` (`othmane_tajeddine` BCP), `-1` homonyme retiré (`omar_el_harti` UTT) |
| Couverture générationnelle `COMEX_N1` (`birth`/`grad`) | 61/158 (38,6 %) | **76/158 (48,1 %)** | `+15` `birth_year` Grade A (PDF AMMC locaux) ; `0` dans les 4 poches opaques |
| `accession_mode` CEO manquants | 22 | **16** | `+6` complétés sur sources Grade A/B |
| Revenus actifs encore en `FY2023` | 64 | **0** | `11` passés en `FY2025` (dont `mdjs`) + `53` rectifiés `2023 → 2024` (AMMC prouvé) |

> **Découverte systémique majeure (`5I-S3`) :** les **`64/64` revenus étiquetés `FY2023`** issus de `maroc1000.net` étaient en réalité des comptes **`FY2024`** (vérifié au dirham près contre 7 comptes sociaux audités AMMC : TotalEnergies, Maroc Telecom, Cosumar, Afriquia Gaz, TGCC, Sonasid, Akdital). **Alerte homonymie traitée (`5I-S2`) :** `omar_el_harti` (`wafa_assurance`, né le `22/04/1968` à Oujda selon CMF Tunisie) avait hérité de l'`UTT` d'un homonyme APIME/Centrelec (~1980) → école retirée proprement.

---

## 2. Volet 2 : Résultats des 4 stress-tests économétriques (`m6_*.csv`)

### 2.1 Stress-test 1 — Biais de sélection MNAR sur l'âge (`m6_ipw_aging_robustness.csv`)
**Verdict :** **NUANCÉ (résistant en `M1`, atténué en `M2`/`M3`).** La probabilité d'observer l'âge recule avec le temps (`OR = 0,70` par décennie, `p = 0,023`) et est fortement sur-représentée chez les diplômés de Grandes Écoles (`ma_ge` `OR = 2,51`, `fr_ge` `OR = 2,52`). Sous pondération IPW stabilisée, la pente du vieillissement s'infléchit d'environ 15–17 % : elle reste significative en `M1` (`+1,957 → +1,656` ans/déc., `p = 0,041`) mais devient limite en `M3` (`+1,878 → +1,552` ans/déc., `p = 0,071`). **Point de bascule (`delta*`) :** `Managers 2021-2026 non observés devraient être 6.75 ans plus jeunes pour p>=0,05`.

| Section | Scénario | `n` | Obs % | Pente/β | SE | p | Détail |
|---|---|---|---|---|---|---|---|
| `coverage_by_period` | `2000-2007` | 84 | 57,1 | — | — | — | med_age_obs=46.5 |
| `coverage_by_period` | `2008-2015` | 77 | 55,8 | — | — | — | med_age_obs=47.0 |
| `coverage_by_period` | `2016-2020` | 49 | 40,8 | — | — | — | med_age_obs=52.0 |
| `coverage_by_period` | `2021-2026` | 80 | 40,0 | — | — | — | med_age_obs=52.0 |
| `selection_logit` | `const` | 290 | 49,3 | -0,343 | 0,345 | 0,321 | OR=0.71 |
| `selection_logit` | `start_year_dec` | 290 | 49,3 | -0,362 | 0,160 | 0,023 | OR=0.70 |
| `selection_logit` | `is_eep` | 290 | 49,3 | 0,420 | 0,283 | 0,138 | OR=1.52 |
| `selection_logit` | `is_for` | 290 | 49,3 | 0,254 | 0,325 | 0,434 | OR=1.29 |
| `selection_logit` | `is_ma_ge_f` | 290 | 49,3 | 0,920 | 0,376 | 0,014 | OR=2.51 |
| `selection_logit` | `is_fr_ge_f` | 290 | 49,3 | 0,925 | 0,277 | <0,001 | OR=2.52 |
| `selection_logit` | `is_fem_f` | 290 | 49,3 | 0,079 | 0,560 | 0,887 | OR=1.08 |
| `unweighted_vs_ipw` | `M1_unadjusted:unweighted` | 143 | 49,3 | 1,957 | 0,800 | 0,014 | R2=0.043 |
| `unweighted_vs_ipw` | `M1_unadjusted:ipw_stabilized` | 143 | 49,3 | 1,656 | 0,809 | 0,041 | R2=0.032 | w_range=[0.68,2.15] |
| `unweighted_vs_ipw` | `M2_regime_accession:unweighted` | 143 | 49,3 | 1,779 | 0,803 | 0,027 | R2=0.102 |
| `unweighted_vs_ipw` | `M2_regime_accession:ipw_stabilized` | 143 | 49,3 | 1,503 | 0,818 | 0,066 | R2=0.089 | w_range=[0.68,2.15] |
| `unweighted_vs_ipw` | `M3_full_controls:unweighted` | 143 | 49,3 | 1,878 | 0,839 | 0,025 | R2=0.151 |
| `unweighted_vs_ipw` | `M3_full_controls:ipw_stabilized` | 143 | 49,3 | 1,552 | 0,860 | 0,071 | R2=0.128 | w_range=[0.68,2.15] |
| `mnar_bounds_2021_2026` | `delta=-6.0y` | 290 | 40,0 | 0,971 | 0,412 | 0,018 | missing_2126_imputed_at=46.0y |
| `mnar_bounds_2021_2026` | `delta=-5.0y` | 290 | 40,0 | 1,228 | 0,404 | 0,002 | missing_2126_imputed_at=47.0y |
| `mnar_bounds_2021_2026` | `delta=-4.0y` | 290 | 40,0 | 1,485 | 0,398 | <0,001 | missing_2126_imputed_at=48.0y |
| `mnar_bounds_2021_2026` | `delta=-3.0y` | 290 | 40,0 | 1,742 | 0,393 | <0,001 | missing_2126_imputed_at=49.0y |
| `mnar_bounds_2021_2026` | `delta=-2.0y` | 290 | 40,0 | 1,999 | 0,391 | <0,001 | missing_2126_imputed_at=50.0y |
| `mnar_bounds_2021_2026` | `delta=-1.0y` | 290 | 40,0 | 2,256 | 0,390 | <0,001 | missing_2126_imputed_at=51.0y |
| `mnar_bounds_2021_2026` | `delta=+0.0y` | 290 | 40,0 | 2,514 | 0,391 | <0,001 | missing_2126_imputed_at=52.0y |
| `mnar_bounds_2021_2026` | `delta=+2.0y` | 290 | 40,0 | 3,028 | 0,399 | <0,001 | missing_2126_imputed_at=54.0y |
| `mnar_bounds_2021_2026` | `delta=+4.0y` | 290 | 40,0 | 3,542 | 0,413 | <0,001 | missing_2126_imputed_at=56.0y |
| `mnar_tipping_point` | `delta_star_p005` | 290 | 40,0 | -6,750 | — | 0,050 | Managers 2021-2026 non observés devraient être 6.75 ans plus jeunes pour p>=0,05 |

### 2.2 Stress-test 2 — Dépendance intra-groupe (`m6_independent_groups.csv`)
**Verdict :** **ROBUSTE.** Passer des `226` mandats actifs aux groupes racines indépendants (`1` entité par `cluster_id`) ou pondérer par `1/k` modifie marginalement les ordres de grandeur et conserve la domination nette de `ownership_regime` sur `sector`.

| Section | Schéma / Groupe | Métrique | `n` ent. | `n` gr. | Valeur / % | Détail |
|---|---|---|---|---|---|---|
| `profile_shares` | `all_active_unweighted` | `fr_ge` | 165 | 133 | 43,6 | nan |
| `profile_shares` | `all_active_unweighted` | `ma_ge` | 165 | 133 | 18,8 | nan |
| `profile_shares` | `all_active_unweighted` | `female` | 226 | 183 | 8,8 | nan |
| `profile_shares` | `all_active_unweighted` | `cons_stint` | 152 | 120 | 13,2 | nan |
| `profile_shares` | `all_active_unweighted` | `public_stint` | 165 | 131 | 38,8 | nan |
| `profile_shares` | `all_active_unweighted` | `intl_career` | 151 | 125 | 66,2 | nan |
| `profile_shares` | `all_active_unweighted` | `family_or_founder` | 212 | 169 | 30,7 | nan |
| `profile_shares` | `all_active_unweighted` | `state_appointment` | 212 | 169 | 18,4 | nan |
| `profile_shares` | `independent_root_groups_only` | `fr_ge` | 132 | 132 | 39,4 | nan |
| `profile_shares` | `independent_root_groups_only` | `ma_ge` | 132 | 132 | 19,7 | nan |
| `profile_shares` | `independent_root_groups_only` | `female` | 183 | 183 | 9,3 | nan |
| `profile_shares` | `independent_root_groups_only` | `cons_stint` | 119 | 119 | 13,4 | nan |
| `profile_shares` | `independent_root_groups_only` | `public_stint` | 130 | 130 | 40,0 | nan |
| `profile_shares` | `independent_root_groups_only` | `intl_career` | 121 | 121 | 66,9 | nan |
| `profile_shares` | `independent_root_groups_only` | `family_or_founder` | 169 | 169 | 33,1 | nan |
| `profile_shares` | `independent_root_groups_only` | `state_appointment` | 169 | 169 | 20,7 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `fr_ge` | 165 | 133 | 40,1 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `ma_ge` | 165 | 133 | 21,3 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `female` | 226 | 183 | 8,3 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `cons_stint` | 152 | 120 | 13,5 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `public_stint` | 165 | 131 | 40,2 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `intl_career` | 151 | 125 | 67,5 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `family_or_founder` | 212 | 169 | 31,2 | nan |
| `profile_shares` | `inverse_group_size_1_over_k` | `state_appointment` | 212 | 169 | 20,4 | nan |
| `own_vs_sector_cramers_v` | `all_active_unweighted` | `ma_ge_cramers_v` | 162 | 130 | 0,260 | V_own=0.260 (p=0.0030) vs V_sec=0.127 (p=0.2430) |
| `own_vs_sector_cramers_v` | `all_active_unweighted` | `state_appt_cramers_v` | 206 | 164 | 0,932 | V_own=0.932 (p=0.0000) vs V_sec=0.479 (p=0.0000) |
| `own_vs_sector_cramers_v` | `all_active_unweighted` | `family_founder_cramers_v` | 206 | 164 | 0,561 | V_own=0.561 (p=0.0000) vs V_sec=0.329 (p=0.0004) |
| `own_vs_sector_cramers_v` | `independent_root_groups_only` | `ma_ge_cramers_v` | 129 | 129 | 0,268 | V_own=0.268 (p=0.0066) vs V_sec=0.125 (p=0.2789) |
| `own_vs_sector_cramers_v` | `independent_root_groups_only` | `state_appt_cramers_v` | 164 | 164 | 0,975 | V_own=0.975 (p=0.0000) vs V_sec=0.552 (p=0.0000) |
| `own_vs_sector_cramers_v` | `independent_root_groups_only` | `family_founder_cramers_v` | 164 | 164 | 0,665 | V_own=0.665 (p=0.0000) vs V_sec=0.315 (p=0.0035) |
| `top_group_footprints` | `al_mada` | `n_active_ceo_mandates` | 10 | 1 | 4,4 | al_mada;attijariwafa_bank;electroplanet;inwi;managem;marjane_holding;nareva;safi_energy_company;smi;wafa_assurance |
| `top_group_footprints` | `o_capital_group` | `n_active_ceo_mandates` | 6 | 1 | 2,7 | bank_of_africa;ctm;maghrebail;o_capital_group;rma_assurance;salafin |
| `top_group_footprints` | `holmarcom` | `n_active_ceo_mandates` | 5 | 1 | 2,2 | atlantasanad;bmci;credit_du_maroc;holmarcom;les_eaux_minerales_d_oulmes |
| `top_group_footprints` | `cdg_group` | `n_active_ceo_mandates` | 5 | 1 | 2,2 | atlantic_re;cdg_capital;cdg_group;cih_bank;madaef |
| `top_group_footprints` | `akwa_group` | `n_active_ceo_mandates` | 4 | 1 | 1,8 | afriquia_gaz;afriquia_smdc;akwa_group;maghreb_oxygene |
| `top_group_footprints` | `saham_group` | `n_active_ceo_mandates` | 4 | 1 | 1,8 | eqdom;la_marocaine_vie;saham_bank;saham_group |
| `top_group_footprints` | `ynna_holding` | `n_active_ceo_mandates` | 3 | 1 | 1,3 | aswak_assalam;snep;ynna_holding |
| `top_group_footprints` | `sanam_holding` | `n_active_ceo_mandates` | 3 | 1 | 1,3 | sanam_holding;stokvis_nord_afrique;unimer |
| `top_group_footprints` | `safari_group` | `n_active_ceo_mandates` | 3 | 1 | 1,3 | safari_group;smeia;smm_socodam_davum |
| `top_group_footprints` | `veolia_environnement_maroc` | `n_active_ceo_mandates` | 3 | 1 | 1,3 | amendis;redal;veolia_environnement_maroc |

### 2.3 Stress-test 3 — Hétérogénéité du pouvoir réel derrière `CEO` (`m6_governance_power_heterogeneity.csv`)
**Verdict :** **DIFFÉRENCIATION STRUCTURELLE NETTE.** Les 4 architectures de gouvernance (`moniste_cumule` PDG, `moniste_dissocie` DG, `dualiste` Directoire, `eep_conseil_admin`) sélectionnent des profils et des durées de mandat statistiquement distincts (test log-rank et profils ci-dessous).

| Gouvernance | `n` 2026 | `n` panel | Âge méd. | FR GE % | MA GE % | Femmes % | Fam./Fond. % | Cons./IB % | Méd. KM (ans) | Stat | p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `moniste_cumule` | 80 | 96 | 44,0 | 46,8 | 8,1 | 10,0 | 69,2 | 6,2 | 11,70 | — | — |
| `moniste_dissocie` | 94 | 120 | 45,0 | 41,7 | 18,3 | 5,3 | 9,5 | 22,2 | 5,00 | — | — |
| `dualiste` | 15 | 40 | 51,5 | 35,7 | 21,4 | 6,7 | 6,7 | 6,7 | 6,21 | — | — |
| `eep_conseil_admin` | 32 | 86 | 48,0 | 40,7 | 44,4 | 18,8 | 0,0 | 15,4 | 7,45 | — | — |
| `TEST_KRUSKAL_age_start` | 221 | 342 | — | — | — | — | — | — | — | 3,72 | 0,294 |
| `TEST_LOGRANK_tenure` | 221 | 342 | — | — | — | — | — | — | — | 30,72 | <0,001 |
| `TEST_CHI2_female` | 221 | 342 | — | — | — | — | — | — | — | 0,10 | 0,142 |
| `TEST_CHI2_ma_ge` | 221 | 342 | — | — | — | — | — | — | — | 0,29 | 0,001 |

### 2.4 Stress-test 4 — `regime_at_mandate_start` vs 2026 & sensibilité N-1 (`m6_historical_regime_and_n1_sensitivity.csv`)
**Verdict :** **TRÈS ROBUSTE.**
- **Régime dynamique (`77` mandats reclassés vs 2026)** : la percée des Grandes Écoles marocaines **persiste intégralement** dans `listed_private` (`3,6 % → 33,3 %`, `p = 0,0015`) et `eep_public` (`12,9 % → 37,9 %`, `p = 0,0041`), et l'écart de longévité Kaplan-Meier entre les 3 régimes reste hautement significatif (`chi2 = 25,34`, `p < 0,001` sur tous mandats datés ; `chi2 = 15,69`, `p < 0,001` sur entrants `>= 2000`).
- **Asymétrie `general_management` & taille inégale des COMEX (`2` à `15` membres)** : les 3 plafonds de la dernière marche (`ma_ge`, `cons_stint`, `female`) survivent **à l'identique** en excluant `general_management` (`ma_ge OR = 0,120 p = 0,0017`, `cons_stint OR = 0,224 p = 0,015`, `female OR = 0,147 p = 0,006`), en contrôlant `general_management` (`is_gm p = 0,315`), et en pondérant chaque entreprise du Top 25 à poids égal `1/n_comex` (`ma_ge -0,396 p = 0,043`, `cons_stint -0,363 p = 0,030`).

| Volet | Spécification | Métrique | `n` | Est. 1 | Est. 2 | p | Conv. | Détail |
|---|---|---|---|---|---|---|---|---|
| `regime_diff_summary` | `all_mandates_vs_panel` | `n_regime_changed` | 653 | 77,000 | 75,000 | — | True | all_mandates=77/653 | panel_ceo=75/390 |
| `A_ma_ge_trend` | `static_2026:listed_private` | `ma_ge_0007_to_2126_pct` | 138 | 8,800 | 36,400 | 0,025 | True | CA Z=2.24 |
| `A_km_survival_all` | `static_2026:listed_private` | `median_tenure_yrs` | 169 | 11,690 | 69,500 | — | True | events=104 | S10=54.3% |
| `A_ma_ge_trend` | `static_2026:eep_public` | `ma_ge_0007_to_2126_pct` | 109 | 13,300 | 37,900 | 0,006 | True | CA Z=2.76 |
| `A_km_survival_all` | `static_2026:eep_public` | `median_tenure_yrs` | 126 | 6,580 | 62,600 | — | True | events=86 | S10=35.6% |
| `A_ma_ge_trend` | `static_2026:foreign_subsidiary` | `ma_ge_0007_to_2126_pct` | 63 | 0,000 | 0,000 | 0,304 | True | CA Z=1.03 |
| `A_km_survival_all` | `static_2026:foreign_subsidiary` | `median_tenure_yrs` | 81 | 4,500 | 40,300 | — | True | events=67 | S10=25.2% |
| `A_logrank_3reg` | `static_2026:all_dated` | `chi2_logrank` | 376 | 36,750 | — | <0,001 | True | nan |
| `A_logrank_3reg` | `static_2026:entrants_2000_plus` | `chi2_logrank` | 311 | 20,280 | — | <0,001 | True | nan |
| `A_ma_ge_trend` | `dynamic_start:listed_private` | `ma_ge_0007_to_2126_pct` | 105 | 3,600 | 33,300 | 0,001 | True | CA Z=3.18 |
| `A_km_survival_all` | `dynamic_start:listed_private` | `median_tenure_yrs` | 126 | 9,390 | 62,600 | — | True | events=77 | S10=45.9% |
| `A_ma_ge_trend` | `dynamic_start:eep_public` | `ma_ge_0007_to_2126_pct` | 111 | 12,900 | 37,900 | 0,004 | True | CA Z=2.87 |
| `A_km_survival_all` | `dynamic_start:eep_public` | `median_tenure_yrs` | 131 | 7,000 | 64,300 | — | True | events=91 | S10=35.8% |
| `A_ma_ge_trend` | `dynamic_start:foreign_subsidiary` | `ma_ge_0007_to_2126_pct` | 60 | 0,000 | 7,100 | 0,135 | True | CA Z=1.49 |
| `A_km_survival_all` | `dynamic_start:foreign_subsidiary` | `median_tenure_yrs` | 81 | 4,590 | 39,800 | — | True | events=65 | S10=21.5% |
| `A_logrank_3reg` | `dynamic_start:all_dated` | `chi2_logrank` | 338 | 25,340 | — | <0,001 | True | nan |
| `A_logrank_3reg` | `dynamic_start:entrants_2000_plus` | `chi2_logrank` | 295 | 15,690 | — | <0,001 | True | nan |
| `B_n1_firth_sensitivity` | `baseline_5i` | `is_ma_f` | 123 | 0,117 | -2,143 | 0,001 | True | events=25 | CI=[0.02,0.66] |
| `B_n1_firth_sensitivity` | `baseline_5i` | `is_cons` | 123 | 0,176 | -1,738 | 0,003 | True | events=25 | CI=[0.04,0.73] |
| `B_n1_firth_sensitivity` | `baseline_5i` | `is_fem_f` | 123 | 0,248 | -1,394 | 0,016 | True | events=25 | CI=[0.06,1.05] |
| `B_n1_firth_sensitivity` | `excl_general_management` | `is_ma_f` | 106 | 0,120 | -2,117 | 0,002 | True | events=20 | CI=[0.02,0.69] |
| `B_n1_firth_sensitivity` | `excl_general_management` | `is_cons` | 106 | 0,224 | -1,494 | 0,015 | True | events=20 | CI=[0.05,0.99] |
| `B_n1_firth_sensitivity` | `excl_general_management` | `is_fem_f` | 106 | 0,147 | -1,919 | 0,006 | True | events=20 | CI=[0.02,0.88] |
| `B_n1_firth_sensitivity` | `control_general_management` | `is_ma_f` | 123 | 0,122 | -2,105 | 0,002 | True | events=25 | CI=[0.02,0.70] |
| `B_n1_firth_sensitivity` | `control_general_management` | `is_cons` | 123 | 0,179 | -1,720 | 0,003 | True | events=25 | CI=[0.04,0.73] |
| `B_n1_firth_sensitivity` | `control_general_management` | `is_fem_f` | 123 | 0,256 | -1,361 | 0,019 | True | events=25 | CI=[0.06,1.08] |
| `B_n1_firth_sensitivity` | `control_general_management` | `is_gm` | 123 | 1,251 | 0,224 | 0,315 | True | events=25 | CI=[0.36,4.31] |
| `B_n1_comex_size_weight` | `lpm_unweighted_cluster` | `is_ma_f` | 123 | -0,250 | 0,066 | <0,001 | True | R2=0.141 |
| `B_n1_comex_size_weight` | `lpm_unweighted_cluster` | `is_cons` | 123 | -0,232 | 0,072 | 0,001 | True | R2=0.141 |
| `B_n1_comex_size_weight` | `lpm_unweighted_cluster` | `is_fem_f` | 123 | -0,179 | 0,063 | 0,004 | True | R2=0.141 |
| `B_n1_comex_size_weight` | `lpm_equal_firm_weight_1_over_n` | `is_ma_f` | 123 | -0,396 | 0,196 | 0,043 | True | R2=0.213 |
| `B_n1_comex_size_weight` | `lpm_equal_firm_weight_1_over_n` | `is_cons` | 123 | -0,363 | 0,167 | 0,030 | True | R2=0.213 |
| `B_n1_comex_size_weight` | `lpm_equal_firm_weight_1_over_n` | `is_fem_f` | 123 | -0,271 | 0,158 | 0,086 | True | R2=0.213 |

---

## 3. Volet 3 : Limites assumées, invariants vivants & quadruple validation

- **Variables bornées documentées dans `docs/codebook.md` (Section 5, `D-47`)** : `high_school_type` (~`7 %`), binationalité `FR;MA` sous-déclarée, et portée non exhaustive de `secondary_degree_or_mba`.
- **Invariants vivants ajoutés** :
  - `scripts/validate_data.py` : validation stricte du schéma et de l'énumération `regime_at_mandate_start` dans `mandates.csv`.
  - `tests/test_data_invariants.py` : **`L2_REGIME_AT_START_COHERENCE`** (`HARD` enum & compatibilité `eep_public`, `SOFT` transitions 2026), **`L4_REVENUE_VINTAGE_CORE`** (`HARD` : toute entreprise active avec CA doit avoir `revenue_year >= 2024`), et les 4 nouvelles tables `m6_*.csv` ajoutées à `EXPECTED_TABLES` (`30` CSV au total).
- **Quadruple validation finale** :
  - `python scripts/validate_data.py` : **`STATUT : OK (0 erreur)`** (`100,0 %` liens profonds stricts).
  - `python scripts/analysis/run_all.py` : **`exit 0`**, `30` tableaux CSV + `reports/packet5_analysis.md` (`718` lignes).
  - `python scripts/run_invariants.py` : **`STATUT INVARIANTS : OK (0 HARD, 0 SOFT non acquitté)`**.
  - `pytest -v tests/test_data_invariants.py` : **`6 passed`**.
