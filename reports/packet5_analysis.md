# Analyse quantitative, tests économétriques et réseaux — Task Packet 5 (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Source :** commit `72a2bab` (données validées, 0 erreur)  
**Reproductibilité :** `python scripts/analysis/run_all.py` → exporte 21 tableaux CSV dans `reports/tables/` et génère intégralement ce rapport. *(Aucune figure finale produite dans ce packet.)*

---

## Synthèse critique : robuste, fragile et inattendu

### A. Résultats statistiquement robustes (confirmés sur contrôles de sensibilité)
- **L'actionnariat domine le secteur en 2026** : sur `5` des `9` variables testées (4 régimes principaux, `n = 222` mandats), `ownership_regime` affiche un pseudo-R² de McFadden supérieur à `sector` regroupé. Variables où l'actionnariat l'emporte nettement : nomination publique (`R² = 0,84` vs `0,27`, `p LR = <0,001`), fondateur/héritier (`R² = 0,33` vs `0,11`, `p LR = <0,001`), passage public (`p LR = <0,001`), carrière internationale (`p LR = <0,001`) et Grande École marocaine (`p LR = <0,001`). À l'inverse, `sector` domine nettement pour `ops/ingénierie` (`p LR(sect.|act.) = <0,001`).
- **Percée des Grandes Écoles marocaines** — panel complet (`CA p = <0,001`, `OR/décennie = 1,69`, `p cluster = 0,003`) vs périmètre constant pré-2008 (`CA p = 0,003`, `OR/décennie = 1,50`, `p cluster = 0,027`).
- **Hausse du passage conseil / IB chez les CEO** — panel complet (`CA p = 0,024`, `OR/décennie = 1,49`, `p cluster = 0,002`) vs périmètre constant pré-2008 (`CA p = 0,049`, `OR/décennie = 1,49`, `p cluster = 0,005`).
- **La longévité du mandat dépend fortement du mode d'accession** : test log-rank 4 groupes (`chi2 = 89,92`, `p = <0,001` sur tous mandats datés ; `chi2 = 42,48`, `p = <0,001` sur entrants `>= 2000`).
- **Écarts de survie par régime de propriété (3 régimes)** : `chi2 = 35,80`, `p = <0,001` (tous mandats datés) vs `chi2 = 19,00`, `p = <0,001` (contrôle sans troncature gauche `>= 2000`).
- **Écart Grande École marocaine (CEO vs N-1)** : Top 25 CEO `4,0 %` vs N-1 `30,3 %` — Fisher `p = 0,005` (Spec A appariée), `p = 0,014` (Spec B MASI élargi), `p = 0,008` (Spec C hors `sonasid`/`cosumar`).
- **Exclusion de `legal_hr` au poste de CEO** : Top 25 CEO `0,0 %` vs N-1 `14,5 %` — Fisher `p = 0,048` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,047` (Spec C hors `sonasid`/`cosumar`).
- **Effet multivarié Firth `ma_ge` (Spec A)** : `OR = 0,14`, `p PLRT = 0,008`.

### B. Résultats fragiles, sensibles ou non significatifs
- **Recul des Grandes Écoles françaises** — panel complet (`CA p = 0,012`, `OR/décennie = 0,83`, `p cluster = 0,082`) vs périmètre constant pré-2008 (`CA p = 0,059`, `OR/décennie = 0,88`, `p cluster = 0,277`).
- **Féminisation des nominations CEO** — panel complet (`CA p = <0,001`, `OR/décennie = 2,15`, `p cluster = 0,046`) vs périmètre constant pré-2008 (`CA p = 0,009`, `OR/décennie = 1,76`, `p cluster = 0,178`).
- **Écart Grande École française (CEO vs N-1)** : Top 25 CEO `52,0 %` vs N-1 `31,1 %` — Fisher `p = 0,064` (Spec A appariée), `p = 0,087` (Spec B MASI élargi), `p = 0,032` (Spec C hors `sonasid`/`cosumar`).
- **Paradoxe conseil / IB (N-1 > CEO)** : Top 25 CEO `12,0 %` vs N-1 `32,5 %` — Fisher `p = 0,052` (Spec A appariée), `p = 0,001` (Spec B MASI élargi), `p = 0,080` (Spec C hors `sonasid`/`cosumar`).
- **Sous-représentation des femmes au sommet vs N-1** : Top 25 CEO `8,0 %` vs N-1 `23,3 %` — Fisher `p = 0,113` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,255` (Spec C hors `sonasid`/`cosumar`).

### C. Pistes inattendues de l'exploration libre
- **La majorité des femmes CEO en 2026 dirigent hors du MASI** : **`17 / 21`** femmes CEO (`81,0 %`) sont à la tête d'EEP, de groupes familiaux non cotés ou de filiales étrangères, contre seulement **`4`** dans l'indice MASI (et aucune dans le Top 25 hors 2 cas).
- **L'opacité biographique dépend du régime, pas de la taille** : la corrélation de Spearman entre `log10(CA)` et `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` est non significative (`rho = -0,082`, `p = 0,272`), de même que celle avec `moniste_dissocie` (`rho = 0,091`, `p = 0,225`).
- **Réseau des élites : forte homophilie de circulation, fort ancrage dans quelques incubateurs** : parmi les **`40`** dirigeants multi-mandats, **`63,3 %`** des `49` transitions chronologiques restent dans le même régime de propriété (assortativité `r = 0,310`, modularité `Q = 0,816`), et le graphe projeté des `753` employeurs antérieurs nettoyés présente une modularité `Q = 0,436`.
- **Re-concentration scolaire plutôt que diversification (2000–2026)** : sur le panel, l'indice HHI des écoles passe de `511` (`2000–2007`, dominée par Ponts/X/Mines Paris) à **`718`** (`2021–2026`, polarisée autour d'EMI Rabat et CentraleSupélec).
- **Effet architecture de gouvernance** : sur `232` entreprises actives en 2026, le modèle **`moniste_dissocie`** domine (`99`), devant **`moniste_cumule`** (`80`), tandis que le modèle **`dualiste`** devient résiduel (`15` sociétés actives) après les bascules documentées dans `signals.jsonl` (`170` signaux).

---

## 1. Actionnariat contre secteur en 2026 (`n = 229` mandats / `221` uniques)

