# Analyse quantitative, tests économétriques et réseaux — Task Packet 5 (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Source :** Task Packet 5C (données canonisées et validées, 0 erreur)  
**Reproductibilité :** `python scripts/analysis/run_all.py` → exporte 21 tableaux CSV dans `reports/tables/` et génère intégralement ce rapport. *(Aucune figure finale produite dans ce packet.)*

---

## Synthèse critique : robuste, fragile et inattendu

### A. Résultats statistiquement robustes (confirmés sur contrôles de sensibilité)
- **L'actionnariat domine le secteur en 2026** : sur `5` des `9` variables testées (4 régimes principaux, `n = 220` mandats), `ownership_regime` affiche un pseudo-R² de McFadden supérieur à `sector` regroupé. Variables où l'actionnariat l'emporte nettement : nomination publique (`R² = 0,84` vs `0,27`, `p LR = <0,001`), fondateur/héritier (`R² = 0,33` vs `0,11`, `p LR = <0,001`), passage public (`p LR = <0,001`), carrière internationale (`p LR = <0,001`) et Grande École marocaine (`p LR = <0,001`). À l'inverse, `sector` domine nettement pour `ops/ingénierie` (`p LR(sect.|act.) = <0,001`).
- **Percée des Grandes Écoles marocaines** — panel complet (`CA p = <0,001`, `OR/décennie = 1,71`, `p cluster = 0,002`) vs périmètre constant pré-2008 (`CA p = 0,003`, `OR/décennie = 1,50`, `p cluster = 0,021`).
- **Hausse du passage conseil / IB chez les CEO** — panel complet (`CA p = 0,025`, `OR/décennie = 1,48`, `p cluster = 0,002`) vs périmètre constant pré-2008 (`CA p = 0,050`, `OR/décennie = 1,47`, `p cluster = 0,004`).
- **La longévité du mandat dépend fortement du mode d'accession** : test log-rank 4 groupes (`chi2 = 88,80`, `p = <0,001` sur tous mandats datés ; `chi2 = 41,73`, `p = <0,001` sur entrants `>= 2000`).
- **Écarts de survie par régime de propriété (3 régimes)** : `chi2 = 36,02`, `p = <0,001` (tous mandats datés) vs `chi2 = 17,46`, `p = <0,001` (contrôle sans troncature gauche `>= 2000`).
- **Écart Grande École marocaine (CEO vs N-1)** : Top 25 CEO `4,0 %` vs N-1 `30,3 %` — Fisher `p = 0,005` (Spec A appariée), `p = 0,014` (Spec B MASI élargi), `p = 0,008` (Spec C hors `sonasid`/`cosumar`).
- **Exclusion de `legal_hr` au poste de CEO** : Top 25 CEO `0,0 %` vs N-1 `14,6 %` — Fisher `p = 0,048` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,046` (Spec C hors `sonasid`/`cosumar`).
- **Effet multivarié Firth `ma_ge` (Spec A)** : `OR = 0,14`, `p PLRT = 0,008`.

### B. Résultats fragiles, sensibles ou non significatifs
- **Recul des Grandes Écoles françaises** — panel complet (`CA p = 0,006`, `OR/décennie = 0,81`, `p cluster = 0,063`) vs périmètre constant pré-2008 (`CA p = 0,028`, `OR/décennie = 0,86`, `p cluster = 0,201`).
- **Féminisation des nominations CEO** — panel complet (`CA p = <0,001`, `OR/décennie = 2,21`, `p cluster = 0,042`) vs périmètre constant pré-2008 (`CA p = 0,009`, `OR/décennie = 1,78`, `p cluster = 0,181`).
- **Écart Grande École française (CEO vs N-1)** : Top 25 CEO `52,0 %` vs N-1 `31,1 %` — Fisher `p = 0,064` (Spec A appariée), `p = 0,087` (Spec B MASI élargi), `p = 0,032` (Spec C hors `sonasid`/`cosumar`).
- **Paradoxe conseil / IB (N-1 > CEO)** : Top 25 CEO `12,0 %` vs N-1 `32,8 %` — Fisher `p = 0,052` (Spec A appariée), `p = 0,001` (Spec B MASI élargi), `p = 0,052` (Spec C hors `sonasid`/`cosumar`).
- **Sous-représentation des femmes au sommet vs N-1** : Top 25 CEO `8,0 %` vs N-1 `23,4 %` — Fisher `p = 0,113` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,255` (Spec C hors `sonasid`/`cosumar`).

### C. Pistes inattendues de l'exploration libre
- **La majorité des femmes CEO en 2026 dirigent hors du MASI** : **`16 / 20`** femmes CEO (`80,0 %`) sont à la tête d'EEP, de groupes familiaux non cotés ou de filiales étrangères, contre seulement **`4`** dans l'indice MASI (et aucune dans le Top 25 hors 2 cas).
- **L'opacité biographique dépend du régime, pas de la taille** : la corrélation de Spearman entre `log10(CA)` et `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` est non significative (`rho = -0,080`, `p = 0,286`), de même que celle avec `moniste_dissocie` (`rho = 0,093`, `p = 0,213`).
- **Réseau des élites : forte homophilie de circulation, fort ancrage dans quelques incubateurs** : parmi les **`43`** dirigeants multi-mandats, **`59,6 %`** des `52` transitions chronologiques restent dans le même régime de propriété (assortativité `r = 0,275`, modularité `Q = 0,817`), et le graphe projeté des `713` employeurs antérieurs nettoyés présente une modularité `Q = 0,455`.
- **Re-concentration scolaire plutôt que diversification (2000–2026)** : sur le panel, l'indice HHI des écoles passe de `598` (`2000–2007`, dominée par Ponts/X/Mines Paris) à **`737`** (`2021–2026`, polarisée autour d'EMI Rabat et CentraleSupélec).
- **Effet architecture de gouvernance** : sur `232` entreprises actives en 2026, le modèle **`moniste_dissocie`** domine (`99`), devant **`moniste_cumule`** (`80`), tandis que le modèle **`dualiste`** devient résiduel (`15` sociétés actives) après les bascules documentées dans `signals.jsonl` (`187` signaux).

---

## 1. Actionnariat contre secteur en 2026 (`n = 227` mandats / `219` uniques)

*Tableaux complets :* [m1_profiles_by_regime.csv](tables/m1_profiles_by_regime.csv), [m1_ownership_vs_sector_tests.csv](tables/m1_ownership_vs_sector_tests.csv), [m1_eep_substrata.csv](tables/m1_eep_substrata.csv).