*Tableaux complets :* [m1_profiles_by_regime.csv](tables/m1_profiles_by_regime.csv), [m1_ownership_vs_sector_tests.csv](tables/m1_ownership_vs_sector_tests.csv), [m1_eep_substrata.csv](tables/m1_eep_substrata.csv).

### 1.1 Profils des CEO courants par `ownership_regime` (couverture explicite)
| ownership_regime | stratum_type | n_mandates | school_cov_n | school_cov_pct | fr_ge_pct | ma_ge_pct | family_or_founder_pct | state_appointment_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| listed_private | main_test | 66 | 58 | 87,9 | 43,1 | 17,2 | 46,2 | 0,00 | 19,4 | 10,0 | 57,1 | 4,50 |
| eep_public | main_test | 40 | 34 | 85,0 | 38,2 | 41,2 | 0,00 | 92,5 | 90,0 | 17,6 | 45,2 | 15,0 |
| unlisted_family | main_test | 60 | 34 | 56,7 | 50,0 | 11,8 | 63,0 | 0,00 | 20,5 | 11,1 | 70,0 | 10,0 |
| foreign_subsidiary | main_test | 56 | 39 | 69,6 | 48,7 | 10,3 | 2,20 | 2,20 | 35,3 | 20,0 | 97,4 | 8,90 |
| mixed_state_private | small_descriptive | 3 | 1 | 33,3 | 0,00 | 0,00 | 0,00 | 0,00 | 50,0 | 100,0 | 0,00 | 33,3 |
| mutual_or_cooperative | small_descriptive | 4 | 2 | 50,0 | 0,00 | 0,00 | 0,00 | 0,00 | 50,0 | 33,3 | 0,00 | 0,00 |
| ALL | all | 229 | 168 | 73,4 | 44,0 | 19,0 | 31,0 | 18,1 | 39,5 | 14,1 | 66,7 | 9,20 |

### 1.2 Duel `ownership_regime` (4 régimes principaux) vs `sector` regroupé
| label | n_obs | cramer_v_own_corr | cramer_v_sec_corr | mcfadden_r2_own | mcfadden_r2_sec | mcfadden_r2_both | p_lr_own_given_sec | p_lr_sec_given_own | dominant_predictor |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 165 | 0,00 | 0,14 | 0,01 | 0,06 | 0,07 | 0,321 | 0,086 | sector |
| Grande École marocaine | 165 | 0,26 | 0,10 | 0,08 | 0,07 | 0,20 | <0,001 | 0,019 | ownership |
| Fondateur ou héritier familial | 204 | 0,56 | 0,29 | 0,33 | 0,11 | 0,40 | <0,001 | 0,037 | ownership |
| Nomination publique | 204 | 0,93 | 0,45 | 0,84 | 0,27 | 0,91 | <0,001 | 0,131 | ownership |
| Passage secteur public / EEP | 158 | 0,60 | 0,41 | 0,30 | 0,17 | 0,35 | <0,001 | 0,249 | ownership |
| Passage conseil / IB | 145 | 0,00 | 0,15 | 0,02 | 0,11 | 0,14 | 0,366 | 0,145 | sector |
| Carrière internationale | 148 | 0,39 | 0,28 | 0,17 | 0,12 | 0,25 | <0,001 | 0,083 | ownership |
| Femme (genre F) | 222 | 0,04 | 0,09 | 0,03 | 0,10 | 0,14 | 0,126 | 0,086 | sector |
| Fonction ops / ingénierie | 210 | 0,19 | 0,43 | 0,05 | 0,24 | 0,27 | 0,082 | <0,001 | sector |

### 1.3 Hétérogénéité interne des `eep_public` (cotés MASI vs marchands vs agences publiques)
| eep_substratum | n_mandates | entities | school_cov_n | fr_ge_pct | ma_ge_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_n | female_pct | mean_score10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| eep_listed_masi | 2 | cih_bank;marsa_maroc | 2 | 50,0 | 0,00 | 50,0 | 0,00 | 50,0 | 0 | 0,00 | 1,00 |
| eep_unlisted_commercial | 32 | 32 entités | 27 | 37,0 | 44,4 | 93,8 | 19,2 | 50,0 | 5 | 15,6 | 0,91 |
| eep_public_agency | 6 | amdl;amee;cmr;cnss;marchica_med;sonarges | 5 | 40,0 | 40,0 | 83,3 | 16,7 | 20,0 | 1 | 16,7 | 0,93 |
| ALL_EEP | 40 | 40 entités | 34 | 38,2 | 41,2 | 90,0 | 17,6 | 45,2 | 6 | 15,0 | 0,92 |

*Note :* agence publique active actuellement vacante exclue du compte mandats : `agence_bouregreg`.

---

## 2. Dynamique 2000–2026, effet de composition et survie (`n = 381` mandats panel)

*Tableaux complets :* [m2_cohorts_full_vs_constant.csv](tables/m2_cohorts_full_vs_constant.csv), [m2_cohort_trends.csv](tables/m2_cohort_trends.csv), [m2_moroccan_schools_by_regime.csv](tables/m2_moroccan_schools_by_regime.csv), [m2_km_survival_summary.csv](tables/m2_km_survival_summary.csv), [m2_logrank_tests.csv](tables/m2_logrank_tests.csv).

### 2.1 Cohortes de nomination : panel complet vs périmètre constant (`n = 109` entreprises actives dès ≤ 2007)
**Panel complet :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 63 | 81,0 | 7,80 | 56,9 | 3,90 | 1,60 | 3,40 | 13,3 | 31,7 |
| 2000-2007 | 87 | 87,4 | 9,20 | 68,4 | 7,90 | 1,10 | 15,9 | 50,6 | 33,3 |
| 2008-2015 | 85 | 87,1 | 16,2 | 55,4 | 9,50 | 2,40 | 19,0 | 41,0 | 30,1 |
| 2016-2020 | 58 | 81,0 | 23,4 | 42,6 | 19,1 | 8,60 | 17,0 | 50,0 | 15,5 |
| 2021-2026 | 85 | 75,3 | 29,7 | 45,3 | 15,6 | 10,6 | 20,0 | 46,4 | 36,9 |

**Périmètre constant pré-2008 (hors SRM 2024–2025 et créations/IPO post-2007) :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 63 | 81,0 | 7,80 | 56,9 | 3,90 | 1,60 | 3,40 | 13,3 | 31,7 |
| 2000-2007 | 87 | 87,4 | 9,20 | 68,4 | 7,90 | 1,10 | 15,9 | 50,6 | 33,3 |
| 2008-2015 | 60 | 85,0 | 17,6 | 51,0 | 9,80 | 1,70 | 18,2 | 38,3 | 28,3 |
| 2016-2020 | 40 | 80,0 | 18,8 | 46,9 | 21,9 | 7,50 | 12,9 | 45,0 | 12,5 |
| 2021-2026 | 60 | 76,7 | 26,1 | 47,8 | 19,6 | 8,30 | 19,2 | 54,2 | 22,0 |

### 2.2 Tests de tendance (Cochran-Armitage + logit continu par décennie, SE clusterisées)
| scope | variable | label | n_obs | ca_z | ca_p | logit_or_per_decade | logit_p_cluster |
|---|---|---|---|---|---|---|---|
| full_panel | ma_ge_known | Grande École marocaine | 312 | 3,81 | <0,001 | 1,69 | 0,003 |
| full_panel | fr_ge_known | Grande École française | 312 | -2,53 | 0,012 | 0,83 | 0,082 |
| full_panel | intl_known | Diplôme international | 312 | 2,57 | 0,010 | 1,75 | 0,006 |
| full_panel | female_f | Femme (genre F) | 378 | 3,34 | <0,001 | 2,15 | 0,046 |
| full_panel | cons_known | Passage conseil / IB | 336 | 2,26 | 0,024 | 1,49 | 0,002 |
| full_panel | is_salaried_acc | Accession manager salarié | 372 | 2,96 | 0,003 | 1,38 | 0,001 |
| full_panel | is_state_acc | Accession nomination publique | 372 | -0,14 | 0,886 | 1,02 | 0,827 |
| full_panel | is_fam_acc | Accession fondateur/héritier | 372 | -5,61 | <0,001 | 0,40 | <0,001 |
| constant_perimeter_pre2008 | ma_ge_known | Grande École marocaine | 256 | 2,94 | 0,003 | 1,50 | 0,027 |
| constant_perimeter_pre2008 | fr_ge_known | Grande École française | 256 | -1,89 | 0,059 | 0,88 | 0,277 |
| constant_perimeter_pre2008 | intl_known | Diplôme international | 256 | 3,03 | 0,002 | 1,91 | 0,004 |
| constant_perimeter_pre2008 | female_f | Femme (genre F) | 310 | 2,60 | 0,009 | 1,76 | 0,178 |
| constant_perimeter_pre2008 | cons_known | Passage conseil / IB | 278 | 1,96 | 0,049 | 1,49 | 0,005 |
| constant_perimeter_pre2008 | is_salaried_acc | Accession manager salarié | 306 | 3,50 | <0,001 | 1,49 | <0,001 |
| constant_perimeter_pre2008 | is_state_acc | Accession nomination publique | 306 | -2,09 | 0,036 | 0,87 | 0,126 |
| constant_perimeter_pre2008 | is_fam_acc | Accession fondateur/héritier | 306 | -5,15 | <0,001 | 0,38 | <0,001 |

### 2.3 Percée des Grandes Écoles marocaines ventilée par régime
| segment | cohort | n_mandates | school_cov_n | ma_ge_n | ma_ge_pct | fr_ge_n | fr_ge_pct |
|---|---|---|---|---|---|---|---|
| eep_public | <2000 | 17 | 13 | 1 | 7,70 | 7 | 53,8 |
| eep_public | 2000-2007 | 32 | 30 | 4 | 13,3 | 20 | 66,7 |
| eep_public | 2008-2015 | 30 | 27 | 9 | 33,3 | 11 | 40,7 |
| eep_public | 2016-2020 | 12 | 9 | 4 | 44,4 | 3 | 33,3 |
| eep_public | 2021-2026 | 33 | 28 | 10 | 35,7 | 14 | 50,0 |
| eep_public | TREND_CA | 107 | 107 | 28 | 2,50 | 0 | 0,01 |
| listed_private_masi | <2000 | 35 | 29 | 3 | 10,3 | 13 | 44,8 |
| listed_private_masi | 2000-2007 | 27 | 23 | 2 | 8,70 | 18 | 78,3 |
| listed_private_masi | 2008-2015 | 27 | 22 | 3 | 13,6 | 10 | 45,5 |
| listed_private_masi | 2016-2020 | 30 | 24 | 3 | 12,5 | 13 | 54,2 |
| listed_private_masi | 2021-2026 | 33 | 23 | 9 | 39,1 | 10 | 43,5 |
| listed_private_masi | TREND_CA | 121 | 121 | 20 | 2,50 | 0 | 0,01 |
| top25_masi | <2000 | 14 | 14 | 0 | 0,00 | 10 | 71,4 |
| top25_masi | 2000-2007 | 20 | 15 | 0 | 0,00 | 12 | 80,0 |
| top25_masi | 2008-2015 | 17 | 16 | 1 | 6,20 | 10 | 62,5 |
| top25_masi | 2016-2020 | 18 | 17 | 3 | 17,6 | 8 | 47,1 |
| top25_masi | 2021-2026 | 17 | 16 | 2 | 12,5 | 6 | 37,5 |
| top25_masi | TREND_CA | 78 | 78 | 6 | 1,99 | 0 | 0,05 |
| foreign_subsidiary | <2000 | 8 | 6 | 0 | 0,00 | 6 | 100,0 |
| foreign_subsidiary | 2000-2007 | 15 | 13 | 0 | 0,00 | 8 | 61,5 |
| foreign_subsidiary | 2008-2015 | 20 | 18 | 0 | 0,00 | 14 | 77,8 |
| foreign_subsidiary | 2016-2020 | 13 | 11 | 2 | 18,2 | 3 | 27,3 |
| foreign_subsidiary | 2021-2026 | 17 | 12 | 0 | 0,00 | 5 | 41,7 |
| foreign_subsidiary | TREND_CA | 60 | 60 | 2 | 0,96 | 0 | 0,34 |