### 1.1 Profils des CEO courants par `ownership_regime` (couverture explicite)
| ownership_regime | stratum_type | n_mandates | school_cov_n | school_cov_pct | fr_ge_pct | ma_ge_pct | family_or_founder_pct | state_appointment_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| listed_private | main_test | 66 | 58 | 87,9 | 43,1 | 17,2 | 46,2 | 0,00 | 19,4 | 10,0 | 57,1 | 4,50 |
| eep_public | main_test | 40 | 34 | 85,0 | 38,2 | 41,2 | 0,00 | 92,5 | 90,0 | 17,6 | 45,2 | 15,0 |
| unlisted_family | main_test | 60 | 34 | 56,7 | 50,0 | 11,8 | 63,0 | 0,00 | 20,5 | 11,1 | 70,0 | 10,0 |
| foreign_subsidiary | main_test | 54 | 39 | 72,2 | 48,7 | 10,3 | 2,20 | 2,20 | 35,3 | 20,0 | 97,3 | 7,40 |
| mixed_state_private | small_descriptive | 3 | 1 | 33,3 | 0,00 | 0,00 | 0,00 | 0,00 | 50,0 | 100,0 | 0,00 | 33,3 |
| mutual_or_cooperative | small_descriptive | 4 | 2 | 50,0 | 0,00 | 0,00 | 0,00 | 0,00 | 50,0 | 33,3 | 0,00 | 0,00 |
| ALL | all | 227 | 168 | 74,0 | 44,0 | 19,0 | 31,0 | 18,1 | 39,5 | 14,1 | 66,4 | 8,80 |

### 1.2 Duel `ownership_regime` (4 régimes principaux) vs `sector` regroupé
| label | n_obs | cramer_v_own_corr | cramer_v_sec_corr | mcfadden_r2_own | mcfadden_r2_sec | mcfadden_r2_both | p_lr_own_given_sec | p_lr_sec_given_own | dominant_predictor |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 165 | 0,00 | 0,14 | 0,01 | 0,06 | 0,07 | 0,321 | 0,086 | sector |
| Grande École marocaine | 165 | 0,26 | 0,10 | 0,08 | 0,07 | 0,20 | <0,001 | 0,019 | ownership |
| Fondateur ou héritier familial | 204 | 0,56 | 0,28 | 0,33 | 0,11 | 0,40 | <0,001 | 0,038 | ownership |
| Nomination publique | 204 | 0,93 | 0,45 | 0,84 | 0,27 | 0,91 | <0,001 | 0,131 | ownership |
| Passage secteur public / EEP | 158 | 0,60 | 0,41 | 0,30 | 0,17 | 0,35 | <0,001 | 0,249 | ownership |
| Passage conseil / IB | 145 | 0,00 | 0,15 | 0,02 | 0,11 | 0,14 | 0,366 | 0,145 | sector |
| Carrière internationale | 147 | 0,38 | 0,28 | 0,16 | 0,12 | 0,24 | <0,001 | 0,084 | ownership |
| Femme (genre F) | 220 | 0,06 | 0,10 | 0,03 | 0,10 | 0,15 | 0,073 | 0,065 | sector |
| Fonction ops / ingénierie | 209 | 0,22 | 0,43 | 0,06 | 0,23 | 0,26 | 0,046 | <0,001 | sector |

### 1.3 Hétérogénéité interne des `eep_public` (cotés MASI vs marchands vs agences publiques)
| eep_substratum | n_mandates | entities | school_cov_n | fr_ge_pct | ma_ge_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_n | female_pct | mean_score10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| eep_listed_masi | 2 | cih_bank;marsa_maroc | 2 | 50,0 | 0,00 | 50,0 | 0,00 | 50,0 | 0 | 0,00 | 1,00 |
| eep_unlisted_commercial | 32 | 32 entités | 27 | 37,0 | 44,4 | 93,8 | 19,2 | 50,0 | 5 | 15,6 | 0,91 |
| eep_public_agency | 6 | amdl;amee;cmr;cnss;marchica_med;sonarges | 5 | 40,0 | 40,0 | 83,3 | 16,7 | 20,0 | 1 | 16,7 | 0,93 |
| ALL_EEP | 40 | 40 entités | 34 | 38,2 | 41,2 | 90,0 | 17,6 | 45,2 | 6 | 15,0 | 0,92 |

*Note :* agence publique active actuellement vacante exclue du compte mandats : `agence_bouregreg`.

---

## 2. Dynamique 2000–2026, effet de composition et survie (`n = 390` mandats panel)

*Tableaux complets :* [m2_cohorts_full_vs_constant.csv](tables/m2_cohorts_full_vs_constant.csv), [m2_cohort_trends.csv](tables/m2_cohort_trends.csv), [m2_moroccan_schools_by_regime.csv](tables/m2_moroccan_schools_by_regime.csv), [m2_km_survival_summary.csv](tables/m2_km_survival_summary.csv), [m2_logrank_tests.csv](tables/m2_logrank_tests.csv).

### 2.1 Cohortes de nomination : panel complet vs périmètre constant (`n = 112` entreprises actives dès ≤ 2007)
**Panel complet :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 65 | 80,0 | 7,70 | 57,7 | 3,80 | 1,50 | 3,40 | 14,5 | 30,6 |
| 2000-2007 | 92 | 85,9 | 8,90 | 69,6 | 7,60 | 1,10 | 16,3 | 50,0 | 32,6 |
| 2008-2015 | 88 | 86,4 | 17,1 | 55,3 | 9,20 | 2,30 | 18,8 | 41,9 | 30,2 |
| 2016-2020 | 58 | 82,8 | 25,0 | 41,7 | 18,8 | 8,60 | 17,0 | 50,0 | 15,5 |
| 2021-2026 | 85 | 75,3 | 29,7 | 45,3 | 15,6 | 10,6 | 20,0 | 46,4 | 36,9 |

**Périmètre constant pré-2008 (hors SRM 2024–2025 et créations/IPO post-2007) :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 65 | 80,0 | 7,70 | 57,7 | 3,80 | 1,50 | 3,40 | 14,5 | 30,6 |
| 2000-2007 | 92 | 85,9 | 8,90 | 69,6 | 7,60 | 1,10 | 16,3 | 50,0 | 32,6 |
| 2008-2015 | 66 | 84,8 | 17,9 | 53,6 | 8,90 | 1,50 | 18,3 | 43,9 | 25,8 |
| 2016-2020 | 43 | 81,4 | 20,0 | 45,7 | 22,9 | 7,00 | 14,7 | 48,8 | 11,6 |
| 2021-2026 | 62 | 75,8 | 25,5 | 46,8 | 19,1 | 8,10 | 18,9 | 55,7 | 21,3 |