### 2.4 Durées de mandat : Kaplan-Meier (censure à droite au `2026-12-30`) et sensibilité entrants ≥ 2000
| sample | factor | group | n | events_ended | censored_2026 | median_years | median_ci_lo | median_ci_hi | surv_5y_pct | surv_10y_pct | rmst_15y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_dated_panel | overall | ALL | 378 | 256 | 122 | 7,09 | 6,43 | 9,54 | 62,2 | 42,5 | 8,50 |
| all_dated_panel | ownership_regime | eep_public | 124 | 84 | 40 | 6,61 | 5,94 | 7,86 | 63,7 | 36,3 | 8,04 |
| all_dated_panel | ownership_regime | foreign_subsidiary | 73 | 60 | 13 | 4,48 | 3,27 | 5,54 | 40,0 | 26,4 | 6,22 |
| all_dated_panel | ownership_regime | listed_private | 171 | 105 | 66 | 11,7 | 8,41 | 16,5 | 70,2 | 54,3 | 9,83 |
| all_dated_panel | ownership_regime | mixed_state_private | 9 | 7 | 2 | 6,01 | 3,92 | 7,25 | 57,1 | 14,3 | 6,07 |
| all_dated_panel | accession_group | founder_or_family_heir | 48 | 18 | 30 | 37,3 | 33,0 | 61,9 | 93,6 | 88,7 | 13,8 |
| all_dated_panel | accession_group | salaried_manager | 154 | 109 | 45 | 6,43 | 4,82 | 8,71 | 56,1 | 36,0 | 7,77 |
| all_dated_panel | accession_group | state_appointment | 113 | 75 | 38 | 7,00 | 6,21 | 9,66 | 65,8 | 37,9 | 8,26 |
| all_dated_panel | accession_group | foreign_parent_transfer | 57 | 50 | 7 | 4,48 | 3,12 | 5,08 | 39,1 | 19,0 | 5,35 |
| entrants_2000_plus | overall | ALL | 315 | 210 | 105 | 6,33 | 5,00 | 7,07 | 56,2 | 34,1 | 7,55 |
| entrants_2000_plus | ownership_regime | eep_public | 107 | 67 | 40 | 6,63 | 5,05 | 9,66 | 61,0 | 36,5 | 8,00 |
| entrants_2000_plus | ownership_regime | foreign_subsidiary | 65 | 52 | 13 | 3,75 | 3,00 | 4,66 | 33,2 | 19,1 | 5,42 |
| entrants_2000_plus | ownership_regime | listed_private | 133 | 84 | 49 | 7,09 | 5,50 | 10,0 | 63,0 | 40,4 | 8,30 |
| entrants_2000_plus | ownership_regime | mixed_state_private | 9 | 7 | 2 | 6,01 | 3,92 | 7,25 | 57,1 | 14,3 | 6,07 |
| entrants_2000_plus | accession_group | founder_or_family_heir | 20 | 6 | 14 | — | 10,0 | — | 83,9 | 67,8 | 11,9 |
| entrants_2000_plus | accession_group | salaried_manager | 146 | 101 | 45 | 6,33 | 4,78 | 8,29 | 55,7 | 34,0 | 7,56 |
| entrants_2000_plus | accession_group | state_appointment | 94 | 56 | 38 | 7,00 | 5,08 | 9,97 | 63,4 | 38,1 | 8,22 |
| entrants_2000_plus | accession_group | foreign_parent_transfer | 52 | 46 | 6 | 3,75 | 3,00 | 4,75 | 32,6 | 12,2 | 4,61 |

**Tests log-rank Mantel-Haenszel :**
| sample | factor | comparison | n | chi2 | dof | p_value |
|---|---|---|---|---|---|---|
| all_dated_panel | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 368 | 35,8 | 2 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs eep_public | 295 | 14,6 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs foreign_subsidiary | 244 | 30,5 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | eep_public vs foreign_subsidiary | 197 | 3,79 | 1 | 0,051 |
| all_dated_panel | accession_group_4way | 4 grouped accession modes | 372 | 89,9 | 3 | <0,001 |
| entrants_2000_plus | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 305 | 19,0 | 2 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs eep_public | 240 | 0,10 | 1 | 0,751 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs foreign_subsidiary | 198 | 16,6 | 1 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | eep_public vs foreign_subsidiary | 172 | 12,2 | 1 | <0,001 |
| entrants_2000_plus | accession_group_4way | 4 grouped accession modes | 312 | 42,5 | 3 | <0,001 |

---

## 3. Le passage de la dernière marche (`COMEX_N1` vs `CEO`)

*Tableaux complets :* [m3_n1_vs_ceo_bivariate.csv](tables/m3_n1_vs_ceo_bivariate.csv), [m3_firth_and_lpm_models.csv](tables/m3_firth_and_lpm_models.csv), [m3_gender_functional_ceiling.csv](tables/m3_gender_functional_ceiling.csv), [m3_consulting_paradox.csv](tables/m3_consulting_paradox.csv).