### 2.2 Tests de tendance (Cochran-Armitage + logit continu par décennie, SE clusterisées)
| scope | variable | label | n_obs | ca_z | ca_p | logit_or_per_decade | logit_p_cluster |
|---|---|---|---|---|---|---|---|
| full_panel | ma_ge_known | Grande École marocaine | 319 | 3,94 | <0,001 | 1,71 | 0,002 |
| full_panel | fr_ge_known | Grande École française | 319 | -2,74 | 0,006 | 0,81 | 0,063 |
| full_panel | intl_known | Diplôme international | 319 | 2,63 | 0,008 | 1,77 | 0,005 |
| full_panel | female_f | Femme (genre F) | 388 | 3,42 | <0,001 | 2,21 | 0,042 |
| full_panel | cons_known | Passage conseil / IB | 342 | 2,24 | 0,025 | 1,48 | 0,002 |
| full_panel | is_salaried_acc | Accession manager salarié | 382 | 2,91 | 0,004 | 1,37 | 0,001 |
| full_panel | is_state_acc | Accession nomination publique | 382 | -0,00 | 0,999 | 1,03 | 0,757 |
| full_panel | is_fam_acc | Accession fondateur/héritier | 382 | -5,66 | <0,001 | 0,40 | <0,001 |
| constant_perimeter_pre2008 | ma_ge_known | Grande École marocaine | 269 | 3,02 | 0,003 | 1,50 | 0,021 |
| constant_perimeter_pre2008 | fr_ge_known | Grande École française | 269 | -2,19 | 0,028 | 0,86 | 0,201 |
| constant_perimeter_pre2008 | intl_known | Diplôme international | 269 | 3,13 | 0,002 | 1,97 | 0,002 |
| constant_perimeter_pre2008 | female_f | Femme (genre F) | 328 | 2,61 | 0,009 | 1,78 | 0,181 |
| constant_perimeter_pre2008 | cons_known | Passage conseil / IB | 292 | 1,96 | 0,050 | 1,47 | 0,004 |
| constant_perimeter_pre2008 | is_salaried_acc | Accession manager salarié | 324 | 3,81 | <0,001 | 1,53 | <0,001 |
| constant_perimeter_pre2008 | is_state_acc | Accession nomination publique | 324 | -2,18 | 0,029 | 0,85 | 0,091 |
| constant_perimeter_pre2008 | is_fam_acc | Accession fondateur/héritier | 324 | -5,36 | <0,001 | 0,37 | <0,001 |

### 2.3 Percée des Grandes Écoles marocaines ventilée par régime
| segment | cohort | n_mandates | school_cov_n | ma_ge_n | ma_ge_pct | fr_ge_n | fr_ge_pct |
|---|---|---|---|---|---|---|---|
| eep_public | <2000 | 17 | 13 | 1 | 7,70 | 7 | 53,8 |
| eep_public | 2000-2007 | 32 | 30 | 4 | 13,3 | 20 | 66,7 |
| eep_public | 2008-2015 | 31 | 27 | 9 | 33,3 | 11 | 40,7 |
| eep_public | 2016-2020 | 12 | 10 | 5 | 50,0 | 3 | 30,0 |
| eep_public | 2021-2026 | 34 | 29 | 11 | 37,9 | 14 | 48,3 |
| eep_public | TREND_CA | 109 | 109 | 30 | 2,76 | 0 | 0,01 |
| listed_private_masi | <2000 | 36 | 29 | 3 | 10,3 | 13 | 44,8 |
| listed_private_masi | 2000-2007 | 28 | 24 | 2 | 8,30 | 19 | 79,2 |
| listed_private_masi | 2008-2015 | 28 | 23 | 4 | 17,4 | 10 | 43,5 |
| listed_private_masi | 2016-2020 | 30 | 24 | 3 | 12,5 | 13 | 54,2 |
| listed_private_masi | 2021-2026 | 32 | 22 | 8 | 36,4 | 10 | 45,5 |
| listed_private_masi | TREND_CA | 122 | 122 | 20 | 2,27 | 0 | 0,02 |
| top25_masi | <2000 | 16 | 15 | 0 | 0,00 | 11 | 73,3 |
| top25_masi | 2000-2007 | 21 | 16 | 0 | 0,00 | 13 | 81,2 |
| top25_masi | 2008-2015 | 17 | 16 | 1 | 6,20 | 10 | 62,5 |
| top25_masi | 2016-2020 | 18 | 17 | 3 | 17,6 | 8 | 47,1 |
| top25_masi | 2021-2026 | 18 | 17 | 3 | 17,6 | 6 | 35,3 |
| top25_masi | TREND_CA | 81 | 81 | 7 | 2,41 | 0 | 0,02 |
| foreign_subsidiary | <2000 | 9 | 7 | 0 | 0,00 | 7 | 100,0 |
| foreign_subsidiary | 2000-2007 | 18 | 14 | 0 | 0,00 | 9 | 64,3 |
| foreign_subsidiary | 2008-2015 | 21 | 19 | 0 | 0,00 | 15 | 78,9 |
| foreign_subsidiary | 2016-2020 | 13 | 11 | 2 | 18,2 | 3 | 27,3 |
| foreign_subsidiary | 2021-2026 | 17 | 12 | 0 | 0,00 | 5 | 41,7 |
| foreign_subsidiary | TREND_CA | 63 | 63 | 2 | 1,01 | 0 | 0,31 |