### 3.1 Comparaison bivariée et tests exacts de Fisher (3 spécifications)
**Spec A — Top 25 MASI apparié (`25` CEO vs `159` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 25 | 52,0 | 37 | 119 | 31,1 | 20,9 | 2,40 | 0,064 |
| Grande École marocaine | 1 | 25 | 4,00 | 36 | 119 | 30,3 | -26,3 | 0,10 | 0,005 |
| Diplôme international | 6 | 25 | 24,0 | 14 | 119 | 11,8 | 12,2 | 2,37 | 0,119 |
| Femme (genre F) | 2 | 25 | 8,00 | 37 | 159 | 23,3 | -15,3 | 0,29 | 0,113 |
| Passage conseil / IB | 3 | 25 | 12,0 | 40 | 123 | 32,5 | -20,5 | 0,28 | 0,052 |
| Passage secteur public / EEP | 4 | 25 | 16,0 | 21 | 118 | 17,8 | -1,80 | 0,88 | 1,000 |
| Carrière internationale | 14 | 25 | 56,0 | 63 | 122 | 51,6 | 4,40 | 1,19 | 0,827 |
| Fonction legal_hr | 0 | 25 | 0,00 | 23 | 159 | 14,5 | -14,5 | 0,00 | 0,048 |
| Fonction finance_audit | 8 | 25 | 32,0 | 32 | 159 | 20,1 | 11,9 | 1,87 | 0,196 |
| Fonction operations_engineering | 5 | 25 | 20,0 | 46 | 159 | 28,9 | -8,90 | 0,61 | 0,473 |
| Fonction commercial_marketing | 1 | 25 | 4,00 | 32 | 159 | 20,1 | -16,1 | 0,17 | 0,053 |
| Fonction general_management | 4 | 25 | 16,0 | 14 | 159 | 8,80 | 7,20 | 1,97 | 0,276 |

**Spec C — Robustesse hors `sonasid` et `cosumar` (`23` CEO vs `141` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 23 | 56,5 | 37 | 116 | 31,9 | 24,6 | 2,78 | 0,032 |
| Grande École marocaine | 1 | 23 | 4,30 | 35 | 116 | 30,2 | -25,8 | 0,11 | 0,008 |
| Diplôme international | 6 | 23 | 26,1 | 13 | 116 | 11,2 | 14,9 | 2,80 | 0,090 |
| Femme (genre F) | 2 | 23 | 8,70 | 30 | 141 | 21,3 | -12,6 | 0,35 | 0,255 |
| Passage conseil / IB | 3 | 23 | 13,0 | 40 | 120 | 33,3 | -20,3 | 0,30 | 0,080 |
| Passage secteur public / EEP | 4 | 23 | 17,4 | 21 | 115 | 18,3 | -0,90 | 0,94 | 1,000 |
| Carrière internationale | 12 | 23 | 52,2 | 61 | 118 | 51,7 | 0,50 | 1,02 | 1,000 |
| Fonction legal_hr | 0 | 23 | 0,00 | 21 | 141 | 14,9 | -14,9 | 0,00 | 0,047 |
| Fonction finance_audit | 8 | 23 | 34,8 | 30 | 141 | 21,3 | 13,5 | 1,97 | 0,183 |
| Fonction operations_engineering | 3 | 23 | 13,0 | 38 | 141 | 27,0 | -13,9 | 0,41 | 0,198 |
| Fonction commercial_marketing | 1 | 23 | 4,30 | 30 | 141 | 21,3 | -16,9 | 0,17 | 0,081 |
| Fonction general_management | 4 | 23 | 17,4 | 14 | 141 | 9,90 | 7,50 | 1,91 | 0,286 |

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
| firth_logit_full | 184 | 25 | True | intercept | -1,98 | 0,14 | 0,07 | 0,25 | — | PLRT |
| firth_logit_full | 184 | 25 | True | female_f | -0,57 | 0,56 | 0,14 | 2,24 | 0,193 | PLRT |
| firth_logit_full | 184 | 25 | True | fr_ge_obs | 1,10 | 2,99 | 1,26 | 7,08 | 0,006 | PLRT |
| firth_logit_full | 184 | 25 | True | legal_hr_obs | -1,75 | 0,17 | 0,01 | 3,01 | 0,090 | PLRT |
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
| legal_hr | 23 | 12 | 52,2 | 32,4 | 0 | 0,00 | 1 | 0,50 | 0 |
| strategy_consulting | 12 | 4 | 33,3 | 10,8 | 3 | 3,70 | 6 | 2,80 | 0 |
| commercial_marketing | 32 | 8 | 25,0 | 21,6 | 4 | 4,90 | 9 | 4,20 | 1 |
| operations_engineering | 46 | 8 | 17,4 | 21,6 | 15 | 18,5 | 35 | 16,2 | 0 |
| finance_audit | 32 | 4 | 12,5 | 10,8 | 15 | 18,5 | 35 | 16,2 | 3 |
| general_management | 14 | 1 | 7,10 | 2,70 | 25 | 30,9 | 92 | 42,6 | 3 |
| PIPELINE_COUNTERFACTUAL | 159 | 37 | 23,3 | 12,3 | 81 | 4,90 | 216 | 82,5 | 7 |

*Contrefactuel de tri fonctionnel :* en appliquant les taux actuels de féminisation N-1 de chaque fonction à la structure historique des fonctions pré-CEO au MASI (`2000–2026`), la part attendue de femmes CEO serait de **`12,3 %`** (contre **`23,3 %`** au N-1 et **`4,9 %`** observé chez les CEO MASI 2026). Le tri fonctionnel n'explique donc qu'une partie de l'écart ; le reste relève d'un filtre vertical supplémentaire.

### 3.4 Mécanisme (b) : paradoxe du conseil / banque d'affaires (`N-1` vs `CEO`)
| dimension | stratum | n1_k | n1_n | n1_pct | ceo_k | ceo_n | ceo_pct |
|---|---|---|---|---|---|---|---|
| by_function | legal_hr | 5 | 20 | 25,0 | 0 | 0 | — |
| by_function | strategy_consulting | 5 | 9 | 55,6 | 2 | 3 | 66,7 |
| by_function | commercial_marketing | 7 | 25 | 28,0 | 0 | 4 | 0,00 |
| by_function | operations_engineering | 1 | 28 | 3,60 | 0 | 15 | 0,00 |
| by_function | finance_audit | 14 | 27 | 51,9 | 5 | 14 | 35,7 |
| by_function | general_management | 8 | 14 | 57,1 | 0 | 19 | 0,00 |
| by_start_cohort | <2015 | 7 | 14 | 50,0 | 11 | 100 | 11,0 |
| by_start_cohort | 2015-2020 | 9 | 27 | 33,3 | 11 | 41 | 26,8 |
| by_start_cohort | 2021-2026 | 20 | 43 | 46,5 | 8 | 41 | 19,5 |
| by_start_cohort | date_inconnue | 4 | 39 | 10,3 | 0 | 0 | — |
| birth_year_summary | COMEX_N1 | 8 | 15 | 1971,1 | 6 | 159 | 1973,4 |
| birth_year_summary | CEO_Top25 | 1 | 11 | 1961,5 | 10 | 25 | 1968,0 |
| birth_year_summary | CEO_MASI | 2 | 20 | 1963,0 | 18 | 81 | 1965,5 |

---

## 4. Réseaux, incubateurs et circulation des élites (`networkx`)

*Tableaux complets :* [m4_revolving_door_centralities.csv](tables/m4_revolving_door_centralities.csv), [m4_regime_transition_matrix.csv](tables/m4_regime_transition_matrix.csv), [m4_incubator_network.csv](tables/m4_incubator_network.csv), [m4_communities.csv](tables/m4_communities.csv).

- **Graphe de circulation inter-entreprises (2000–2026)** : `40` dirigeants multi-mandats | `58` entreprises, `52` arêtes | `18` composantes connexes (composante géante : **`16`** entreprises) | assortativité par régime : **`0,310`** | modularité : **`0,816`** | transitions intra-régime : **`63,3 %`** (`n = 49`).
- **Graphe biparti des incubateurs (`prior_key_employers` nettoyés)** : `441` individus, `753` employeurs distincts | projection (degré ≥ 3) : `61` incubateurs, `108` liens, modularité : **`0,436`**.

### 4.1 Top 12 des entreprises les plus centrales (circulation CEO)
| company_id | ownership_regime | degree | weighted_degree | betweenness | community_id |
|---|---|---|---|---|---|
| lesieur_cristal | foreign_subsidiary | 8 | 8 | 0,04 | 1 |
| managem | listed_private | 5 | 8 | 0,01 | 1 |
| smi | listed_private | 5 | 8 | 0,01 | 1 |
| ocp_group | eep_public | 5 | 5 | 0,03 | 1 |
| cnia_saada | listed_private | 3 | 4 | 0,00 | 2 |
| sanlam_maroc | foreign_subsidiary | 3 | 4 | 0,00 | 2 |
| holcim_maroc | foreign_subsidiary | 1 | 4 | 0,00 | 14 |
| lafarge_ciments | foreign_subsidiary | 1 | 4 | 0,00 | 14 |
| ona | listed_private | 4 | 4 | 0,00 | 1 |
| one | eep_public | 3 | 3 | 0,02 | 3 |
| cosumar | listed_private | 3 | 3 | 0,01 | 1 |
| royal_air_maroc | eep_public | 2 | 2 | 0,02 | 3 |

### 4.2 Matrice de transition entre régimes (dirigeants multi-mandats)
| from_regime | eep_public | foreign_subsidiary | listed_private | mixed_state_private | unlisted_family | total_out | same_regime_pct |
|---|---|---|---|---|---|---|---|
| eep_public | 9 | 1 | 0 | 0 | 0 | 10 | 90,0 |
| foreign_subsidiary | 2 | 9 | 2 | 0 | 0 | 13 | 69,2 |
| listed_private | 3 | 3 | 12 | 0 | 1 | 19 | 63,2 |
| mixed_state_private | 1 | 0 | 0 | 0 | 0 | 1 | 0,00 |
| unlisted_family | 0 | 1 | 4 | 0 | 1 | 6 | 16,7 |

### 4.3 Top 18 des incubateurs nationaux et internationaux (après nettoyage D-25)
| incubator | n_alumni | n_regimes_reached | regime_entropy | dominant_regime | proj_betweenness | community_id |
|---|---|---|---|---|---|---|
| CDG | 23 | 2 | 0,39 | eep_public | 0,10 | 1 |
| OCP | 18 | 5 | 1,44 | listed_private | 0,07 | 5 |
| BMCI | 14 | 4 | 1,09 | eep_public | 0,13 | 4 |
| Ministère des Finances | 13 | 4 | 0,94 | eep_public | 0,12 | 1 |
| ONA | 12 | 4 | 1,26 | listed_private | 0,09 | 3 |
| Attijariwafa Bank | 11 | 5 | 1,29 | listed_private | 0,03 | 4 |
| BNP Paribas | 11 | 4 | 1,12 | listed_private | 0,01 | 4 |
| Procter & Gamble | 10 | 4 | 1,09 | foreign_subsidiary | 0,08 | 1 |
| Crédit du Maroc | 10 | 3 | 0,90 | eep_public | 0,02 | 4 |
| Société Générale | 9 | 2 | 0,53 | listed_private | 0,05 | 5 |
| Bank of Africa | 9 | 4 | 1,22 | listed_private | 0,04 | 4 |
| BCP | 8 | 4 | 1,25 | mixed_state_private | 0,00 | 1 |
| Ministère de l'Intérieur | 8 | 1 | 0,00 | eep_public | 0,01 | 2 |
| Royal Air Maroc | 7 | 3 | 0,96 | eep_public | 0,01 | 1 |
| LafargeHolcim | 7 | 4 | 1,28 | foreign_subsidiary | 0,00 | 2 |
| ODEP (ex-Marsa Maroc) | 6 | 2 | 0,45 | eep_public | 0,01 | 2 |
| Akwa Group | 6 | 2 | 0,45 | listed_private | 0,00 | 5 |
| SNI / Al Mada | 5 | 3 | 0,95 | listed_private | 0,03 | 3 |

### 4.4 Communautés détectées (modularité gloutonne)
| network | community_id | n_nodes | dominant_regime | regime_mix | sample_nodes |
|---|---|---|---|---|---|
| revolving_door_ceo | 1 | 10 | listed_private | listed_private:5;eep_public:3;foreign_subsidiary:2 | centrale_danone;cih_bank;cosumar;credit_agricole_du_maroc;lesieur_cristal;managem;ocp_group;ona;smi;wafa_assurance |
| revolving_door_ceo | 2 | 5 | foreign_subsidiary | foreign_subsidiary:2;eep_public:1;unlisted_family:1;listed_private:1 | allianz_maroc;cnia_saada;cnss;saham_group;sanlam_maroc |
| revolving_door_ceo | 3 | 4 | eep_public | eep_public:4 | one;onee;onep;royal_air_maroc |
| revolving_door_ceo | 4 | 4 | eep_public | eep_public:3;foreign_subsidiary:1 | barid_al_maghrib;cdg_group;masen;totalenergies_marketing_maroc |
| revolving_door_ceo | 5 | 3 | eep_public | eep_public:1;foreign_subsidiary:1;mixed_state_private:1 | bcp;fonds_mohammed_vi;maroc_telecom |
| revolving_door_ceo | 6 | 3 | listed_private | listed_private:2;unlisted_family:1 | atlantasanad;holmarcom;les_eaux_minerales_d_oulmes |
| revolving_door_ceo | 7 | 3 | eep_public | eep_public:3 | agence_bouregreg;al_omrane;marchica_med |
| revolving_door_ceo | 8 | 2 | listed_private | listed_private:2 | attijariwafa_bank;bcm |
| revolving_door_ceo | 9 | 2 | listed_private | listed_private:2 | fenie_brossette;zellidja |
| revolving_door_ceo | 10 | 2 | listed_private | listed_private:2 | auto_nejma;vicenne |
| revolving_door_ceo | 11 | 2 | foreign_subsidiary | foreign_subsidiary:1;listed_private:1 | maghrebail;risma |
| revolving_door_ceo | 12 | 2 | foreign_subsidiary | foreign_subsidiary:2 | branoma;sbm |
| revolving_door_ceo | 13 | 2 | foreign_subsidiary | foreign_subsidiary:1;unlisted_family:1 | longometal_afrique;sonasid |
| revolving_door_ceo | 14 | 2 | foreign_subsidiary | foreign_subsidiary:2 | holcim_maroc;lafarge_ciments |
| revolving_door_ceo | 15 | 2 | eep_public | eep_public:2 | marsa_maroc;odep |
| revolving_door_ceo | 16 | 2 | listed_private | listed_private:1;unlisted_family:1 | bank_of_africa;o_capital_group |
| revolving_door_ceo | 17 | 2 | unlisted_family | unlisted_family:1;listed_private:1 | sanam_holding;unimer |
| revolving_door_ceo | 18 | 2 | unlisted_family | unlisted_family:2 | safari_group;smeia |
| revolving_door_ceo | 19 | 2 | foreign_subsidiary | foreign_subsidiary:2 | sopriam;stellantis_maroc |
| revolving_door_ceo | 20 | 2 | listed_private | listed_private:1;unlisted_family:1 | best_financiere;label_vie |
| incubator_projection_deg3 | 1 | 12 | eep_public | eep_public:52;listed_private:13;foreign_subsidiary:10;unlisted_family:4;mixed_state_private:4 | CDG;Ministère des Finances;Procter & Gamble;BCP;Royal Air Maroc;CIH Bank;ONMT;CCG;CDG Capital;ANRT |
| incubator_projection_deg3 | 2 | 9 | eep_public | eep_public:25;listed_private:11;foreign_subsidiary:6;unlisted_family:4;mixed_state_private:2 | Ministère de l'Intérieur;LafargeHolcim;ODEP (ex-Marsa Maroc);Ministère de l'Équipement;Arthur Andersen;CFG Bank / Group;FinanceCom;Ministère de l'Équipement et du Transport;Saham Group |
| incubator_projection_deg3 | 3 | 8 | listed_private | listed_private:21;eep_public:11;foreign_subsidiary:7;unlisted_family:2 | ONA;SNI / Al Mada;PwC;Ministère du Commerce et de l'Industrie;Bourse de Casablanca;Cosumar;Wafasalaf;SOMED |
| incubator_projection_deg3 | 4 | 7 | listed_private | listed_private:30;eep_public:22;foreign_subsidiary:5;mixed_state_private:3;unlisted_family:3 | BMCI;BNP Paribas;Attijariwafa Bank;Crédit du Maroc;Bank of Africa;BMCE Capital;APSF |
| incubator_projection_deg3 | 5 | 7 | listed_private | listed_private:23;eep_public:17;mixed_state_private:3;unlisted_family:3;foreign_subsidiary:2 | OCP;Société Générale;Akwa Group;Société Générale Maroc;ONE (ex-ONEE);CDER;Gouvernement du Maroc |
| incubator_projection_deg3 | 6 | 3 | foreign_subsidiary | foreign_subsidiary:10 | Italcementi;Heidelberg Materials;HeidelbergCement |
| incubator_projection_deg3 | 7 | 3 | foreign_subsidiary | foreign_subsidiary:9;unlisted_family:1;listed_private:1 | Nestlé;Danone;Alliances |
| incubator_projection_deg3 | 8 | 2 | listed_private | listed_private:6;mixed_state_private:1;mutual_or_cooperative:1 | EY;REIM Partners |
| incubator_projection_deg3 | 9 | 1 | unlisted_family | unlisted_family:1;eep_public:1;foreign_subsidiary:1 | SAMIR |
| incubator_projection_deg3 | 10 | 1 | listed_private | listed_private:3 | Hikma |
| incubator_projection_deg3 | 11 | 1 | listed_private | listed_private:2;foreign_subsidiary:1 | Groupe Premium |
| incubator_projection_deg3 | 12 | 1 | listed_private | listed_private:3 | BCM (ex-Attijariwafa) |
| incubator_projection_deg3 | 13 | 1 | listed_private | listed_private:3 | Crédit Agricole |
| incubator_projection_deg3 | 14 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | Redal |
| incubator_projection_deg3 | 15 | 1 | foreign_subsidiary | foreign_subsidiary:4 | Groupe Castel |
| incubator_projection_deg3 | 16 | 1 | listed_private | listed_private:3 | Ynna Holding |
| incubator_projection_deg3 | 17 | 1 | foreign_subsidiary | foreign_subsidiary:3 | Suez |
| incubator_projection_deg3 | 18 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | TotalEnergies |

---

## 5. Exploration libre

*Tableaux complets :* [m5_size_effects.csv](tables/m5_size_effects.csv), [m5_opacity_determinants.csv](tables/m5_opacity_determinants.csv), [m5_women_ceos_all_regimes.csv](tables/m5_women_ceos_all_regimes.csv), [m5_school_concentration.csv](tables/m5_school_concentration.csv), [m5_governance_architecture.csv](tables/m5_governance_architecture.csv).

### 5.1 Effet de la taille (`revenue_mad_millions`, quartiles et corrélations de Spearman)
| quartile | n | rev_min_mad_m | rev_max_mad_m | school_cov_pct | neg_conf_pct | fr_ge_pct | ma_ge_pct | cons_ib_pct | intl_car_pct | female_pct | dissociated_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1_plus_petit | 46 | 0,00 | 1550,0 | 78,3 | 21,7 | 47,2 | 22,2 | 13,2 | 70,0 | 4,30 | 32,6 |
| Q2 | 45 | 1551,0 | 3088,0 | 62,2 | 35,6 | 42,9 | 17,9 | 14,3 | 76,2 | 6,70 | 53,3 |
| Q3 | 45 | 3124,0 | 6190,0 | 68,9 | 31,1 | 35,5 | 22,6 | 16,0 | 64,3 | 11,1 | 53,3 |
| Q4_plus_grand | 45 | 6200,0 | 382000,0 | 82,2 | 17,8 | 56,8 | 5,40 | 9,70 | 71,1 | 6,70 | 48,9 |
| SPEARMAN_fr_ge | 132 | 0,07 | 0,42 | — | — | — | — | — | — | — | — |
| SPEARMAN_ma_ge | 132 | -0,11 | 0,21 | — | — | — | — | — | — | — | — |
| SPEARMAN_consulting_ib | 115 | 0,01 | 0,92 | — | — | — | — | — | — | — | — |
| SPEARMAN_intl_career | 117 | -0,02 | 0,83 | — | — | — | — | — | — | — | — |
| SPEARMAN_opacity_neg_conf | 181 | -0,08 | 0,27 | — | — | — | — | — | — | — | — |
| SPEARMAN_female | 181 | 0,02 | 0,80 | — | — | — | — | — | — | — | — |
| SPEARMAN_moniste_dissocie | 181 | 0,09 | 0,22 | — | — | — | — | — | — | — | — |

### 5.2 Déterminants de l'opacité biographique (`[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`)
| dimension | group | n | neg_conf_n | neg_conf_pct | school_known_pct |
|---|---|---|---|---|---|
| ownership_regime | eep_public | 40 | 6 | 15,0 | 85,0 |
| ownership_regime | foreign_subsidiary | 56 | 17 | 30,4 | 69,6 |
| ownership_regime | listed_private | 66 | 8 | 12,1 | 87,9 |
| ownership_regime | mixed_state_private | 3 | 2 | 66,7 | 33,3 |
| ownership_regime | mutual_or_cooperative | 4 | 2 | 50,0 | 50,0 |
| ownership_regime | unlisted_family | 60 | 25 | 41,7 | 56,7 |

### 5.3 Concentration scolaire (indice HHI 0–10 000 et parts Top 3 / Top 5 / Top 10)
| segment | n_known_school | n_distinct_schools | hhi_0_10000 | top3_share_pct | top5_share_pct | top10_share_pct | top5_schools |
|---|---|---|---|---|---|---|---|
| CEO_Top25_2026 | 24 | 20 | 764,0 | 29,2 | 37,5 | 58,3 | CentraleSupélec (ex-ECP):5;Faculté de Médecine et de Pharmacie de Casablanca:1;École Spéciale d'Architecture:1;ENSTA Paris:1;Paris School of Business:1 |
| CEO_MASI_2026 | 70 | 52 | 273,0 | 18,6 | 25,7 | 40,0 | CentraleSupélec (ex-ECP):5;EMI Rabat:5;ESCP Business School:3;HEC Paris:3;ESTP Paris:2 |
| CEO_EEP_2026 | 34 | 24 | 744,0 | 35,3 | 44,1 | 58,8 | EMI Rabat:7;EHTP Casablanca:3;École Polytechnique:2;ISCAE:2;École Polytechnique de Saint-Pétersbourg:1 |
| CEO_Foreign_2026 | 38 | 34 | 319,0 | 15,8 | 23,7 | 36,8 | ESCP Business School:2;INSA Lyon:2;CentraleSupélec (ex-ECP):2;Université Paris-Dauphine:2;Université de Technologie de Compiègne (UTC):1 |
| CEO_Family_2026 | 33 | 29 | 376,0 | 18,2 | 27,3 | 42,4 | EPFL:2;Autodidacte:2;Université Paris-Sorbonne:2;Télécom Paris (ex-ENST Paris):2;ESIC ESSICA Bordeaux:1 |
| COMEX_N1_2026 | 119 | 76 | 275,0 | 21,0 | 27,7 | 39,5 | EMI Rabat:12;ISCAE:8;EHTP Casablanca:5;INSEA Rabat:4;Université Hassan II de Casablanca:4 |
| Panel_2000_2007 | 74 | 40 | 511,0 | 31,1 | 43,2 | 59,5 | École des Ponts ParisTech:8;École Polytechnique:8;Mines Paris:7;CentraleSupélec (ex-ECP):5;ESTP Paris:4 |
| Panel_2021_2026 | 64 | 35 | 718,0 | 37,5 | 46,9 | 60,9 | EMI Rabat:12;CentraleSupélec (ex-ECP):9;Télécom Paris:3;EHTP Casablanca:3;École Polytechnique:3 |

### 5.4 Femmes CEO en 2026 (tous régimes, `21` mandats)
| company_id | ownership_regime | is_masi_2026 | full_name | accession_mode | primary_school_name | dominant_function_pre_ceo |
|---|---|---|---|---|---|---|
| balima | listed_private | true | Jacqueline Mathias | family_heir |  | general_management |
| label_vie | listed_private | true | Naoual Ben Amar | internal_promotion | EMI Rabat | commercial_marketing |
| sothema | listed_private | true | Lamia Tazi | family_heir | Université de Liège | general_management |
| bcp | mixed_state_private | true | Naziha Belkeziz | internal_promotion | Université Hassan II de Casablanca | finance_audit |
| atlantic_re | eep_public | false | Ouafae Mriouah | internal_promotion | EMI Rabat | finance_audit |
| fonds_mohammed_vi | eep_public | false | Nezha Hayat | state_appointment | ESSEC | finance_audit |
| marchica_med | eep_public | false | Loubna Boutaleb | state_appointment | EMI Rabat | operations_engineering |
| onhym | eep_public | false | Amina Benkhadra | state_appointment | École des Mines de Nancy | public_administration |
| srm_rabat_sale_kenitra | eep_public | false | Fatima Guennouni | state_appointment | EMI Rabat | operations_engineering |
| srm_tanger_tetouan_al_hoceima | eep_public | false | Bouchra Drissi Kamili | state_appointment |  | public_administration |
| aircelle_maroc | foreign_subsidiary | false | Wassima El Moutaouakil | internal_promotion | ENSAM Meknès | operations_engineering |
| bgn_energy_maroc | foreign_subsidiary | false | Olla Saleh Mohammad | foreign_parent_transfer |  | unknown |
| safran_aircraft_engine_services_morocco | foreign_subsidiary | false | Zahira Bouaouda | internal_promotion | ISCAE | finance_audit |
| smt_tabacs | foreign_subsidiary | false | Alina Vicovan | foreign_parent_transfer | Open University Business School | general_management |
| toyota_du_maroc | foreign_subsidiary | false | Salma Moukbil | internal_promotion | Université Al Akhawayn (AUI) | commercial_marketing |
| akwa_group | unlisted_family | false | Soukayna Akhannouch | family_heir |  | unknown |
| al_mada | unlisted_family | false | Noufissa Kessar | internal_promotion | EPFL | finance_audit |
| diana_holding | unlisted_family | false | Rita Maria Zniber | family_heir |  | general_management |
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
| signals_by_year | 2026 | 85 | — |

---

*Prochaine étape suggérée : arbitrage conjoint sur les résultats de ce rapport pour sélectionner les 5 à 7 figures finales du working paper et lancer la rédaction académique (Task Packet 6).*