### 2.4 Durées de mandat : Kaplan-Meier (censure à droite au `2026-12-30`) et sensibilité entrants ≥ 2000
| sample | factor | group | n | events_ended | censored_2026 | median_years | median_ci_lo | median_ci_hi | surv_5y_pct | surv_10y_pct | rmst_15y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_dated_panel | overall | ALL | 388 | 265 | 123 | 7,07 | 6,33 | 8,67 | 61,6 | 41,6 | 8,42 |
| all_dated_panel | ownership_regime | eep_public | 126 | 86 | 40 | 6,58 | 5,63 | 7,63 | 62,6 | 35,6 | 7,95 |
| all_dated_panel | ownership_regime | foreign_subsidiary | 78 | 64 | 14 | 4,50 | 3,33 | 5,08 | 40,0 | 25,9 | 6,24 |
| all_dated_panel | ownership_regime | listed_private | 173 | 107 | 66 | 10,9 | 7,71 | 16,2 | 70,1 | 53,8 | 9,78 |
| all_dated_panel | ownership_regime | mixed_state_private | 10 | 8 | 2 | 6,01 | 3,92 | 7,25 | 62,5 | 12,5 | 6,22 |
| all_dated_panel | accession_group | founder_or_family_heir | 49 | 19 | 30 | 36,5 | 33,0 | 61,9 | 93,7 | 86,7 | 13,6 |
| all_dated_panel | accession_group | salaried_manager | 159 | 113 | 46 | 6,01 | 4,71 | 8,25 | 55,0 | 35,9 | 7,73 |
| all_dated_panel | accession_group | state_appointment | 115 | 77 | 38 | 7,00 | 6,21 | 7,86 | 65,4 | 37,0 | 8,20 |
| all_dated_panel | accession_group | foreign_parent_transfer | 59 | 52 | 7 | 4,48 | 3,21 | 5,08 | 39,5 | 18,2 | 5,34 |
| entrants_2000_plus | overall | ALL | 323 | 217 | 106 | 5,92 | 5,00 | 7,00 | 55,7 | 33,7 | 7,50 |
| entrants_2000_plus | ownership_regime | eep_public | 109 | 69 | 40 | 6,61 | 4,76 | 8,67 | 59,7 | 35,7 | 7,89 |
| entrants_2000_plus | ownership_regime | foreign_subsidiary | 69 | 55 | 14 | 3,96 | 3,12 | 4,95 | 34,3 | 19,5 | 5,52 |
| entrants_2000_plus | ownership_regime | listed_private | 134 | 85 | 49 | 6,69 | 5,50 | 10,0 | 62,7 | 40,6 | 8,29 |
| entrants_2000_plus | ownership_regime | mixed_state_private | 10 | 8 | 2 | 6,01 | 3,92 | 7,25 | 62,5 | 12,5 | 6,22 |
| entrants_2000_plus | accession_group | founder_or_family_heir | 20 | 6 | 14 | — | 10,0 | — | 83,9 | 67,8 | 11,9 |
| entrants_2000_plus | accession_group | salaried_manager | 150 | 104 | 46 | 5,87 | 4,70 | 7,71 | 55,0 | 34,3 | 7,55 |
| entrants_2000_plus | accession_group | state_appointment | 96 | 58 | 38 | 7,00 | 5,08 | 9,97 | 63,1 | 37,0 | 8,14 |
| entrants_2000_plus | accession_group | foreign_parent_transfer | 54 | 48 | 6 | 3,75 | 3,00 | 4,75 | 33,3 | 11,7 | 4,64 |

**Tests log-rank Mantel-Haenszel :**
| sample | factor | comparison | n | chi2 | dof | p_value |
|---|---|---|---|---|---|---|
| all_dated_panel | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 377 | 36,0 | 2 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs eep_public | 299 | 15,1 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs foreign_subsidiary | 251 | 30,4 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | eep_public vs foreign_subsidiary | 204 | 3,50 | 1 | 0,061 |
| all_dated_panel | accession_group_4way | 4 grouped accession modes | 382 | 88,8 | 3 | <0,001 |
| entrants_2000_plus | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 312 | 17,5 | 2 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs eep_public | 243 | 0,23 | 1 | 0,631 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs foreign_subsidiary | 203 | 15,7 | 1 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | eep_public vs foreign_subsidiary | 178 | 10,4 | 1 | 0,001 |
| entrants_2000_plus | accession_group_4way | 4 grouped accession modes | 320 | 41,7 | 3 | <0,001 |

---

## 3. Le passage de la dernière marche (`COMEX_N1` vs `CEO`)

*Tableaux complets :* [m3_n1_vs_ceo_bivariate.csv](tables/m3_n1_vs_ceo_bivariate.csv), [m3_firth_and_lpm_models.csv](tables/m3_firth_and_lpm_models.csv), [m3_gender_functional_ceiling.csv](tables/m3_gender_functional_ceiling.csv), [m3_consulting_paradox.csv](tables/m3_consulting_paradox.csv).

### 3.1 Comparaison bivariée et tests exacts de Fisher (3 spécifications)
**Spec A — Top 25 MASI apparié (`25` CEO vs `158` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 25 | 52,0 | 37 | 119 | 31,1 | 20,9 | 2,40 | 0,064 |
| Grande École marocaine | 1 | 25 | 4,00 | 36 | 119 | 30,3 | -26,3 | 0,10 | 0,005 |
| Diplôme international | 6 | 25 | 24,0 | 14 | 119 | 11,8 | 12,2 | 2,37 | 0,119 |
| Femme (genre F) | 2 | 25 | 8,00 | 37 | 158 | 23,4 | -15,4 | 0,28 | 0,113 |
| Passage conseil / IB | 3 | 25 | 12,0 | 40 | 122 | 32,8 | -20,8 | 0,28 | 0,052 |
| Passage secteur public / EEP | 4 | 25 | 16,0 | 21 | 117 | 17,9 | -1,90 | 0,87 | 1,000 |
| Carrière internationale | 14 | 25 | 56,0 | 62 | 121 | 51,2 | 4,80 | 1,21 | 0,826 |
| Fonction legal_hr | 0 | 25 | 0,00 | 23 | 158 | 14,6 | -14,6 | 0,00 | 0,048 |
| Fonction finance_audit | 8 | 25 | 32,0 | 33 | 158 | 20,9 | 11,1 | 1,78 | 0,300 |
| Fonction operations_engineering | 5 | 25 | 20,0 | 46 | 158 | 29,1 | -9,10 | 0,61 | 0,473 |
| Fonction commercial_marketing | 1 | 25 | 4,00 | 31 | 158 | 19,6 | -15,6 | 0,17 | 0,085 |
| Fonction general_management | 4 | 25 | 16,0 | 13 | 158 | 8,20 | 7,80 | 2,12 | 0,258 |

**Spec C — Robustesse hors `sonasid` et `cosumar` (`23` CEO vs `140` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 23 | 56,5 | 37 | 116 | 31,9 | 24,6 | 2,78 | 0,032 |
| Grande École marocaine | 1 | 23 | 4,30 | 35 | 116 | 30,2 | -25,8 | 0,11 | 0,008 |
| Diplôme international | 6 | 23 | 26,1 | 13 | 116 | 11,2 | 14,9 | 2,80 | 0,090 |
| Femme (genre F) | 2 | 23 | 8,70 | 30 | 140 | 21,4 | -12,7 | 0,35 | 0,255 |
| Passage conseil / IB | 3 | 23 | 13,0 | 40 | 119 | 33,6 | -20,6 | 0,30 | 0,052 |
| Passage secteur public / EEP | 4 | 23 | 17,4 | 21 | 114 | 18,4 | -1,00 | 0,93 | 1,000 |
| Carrière internationale | 12 | 23 | 52,2 | 60 | 117 | 51,3 | 0,90 | 1,04 | 1,000 |
| Fonction legal_hr | 0 | 23 | 0,00 | 21 | 140 | 15,0 | -15,0 | 0,00 | 0,046 |
| Fonction finance_audit | 8 | 23 | 34,8 | 31 | 140 | 22,1 | 12,6 | 1,88 | 0,195 |
| Fonction operations_engineering | 3 | 23 | 13,0 | 38 | 140 | 27,1 | -14,1 | 0,40 | 0,198 |
| Fonction commercial_marketing | 1 | 23 | 4,30 | 29 | 140 | 20,7 | -16,4 | 0,17 | 0,080 |
| Fonction general_management | 4 | 23 | 17,4 | 13 | 140 | 9,30 | 8,10 | 2,06 | 0,266 |

### 3.2 Régression logistique pénalisée de Firth et LPM à effets fixes entreprise
**Spec A (`firth_logit_cc`, `firth_logit_full`, `lpm_firm_fe`) :**
| model | n | events | converged | term | coef | odds_ratio | ci_low | ci_high | p_value | p_type |
|---|---|---|---|---|---|---|---|---|---|---|
| firth_logit_cc | 126 | 25 | True | intercept | -0,33 | 0,72 | 0,32 | 1,65 | — | PLRT |
| firth_logit_cc | 126 | 25 | True | female_f | -0,83 | 0,44 | 0,10 | 1,89 | 0,136 | PLRT |
| firth_logit_cc | 126 | 25 | True | fr_ge | 0,07 | 1,07 | 0,40 | 2,86 | 0,238 | PLRT |
| firth_logit_cc | 126 | 25 | True | ma_ge | -1,96 | 0,14 | 0,02 | 0,85 | 0,008 | PLRT |
| firth_logit_cc | 126 | 25 | True | cons_stint | -1,51 | 0,22 | 0,06 | 0,76 | 0,004 | PLRT |
| firth_logit_cc | 126 | 25 | True | pub_stint | -0,40 | 0,67 | 0,19 | 2,30 | 0,228 | PLRT |
| firth_logit_cc | 126 | 25 | True | fn_legal_hr | -2,23 | 0,11 | 0,01 | 1,93 | 0,031 | PLRT |
| firth_logit_full | 183 | 25 | True | intercept | -1,97 | 0,14 | 0,08 | 0,26 | — | PLRT |
| firth_logit_full | 183 | 25 | True | female_f | -0,58 | 0,56 | 0,14 | 2,22 | 0,189 | PLRT |
| firth_logit_full | 183 | 25 | True | fr_ge_obs | 1,08 | 2,96 | 1,25 | 7,00 | 0,006 | PLRT |
| firth_logit_full | 183 | 25 | True | legal_hr_obs | -1,76 | 0,17 | 0,01 | 2,99 | 0,089 | PLRT |
| lpm_firm_fe | 126 | 25 | True | intercept | 0,32 | — | 0,20 | 0,45 | <0,001 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | female_f | -0,04 | — | -0,20 | 0,12 | 0,628 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | fr_ge | 0,11 | — | -0,10 | 0,33 | 0,303 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | ma_ge | -0,15 | — | -0,36 | 0,05 | 0,130 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | cons_stint | -0,21 | — | -0,43 | 0,00 | 0,052 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | pub_stint | -0,04 | — | -0,39 | 0,31 | 0,830 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | fn_legal_hr | -0,22 | — | -0,37 | -0,07 | 0,005 | OLS_cluster |

### 3.3 Mécanisme (a) : plafond de verre fonctionnel lié au genre
| function | n1_total | n1_female | n1_female_pct | share_of_n1_women_pct | ceo_masi_2026_n | ceo_masi_2026_share_pct | ceo_masi_hist_n | ceo_masi_hist_share_pct | ceo_masi_hist_female_n |
|---|---|---|---|---|---|---|---|---|---|
| legal_hr | 23 | 12 | 52,2 | 32,4 | 0 | 0,00 | 3 | 1,30 | 0 |
| strategy_consulting | 12 | 4 | 33,3 | 10,8 | 3 | 3,70 | 9 | 4,00 | 0 |
| commercial_marketing | 31 | 8 | 25,8 | 21,6 | 4 | 4,90 | 11 | 4,90 | 1 |
| operations_engineering | 46 | 8 | 17,4 | 21,6 | 15 | 18,5 | 38 | 17,0 | 0 |
| finance_audit | 33 | 4 | 12,1 | 10,8 | 16 | 19,8 | 39 | 17,4 | 3 |
| general_management | 13 | 1 | 7,70 | 2,70 | 24 | 29,6 | 84 | 37,5 | 3 |
| PIPELINE_COUNTERFACTUAL | 158 | 37 | 23,4 | 13,7 | 81 | 4,90 | 224 | 82,1 | 7 |

*Contrefactuel de tri fonctionnel :* en appliquant les taux actuels de féminisation N-1 de chaque fonction à la structure historique des fonctions pré-CEO au MASI (`2000–2026`), la part attendue de femmes CEO serait de **`13,7 %`** (contre **`23,4 %`** au N-1 et **`4,9 %`** observé chez les CEO MASI 2026). Le tri fonctionnel n'explique donc qu'une partie de l'écart ; le reste relève d'un filtre vertical supplémentaire.

### 3.4 Mécanisme (b) : paradoxe du conseil / banque d'affaires (`N-1` vs `CEO`)
| dimension | stratum | n1_k | n1_n | n1_pct | ceo_k | ceo_n | ceo_pct |
|---|---|---|---|---|---|---|---|
| by_function | legal_hr | 5 | 20 | 25,0 | 0 | 0 | — |
| by_function | strategy_consulting | 5 | 9 | 55,6 | 2 | 3 | 66,7 |
| by_function | commercial_marketing | 7 | 24 | 29,2 | 0 | 4 | 0,00 |
| by_function | operations_engineering | 1 | 28 | 3,60 | 0 | 15 | 0,00 |
| by_function | finance_audit | 14 | 28 | 50,0 | 5 | 15 | 33,3 |
| by_function | general_management | 8 | 13 | 61,5 | 0 | 18 | 0,00 |
| by_start_cohort | <2015 | 7 | 14 | 50,0 | 12 | 106 | 11,3 |
| by_start_cohort | 2015-2020 | 9 | 27 | 33,3 | 11 | 41 | 26,8 |
| by_start_cohort | 2021-2026 | 20 | 43 | 46,5 | 8 | 41 | 19,5 |
| by_start_cohort | date_inconnue | 4 | 38 | 10,5 | 0 | 0 | — |
| birth_year_summary | COMEX_N1 | 8 | 15 | 1971,1 | 6 | 158 | 1973,4 |
| birth_year_summary | CEO_Top25 | 1 | 11 | 1961,5 | 10 | 25 | 1968,0 |
| birth_year_summary | CEO_MASI | 2 | 20 | 1963,0 | 18 | 81 | 1965,5 |

---

## 4. Réseaux, incubateurs et circulation des élites (`networkx`)

*Tableaux complets :* [m4_revolving_door_centralities.csv](tables/m4_revolving_door_centralities.csv), [m4_regime_transition_matrix.csv](tables/m4_regime_transition_matrix.csv), [m4_incubator_network.csv](tables/m4_incubator_network.csv), [m4_communities.csv](tables/m4_communities.csv).

- **Graphe de circulation inter-entreprises (2000–2026)** : `43` dirigeants multi-mandats | `61` entreprises, `55` arêtes | `18` composantes connexes (composante géante : **`18`** entreprises) | assortativité par régime : **`0,275`** | modularité : **`0,817`** | transitions intra-régime : **`59,6 %`** (`n = 52`).
- **Graphe biparti des incubateurs (`prior_key_employers` nettoyés)** : `443` individus, `713` employeurs distincts | projection (degré ≥ 3) : `68` incubateurs, `146` liens, modularité : **`0,455`**.

### 4.1 Top 12 des entreprises les plus centrales (circulation CEO)
| company_id | ownership_regime | degree | weighted_degree | betweenness | community_id |
|---|---|---|---|---|---|
| lesieur_cristal | foreign_subsidiary | 8 | 8 | 0,05 | 1 |
| managem | listed_private | 5 | 8 | 0,01 | 1 |
| smi | listed_private | 5 | 8 | 0,01 | 1 |
| ocp_group | eep_public | 5 | 5 | 0,03 | 1 |
| cnia_saada | listed_private | 3 | 4 | 0,00 | 2 |
| sanlam_maroc | foreign_subsidiary | 3 | 4 | 0,00 | 2 |
| holcim_maroc | foreign_subsidiary | 1 | 4 | 0,00 | 14 |
| lafarge_ciments | foreign_subsidiary | 1 | 4 | 0,00 | 14 |
| ona | listed_private | 4 | 4 | 0,00 | 1 |
| one | eep_public | 3 | 3 | 0,02 | 4 |
| cosumar | listed_private | 3 | 3 | 0,01 | 1 |
| wafa_assurance | listed_private | 3 | 3 | 0,01 | 3 |

### 4.2 Matrice de transition entre régimes (dirigeants multi-mandats)
| from_regime | eep_public | foreign_subsidiary | listed_private | mixed_state_private | unlisted_family | total_out | same_regime_pct |
|---|---|---|---|---|---|---|---|
| eep_public | 9 | 1 | 0 | 0 | 0 | 10 | 90,0 |
| foreign_subsidiary | 3 | 9 | 3 | 0 | 0 | 15 | 60,0 |
| listed_private | 3 | 3 | 12 | 0 | 0 | 18 | 66,7 |
| mixed_state_private | 1 | 0 | 1 | 0 | 0 | 2 | 0,00 |
| unlisted_family | 0 | 1 | 5 | 0 | 1 | 7 | 14,3 |

### 4.3 Top 18 des incubateurs nationaux et internationaux (après nettoyage D-25)
| incubator | n_alumni | n_regimes_reached | regime_entropy | dominant_regime | proj_betweenness | community_id |
|---|---|---|---|---|---|---|
| CDG | 23 | 2 | 0,39 | eep_public | 0,14 | 1 |
| OCP | 18 | 5 | 1,44 | listed_private | 0,08 | 5 |
| ONA | 14 | 4 | 1,12 | listed_private | 0,14 | 1 |
| BMCI | 14 | 4 | 1,09 | eep_public | 0,10 | 2 |
| Ministère des Finances | 13 | 4 | 0,94 | eep_public | 0,11 | 1 |
| Procter & Gamble | 11 | 4 | 1,17 | foreign_subsidiary | 0,11 | 3 |
| Attijariwafa Bank | 11 | 5 | 1,29 | listed_private | 0,04 | 2 |
| BNP Paribas | 11 | 4 | 1,16 | listed_private | 0,03 | 2 |
| Crédit du Maroc | 10 | 3 | 0,90 | eep_public | 0,05 | 2 |
| Société Générale | 10 | 3 | 0,80 | listed_private | 0,03 | 2 |
| Bank of Africa | 10 | 5 | 1,42 | listed_private | 0,06 | 2 |
| BCP | 8 | 4 | 1,25 | mixed_state_private | 0,00 | 1 |
| Ministère de l'Intérieur | 8 | 1 | 0,00 | eep_public | 0,01 | 6 |
| Royal Air Maroc | 7 | 3 | 0,96 | eep_public | 0,03 | 1 |
| Ministère du Commerce et de l'Industrie | 7 | 2 | 0,60 | eep_public | 0,02 | 1 |
| LafargeHolcim | 7 | 4 | 1,28 | foreign_subsidiary | 0,00 | 6 |
| Société Générale Maroc | 6 | 2 | 0,64 | listed_private | 0,01 | 2 |
| BMCE Capital | 6 | 3 | 0,87 | listed_private | 0,04 | 2 |

### 4.4 Communautés détectées (modularité gloutonne)
| network | community_id | n_nodes | dominant_regime | regime_mix | sample_nodes |
|---|---|---|---|---|---|
| revolving_door_ceo | 1 | 10 | listed_private | listed_private:4;eep_public:3;foreign_subsidiary:3 | branoma;cih_bank;cosumar;credit_agricole_du_maroc;lesieur_cristal;managem;ocp_group;ona;sbm;smi |
| revolving_door_ceo | 2 | 5 | foreign_subsidiary | foreign_subsidiary:2;eep_public:1;listed_private:1;unlisted_family:1 | allianz_maroc;cnia_saada;cnss;saham_group;sanlam_maroc |
| revolving_door_ceo | 3 | 4 | listed_private | listed_private:2;mixed_state_private:1;foreign_subsidiary:1 | centrale_danone;cmt;maroc_leasing;wafa_assurance |
| revolving_door_ceo | 4 | 4 | eep_public | eep_public:4 | one;onee;onep;royal_air_maroc |
| revolving_door_ceo | 5 | 4 | eep_public | eep_public:3;foreign_subsidiary:1 | barid_al_maghrib;cdg_group;masen;totalenergies_marketing_maroc |
| revolving_door_ceo | 6 | 3 | eep_public | eep_public:1;mixed_state_private:1;foreign_subsidiary:1 | bcp;fonds_mohammed_vi;maroc_telecom |
| revolving_door_ceo | 7 | 3 | listed_private | listed_private:2;unlisted_family:1 | atlantasanad;holmarcom;les_eaux_minerales_d_oulmes |
| revolving_door_ceo | 8 | 3 | unlisted_family | unlisted_family:1;foreign_subsidiary:1;eep_public:1 | longometal_afrique;sonasid;tanger_med_group |
| revolving_door_ceo | 9 | 3 | eep_public | eep_public:3 | agence_bouregreg;al_omrane;marchica_med |
| revolving_door_ceo | 10 | 2 | listed_private | listed_private:2 | attijariwafa_bank;bcm |
| revolving_door_ceo | 11 | 2 | listed_private | listed_private:2 | fenie_brossette;zellidja |
| revolving_door_ceo | 12 | 2 | listed_private | listed_private:2 | auto_nejma;vicenne |
| revolving_door_ceo | 13 | 2 | foreign_subsidiary | foreign_subsidiary:1;listed_private:1 | maghrebail;risma |
| revolving_door_ceo | 14 | 2 | foreign_subsidiary | foreign_subsidiary:2 | holcim_maroc;lafarge_ciments |
| revolving_door_ceo | 15 | 2 | eep_public | eep_public:2 | marsa_maroc;odep |
| revolving_door_ceo | 16 | 2 | listed_private | listed_private:1;unlisted_family:1 | bank_of_africa;o_capital_group |
| revolving_door_ceo | 17 | 2 | unlisted_family | unlisted_family:1;listed_private:1 | sanam_holding;unimer |
| revolving_door_ceo | 18 | 2 | unlisted_family | unlisted_family:2 | safari_group;smeia |
| revolving_door_ceo | 19 | 2 | foreign_subsidiary | foreign_subsidiary:2 | sopriam;stellantis_maroc |
| revolving_door_ceo | 20 | 2 | listed_private | listed_private:1;unlisted_family:1 | best_financiere;label_vie |
| incubator_projection_deg3 | 1 | 15 | eep_public | eep_public:65;listed_private:23;foreign_subsidiary:5;unlisted_family:4;mixed_state_private:4 | CDG;ONA;Ministère des Finances;BCP;Royal Air Maroc;Ministère du Commerce et de l'Industrie;CIH Bank;Ministère de l'Habitat et de l'Urbanisme;CCG;Agence pour l'Aménagement de la Vallée du Bouregreg |
| incubator_projection_deg3 | 2 | 13 | listed_private | listed_private:45;eep_public:32;foreign_subsidiary:8;unlisted_family:4;mixed_state_private:3 | BMCI;BNP Paribas;Attijariwafa Bank;Crédit du Maroc;Société Générale;Bank of Africa;BMCE Capital;Société Générale Maroc;Bourse de Casablanca;Suez |
| incubator_projection_deg3 | 3 | 9 | foreign_subsidiary | foreign_subsidiary:19;listed_private:10;eep_public:7;unlisted_family:4;mixed_state_private:1 | Procter & Gamble;Saham Group;Nestlé;FinanceCom;Danone;ONMT;Alliances;Coca-Cola;Méditel |
| incubator_projection_deg3 | 4 | 8 | listed_private | listed_private:22;foreign_subsidiary:5;mixed_state_private:2;eep_public:2;mutual_or_cooperative:1 | PwC;CFG Bank;EY;SNI / Al Mada;BCM;Deloitte;Optorg;REIM Partners |
| incubator_projection_deg3 | 5 | 8 | listed_private | listed_private:19;eep_public:16;unlisted_family:4;foreign_subsidiary:3;mixed_state_private:3 | OCP;Akwa Group;Cosumar;ONE;SAMIR;Gouvernement du Maroc;CDER;SOMED |
| incubator_projection_deg3 | 6 | 6 | eep_public | eep_public:25;listed_private:4;foreign_subsidiary:3;unlisted_family:3;mixed_state_private:1 | Ministère de l'Intérieur;LafargeHolcim;ODEP;Ministère de l'Équipement;Ministère de l'Équipement et du Transport;Arthur Andersen |
| incubator_projection_deg3 | 7 | 2 | foreign_subsidiary | foreign_subsidiary:10 | Heidelberg Materials;Italcementi |
| incubator_projection_deg3 | 8 | 1 | listed_private | listed_private:3 | Hikma |
| incubator_projection_deg3 | 9 | 1 | listed_private | listed_private:2;foreign_subsidiary:1 | Groupe Premium |
| incubator_projection_deg3 | 10 | 1 | listed_private | listed_private:3 | Crédit Agricole |
| incubator_projection_deg3 | 11 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | Redal |
| incubator_projection_deg3 | 12 | 1 | foreign_subsidiary | foreign_subsidiary:4 | Groupe Castel |
| incubator_projection_deg3 | 13 | 1 | listed_private | listed_private:3 | Ynna Holding |
| incubator_projection_deg3 | 14 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | TotalEnergies |

---

## 5. Exploration libre

*Tableaux complets :* [m5_size_effects.csv](tables/m5_size_effects.csv), [m5_opacity_determinants.csv](tables/m5_opacity_determinants.csv), [m5_women_ceos_all_regimes.csv](tables/m5_women_ceos_all_regimes.csv), [m5_school_concentration.csv](tables/m5_school_concentration.csv), [m5_governance_architecture.csv](tables/m5_governance_architecture.csv).

### 5.1 Effet de la taille (`revenue_mad_millions`, quartiles et corrélations de Spearman)
| quartile | n | rev_min_mad_m | rev_max_mad_m | school_cov_pct | neg_conf_pct | fr_ge_pct | ma_ge_pct | cons_ib_pct | intl_car_pct | female_pct | dissociated_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1_plus_petit | 45 | 0,00 | 1535,0 | 80,0 | 20,0 | 47,2 | 22,2 | 13,2 | 70,0 | 4,40 | 33,3 |
| Q2 | 45 | 1550,0 | 3050,0 | 62,2 | 35,6 | 39,3 | 17,9 | 13,6 | 71,4 | 6,70 | 51,1 |
| Q3 | 46 | 3088,0 | 6200,0 | 71,7 | 28,3 | 39,4 | 21,2 | 15,4 | 65,5 | 8,70 | 50,0 |
| Q4_plus_grand | 44 | 6353,0 | 382000,0 | 81,8 | 18,2 | 55,6 | 5,60 | 10,0 | 70,3 | 6,80 | 52,3 |
| SPEARMAN_fr_ge | 133 | 0,08 | 0,37 | — | — | — | — | — | — | — | — |
| SPEARMAN_ma_ge | 133 | -0,11 | 0,21 | — | — | — | — | — | — | — | — |
| SPEARMAN_consulting_ib | 116 | 0,02 | 0,84 | — | — | — | — | — | — | — | — |
| SPEARMAN_intl_career | 117 | -0,01 | 0,87 | — | — | — | — | — | — | — | — |
| SPEARMAN_opacity_neg_conf | 180 | -0,08 | 0,29 | — | — | — | — | — | — | — | — |
| SPEARMAN_female | 180 | 0,01 | 0,84 | — | — | — | — | — | — | — | — |
| SPEARMAN_moniste_dissocie | 180 | 0,09 | 0,21 | — | — | — | — | — | — | — | — |

### 5.2 Déterminants de l'opacité biographique (`[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`)
| dimension | group | n | neg_conf_n | neg_conf_pct | school_known_pct |
|---|---|---|---|---|---|
| ownership_regime | eep_public | 40 | 6 | 15,0 | 85,0 |
| ownership_regime | foreign_subsidiary | 54 | 15 | 27,8 | 72,2 |
| ownership_regime | listed_private | 66 | 8 | 12,1 | 87,9 |
| ownership_regime | mixed_state_private | 3 | 2 | 66,7 | 33,3 |
| ownership_regime | mutual_or_cooperative | 4 | 2 | 50,0 | 50,0 |
| ownership_regime | unlisted_family | 60 | 25 | 41,7 | 56,7 |

### 5.3 Concentration scolaire (indice HHI 0–10 000 et parts Top 3 / Top 5 / Top 10)
| segment | n_known_school | n_distinct_schools | hhi_0_10000 | top3_share_pct | top5_share_pct | top10_share_pct | top5_schools |
|---|---|---|---|---|---|---|---|
| CEO_Top25_2026 | 25 | 21 | 720,0 | 28,0 | 36,0 | 56,0 | CentraleSupélec:5;Autodidacte:1;Faculté de Médecine et de Pharmacie de Casablanca:1;École Spéciale d'Architecture:1;ENSTA Paris:1 |
| CEO_MASI_2026 | 71 | 52 | 272,0 | 18,3 | 25,4 | 39,4 | CentraleSupélec:5;EMI Rabat:5;ESCP Business School:3;HEC Paris:3;ESTP Paris:2 |
| CEO_EEP_2026 | 34 | 23 | 761,0 | 35,3 | 47,1 | 61,8 | EMI Rabat:7;EHTP Casablanca:3;École Polytechnique:2;CentraleSupélec:2;ISCAE:2 |
| CEO_Foreign_2026 | 39 | 30 | 414,0 | 20,5 | 30,8 | 48,7 | ESCP Business School:4;ESTP Paris:2;INSA Lyon:2;ENSMR (ex-ENIM):2;CentraleSupélec:2 |
| CEO_Family_2026 | 35 | 29 | 433,0 | 22,9 | 31,4 | 45,7 | Autodidacte:4;EPFL:2;Université Paris-Sorbonne:2;Télécom Paris (ex-ENST Paris):2;ESIC ESSICA Bordeaux:1 |
| COMEX_N1_2026 | 119 | 74 | 278,0 | 21,0 | 27,7 | 39,5 | EMI Rabat:12;ISCAE:8;EHTP Casablanca:5;INSEA Rabat:4;Université Hassan II de Casablanca:4 |
| Panel_2000_2007 | 79 | 39 | 598,0 | 34,2 | 46,8 | 62,0 | École Polytechnique:12;École des Ponts ParisTech:8;Mines Paris:7;CentraleSupélec:6;ESTP Paris:4 |
| Panel_2021_2026 | 64 | 32 | 737,0 | 39,1 | 48,4 | 65,6 | EMI Rabat:11;CentraleSupélec:10;EHTP Casablanca:4;Université Paris-Dauphine:3;Télécom Paris (ex-ENST Paris):3 |

### 5.4 Femmes CEO en 2026 (tous régimes, `20` mandats)
| company_id | ownership_regime | is_masi_2026 | full_name | accession_mode | primary_school_name | dominant_function_pre_ceo |
|---|---|---|---|---|---|---|
| balima | listed_private | true | Jacqueline Mathias | family_heir |  | general_management |
| label_vie | listed_private | true | Naoual Ben Amar | internal_promotion | EMI Rabat | commercial_marketing |
| sothema | listed_private | true | Lamia Tazi | family_heir | Université de Liège | general_management |
| bcp | mixed_state_private | true | Naziha Belkeziz | internal_promotion | Université Hassan II de Casablanca | finance_audit |
| atlantic_re | eep_public | false | Ouafae Mriouah | internal_promotion | EMI Rabat | finance_audit |
| fonds_mohammed_vi | eep_public | false | Nezha Hayat | state_appointment | ESSEC Business School | finance_audit |
| marchica_med | eep_public | false | Loubna Boutaleb | state_appointment | EMI Rabat | operations_engineering |
| onhym | eep_public | false | Amina Benkhadra | state_appointment | École des Mines de Nancy | public_administration |
| srm_rabat_sale_kenitra | eep_public | false | Fatima Guennouni | state_appointment | EMI Rabat | operations_engineering |
| srm_tanger_tetouan_al_hoceima | eep_public | false | Bouchra Drissi Kamili | state_appointment |  | public_administration |
| aircelle_maroc | foreign_subsidiary | false | Wassima El Moutaouakil | internal_promotion | ENSAM Meknès | operations_engineering |
| safran_aircraft_engine_services_morocco | foreign_subsidiary | false | Zahira Bouaouda | internal_promotion | ISCAE | finance_audit |
| smt_tabacs | foreign_subsidiary | false | Alina Vicovan | foreign_parent_transfer | Open University Business School | general_management |
| toyota_du_maroc | foreign_subsidiary | false | Salma Moukbil | internal_promotion | Université Al Akhawayn (AUI) | commercial_marketing |
| akwa_group | unlisted_family | false | Soukayna Akhannouch | family_heir |  | unknown |
| al_mada | unlisted_family | false | Noufissa Kessar | internal_promotion | EPFL | finance_audit |
| diana_holding | unlisted_family | false | Rita Maria Zniber | family_heir | Autodidacte | general_management |
| laboratoires_bottu | unlisted_family | false | Lamia Berrada | family_heir | Université Paris Descartes | general_management |
| safari_group | unlisted_family | false | Saïda Karim Lamrani | family_heir |  | general_management |
| smeia | unlisted_family | false | Saïda Karim Lamrani | family_heir |  | general_management |

### 5.5 Architecture de gouvernance (entreprises actives 2026) et signaux `signals.jsonl`
| dimension | key | count | pct_of_active_masi |
|---|---|---|---|
| signals_by_year | 2020 | 2 | — |
| signals_by_year | 2021 | 2 | — |
| signals_by_year | 2022 | 4 | — |
| signals_by_year | 2023 | 5 | — |
| signals_by_year | 2024 | 12 | — |
| signals_by_year | 2025 | 37 | — |
| signals_by_year | 2026 | 102 | — |

---

*Prochaine étape suggérée : arbitrage conjoint sur les résultats de ce rapport pour sélectionner les 5 à 7 figures finales du working paper et lancer la rédaction académique (Task Packet 6).*
