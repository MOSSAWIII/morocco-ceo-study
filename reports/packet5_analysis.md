# Analyse quantitative, tests économétriques et réseaux — Task Packet 5 (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Source :** Task Packet 5F (invariants multi-granularités validés + correctifs taille/âge, 0 erreur)  
**Reproductibilité :** `python scripts/analysis/run_all.py` → exporte 25 tableaux CSV dans `reports/tables/` et génère intégralement ce rapport. *(Aucune figure finale produite dans ce packet.)*

---

## Synthèse critique : robuste, fragile et inattendu

### A. Résultats statistiquement robustes (confirmés sur contrôles de sensibilité)
- **L'actionnariat domine le secteur en 2026** : sur `5` des `9` variables testées (4 régimes principaux, `n = 219` mandats), `ownership_regime` affiche un pseudo-R² de McFadden supérieur à `sector` regroupé. Variables où l'actionnariat l'emporte nettement : nomination publique (`R² = 0,84` vs `0,28`, `p LR = <0,001`), fondateur/héritier (`R² = 0,34` vs `0,10`, `p LR = <0,001`), passage public (`p LR = <0,001`), carrière internationale (`p LR = <0,001`) et Grande École marocaine (`p LR = <0,001`). À l'inverse, `sector` domine nettement pour `ops/ingénierie` (`p LR(sect.|act.) = <0,001`).
- **Percée des Grandes Écoles marocaines** — panel complet (`CA p = <0,001`, `OR/décennie = 1,68`, `p cluster = 0,003`) vs périmètre constant pré-2008 (`CA p = 0,003`, `OR/décennie = 1,49`, `p cluster = 0,024`).
- **Hausse du passage conseil / IB chez les CEO** — panel complet (`CA p = 0,015`, `OR/décennie = 1,53`, `p cluster = 0,001`) vs périmètre constant pré-2008 (`CA p = 0,031`, `OR/décennie = 1,53`, `p cluster = 0,002`).
- **La longévité du mandat dépend fortement du mode d'accession** : test log-rank 4 groupes (`chi2 = 87,02`, `p = <0,001` sur tous mandats datés ; `chi2 = 40,77`, `p = <0,001` sur entrants `>= 2000`).
- **Écarts de survie par régime de propriété (3 régimes)** : `chi2 = 36,39`, `p = <0,001` (tous mandats datés) vs `chi2 = 17,85`, `p = <0,001` (contrôle sans troncature gauche `>= 2000`).
- **Écart Grande École marocaine (CEO vs N-1)** : Top 25 CEO `4,0 %` vs N-1 `31,9 %` — Fisher `p = 0,003` (Spec A appariée), `p = 0,003` (Spec B MASI élargi), `p = 0,005` (Spec C hors `sonasid`/`cosumar`).
- **Exclusion de `legal_hr` au poste de CEO** : Top 25 CEO `0,0 %` vs N-1 `14,6 %` — Fisher `p = 0,048` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,046` (Spec C hors `sonasid`/`cosumar`).
- **Effet multivarié Firth `ma_ge` (Spec A)** : `OR = 0,12`, `p PLRT = 0,004`.

### B. Résultats fragiles, sensibles ou non significatifs
- **Recul des Grandes Écoles françaises** — panel complet (`CA p = 0,004`, `OR/décennie = 0,80`, `p cluster = 0,053`) vs périmètre constant pré-2008 (`CA p = 0,022`, `OR/décennie = 0,85`, `p cluster = 0,171`).
- **Féminisation des nominations CEO** — panel complet (`CA p = <0,001`, `OR/décennie = 2,21`, `p cluster = 0,042`) vs périmètre constant pré-2008 (`CA p = 0,009`, `OR/décennie = 1,78`, `p cluster = 0,182`).
- **Écart Grande École française (CEO vs N-1)** : Top 25 CEO `52,0 %` vs N-1 `31,1 %` — Fisher `p = 0,064` (Spec A appariée), `p = 0,084` (Spec B MASI élargi), `p = 0,032` (Spec C hors `sonasid`/`cosumar`).
- **Paradoxe conseil / IB (N-1 > CEO)** : Top 25 CEO `12,0 %` vs N-1 `27,6 %` — Fisher `p = 0,130` (Spec A appariée), `p = 0,007` (Spec B MASI élargi), `p = 0,192` (Spec C hors `sonasid`/`cosumar`).
- **Sous-représentation des femmes au sommet vs N-1** : Top 25 CEO `8,0 %` vs N-1 `23,4 %` — Fisher `p = 0,113` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,255` (Spec C hors `sonasid`/`cosumar`).

### C. Pistes inattendues de l'exploration libre
- **La majorité des femmes CEO en 2026 dirigent hors du MASI** : **`16 / 20`** femmes CEO (`80,0 %`) sont à la tête d'EEP, de groupes familiaux non cotés ou de filiales étrangères, contre seulement **`4`** dans l'indice MASI. Parmi les seuls managers méritocratiques (hors État/famille) : `6/58 vs 2/47` (Fisher `p = 0,292`) ; parmi les `20` femmes, État/famille représente `10/16 vs 2/4` (Fisher `p = 1,000`).
- **Contrôle générationnel (`cohort_grad_proxy`, Spec A à échantillon constant `n = 70`)** : `cohort_grad_dec` (+10 ans plus jeune) affiche `OR = 0,24` (`p PLRT = <0,001`) ; avant → après ajout de l'âge : `ma_ge` `OR = 0,13 → 0,24` (`p = 0,015 → 0,125`), `cons_stint` `OR = 0,22 → 0,46` (`p = 0,010 → 0,172`).
- **Âge à la prise de poste CEO (`2000–2026`, proxy `implied_birth_year`)** : différenciation nette selon le mode d'accession (Kruskal-Wallis `H = 24,56`, `p = <0,001`), corrélation temporelle globale `rho = 0,348` (`p = <0,001`, `n = 198`) ; contrôle **entrants `>= 2000` hors fondateurs/héritiers** : `rho = 0,207` (`p = 0,011`, `n = 148`).
- **L'opacité biographique dépend du régime, pas de la taille** : la corrélation de Spearman entre `log10(CA)` et `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` est non significative (`rho = -0,065`, `p = 0,390`), de même que celle avec `moniste_dissocie` (`rho = 0,124`, `p = 0,101`).
- **Réseau des élites : forte homophilie de circulation, fort ancrage dans quelques incubateurs** : parmi les **`43`** dirigeants multi-mandats, **`61,5 %`** des `52` transitions chronologiques restent dans le même régime de propriété (assortativité `r = 0,297`, modularité `Q = 0,817`), et le graphe projeté des `714` employeurs antérieurs nettoyés présente une modularité `Q = 0,455`.
- **Re-concentration scolaire plutôt que diversification (2000–2026)** : sur le panel, l'indice HHI des écoles passe de `611` (`2000–2007`, dominée par Ponts/X/Mines Paris) à **`737`** (`2021–2026`, polarisée autour d'EMI Rabat et CentraleSupélec).
- **Effet architecture de gouvernance** : sur `231` entreprises actives en 2026, le modèle **`moniste_dissocie`** domine (`98`), devant **`moniste_cumule`** (`80`), tandis que le modèle **`dualiste`** devient résiduel (`15` sociétés actives) après les bascules documentées dans `signals.jsonl` (`191` signaux).

---

## 1. Actionnariat contre secteur en 2026 (`n = 226` mandats / `219` uniques)

*Tableaux complets :* [m1_profiles_by_regime.csv](tables/m1_profiles_by_regime.csv), [m1_ownership_vs_sector_tests.csv](tables/m1_ownership_vs_sector_tests.csv), [m1_eep_substrata.csv](tables/m1_eep_substrata.csv).

### 1.1 Profils des CEO courants par `ownership_regime` (couverture explicite)
| ownership_regime | stratum_type | n_mandates | school_cov_n | school_cov_pct | fr_ge_pct | ma_ge_pct | family_or_founder_pct | state_appointment_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| listed_private | main_test | 66 | 57 | 86,4 | 43,9 | 15,8 | 46,2 | 0,00 | 19,4 | 8,30 | 57,1 | 4,50 |
| eep_public | main_test | 40 | 34 | 85,0 | 38,2 | 41,2 | 0,00 | 92,5 | 90,0 | 17,6 | 45,2 | 15,0 |
| unlisted_family | main_test | 59 | 33 | 55,9 | 51,5 | 12,1 | 64,2 | 0,00 | 21,1 | 11,4 | 69,0 | 10,2 |
| foreign_subsidiary | main_test | 54 | 39 | 72,2 | 46,2 | 10,3 | 2,20 | 2,20 | 30,0 | 16,7 | 94,7 | 7,40 |
| mixed_state_private | small_descriptive | 3 | 1 | 33,3 | 0,00 | 0,00 | 0,00 | 0,00 | 50,0 | 100,0 | 0,00 | 33,3 |
| mutual_or_cooperative | small_descriptive | 4 | 2 | 50,0 | 0,00 | 0,00 | 0,00 | 33,3 | 50,0 | 66,7 | 0,00 | 0,00 |
| ALL | all | 226 | 166 | 73,5 | 44,0 | 18,7 | 31,1 | 18,7 | 39,0 | 13,9 | 65,8 | 8,80 |

### 1.2 Duel `ownership_regime` (4 régimes principaux) vs `sector` regroupé
| label | n_obs | cramer_v_own_corr | cramer_v_sec_corr | mcfadden_r2_own | mcfadden_r2_sec | mcfadden_r2_both | p_lr_own_given_sec | p_lr_sec_given_own | dominant_predictor |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 163 | 0,00 | 0,14 | 0,01 | 0,06 | 0,07 | 0,400 | 0,096 | sector |
| Grande École marocaine | 163 | 0,26 | 0,14 | 0,08 | 0,07 | 0,22 | <0,001 | 0,009 | ownership |
| Fondateur ou héritier familial | 203 | 0,57 | 0,28 | 0,34 | 0,10 | 0,41 | <0,001 | 0,036 | ownership |
| Nomination publique | 203 | 0,93 | 0,45 | 0,84 | 0,28 | 0,91 | <0,001 | 0,131 | ownership |
| Passage secteur public / EEP | 160 | 0,60 | 0,39 | 0,30 | 0,17 | 0,34 | <0,001 | 0,302 | ownership |
| Passage conseil / IB | 147 | 0,00 | 0,19 | 0,02 | 0,14 | 0,17 | 0,362 | 0,067 | sector |
| Carrière internationale | 147 | 0,36 | 0,26 | 0,14 | 0,10 | 0,21 | <0,001 | 0,134 | ownership |
| Femme (genre F) | 219 | 0,06 | 0,10 | 0,03 | 0,10 | 0,15 | 0,076 | 0,068 | sector |
| Fonction ops / ingénierie | 208 | 0,24 | 0,42 | 0,07 | 0,23 | 0,27 | 0,025 | <0,001 | sector |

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
| <2000 | 65 | 78,5 | 7,80 | 58,8 | 3,90 | 1,50 | 1,70 | 14,5 | 30,6 |
| 2000-2007 | 92 | 85,9 | 8,90 | 69,6 | 7,60 | 1,10 | 16,3 | 48,9 | 32,6 |
| 2008-2015 | 88 | 86,4 | 17,1 | 55,3 | 9,20 | 2,30 | 18,8 | 43,0 | 29,1 |
| 2016-2020 | 58 | 82,8 | 22,9 | 41,7 | 20,8 | 8,60 | 17,0 | 50,0 | 15,5 |
| 2021-2026 | 85 | 75,3 | 29,7 | 45,3 | 15,6 | 10,6 | 19,7 | 46,4 | 36,9 |

**Périmètre constant pré-2008 (hors SRM 2024–2025 et créations/IPO post-2007) :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 65 | 78,5 | 7,80 | 58,8 | 3,90 | 1,50 | 1,70 | 14,5 | 30,6 |
| 2000-2007 | 92 | 85,9 | 8,90 | 69,6 | 7,60 | 1,10 | 16,3 | 48,9 | 32,6 |
| 2008-2015 | 66 | 84,8 | 17,9 | 53,6 | 8,90 | 1,50 | 18,3 | 45,5 | 24,2 |
| 2016-2020 | 43 | 81,4 | 20,0 | 45,7 | 22,9 | 7,00 | 14,7 | 48,8 | 11,6 |
| 2021-2026 | 62 | 75,8 | 25,5 | 46,8 | 19,1 | 8,10 | 18,5 | 55,7 | 21,3 |

### 2.2 Tests de tendance (Cochran-Armitage + logit continu par décennie, SE clusterisées)
| scope | variable | label | n_obs | ca_z | ca_p | logit_or_per_decade | logit_p_cluster |
|---|---|---|---|---|---|---|---|
| full_panel | ma_ge_known | Grande École marocaine | 318 | 3,83 | <0,001 | 1,68 | 0,003 |
| full_panel | fr_ge_known | Grande École française | 318 | -2,84 | 0,004 | 0,80 | 0,053 |
| full_panel | intl_known | Diplôme international | 318 | 2,71 | 0,007 | 1,81 | 0,004 |
| full_panel | female_f | Femme (genre F) | 388 | 3,42 | <0,001 | 2,21 | 0,042 |
| full_panel | cons_known | Passage conseil / IB | 343 | 2,43 | 0,015 | 1,53 | 0,001 |
| full_panel | is_salaried_acc | Accession manager salarié | 382 | 2,98 | 0,003 | 1,38 | 0,001 |
| full_panel | is_state_acc | Accession nomination publique | 382 | 0,00 | 0,999 | 1,03 | 0,759 |
| full_panel | is_fam_acc | Accession fondateur/héritier | 382 | -5,73 | <0,001 | 0,40 | <0,001 |
| constant_perimeter_pre2008 | ma_ge_known | Grande École marocaine | 268 | 2,99 | 0,003 | 1,49 | 0,024 |
| constant_perimeter_pre2008 | fr_ge_known | Grande École française | 268 | -2,30 | 0,022 | 0,85 | 0,171 |
| constant_perimeter_pre2008 | intl_known | Diplôme international | 268 | 3,11 | 0,002 | 1,98 | 0,003 |
| constant_perimeter_pre2008 | female_f | Femme (genre F) | 328 | 2,61 | 0,009 | 1,78 | 0,182 |
| constant_perimeter_pre2008 | cons_known | Passage conseil / IB | 293 | 2,16 | 0,031 | 1,53 | 0,002 |
| constant_perimeter_pre2008 | is_salaried_acc | Accession manager salarié | 324 | 3,89 | <0,001 | 1,54 | <0,001 |
| constant_perimeter_pre2008 | is_state_acc | Accession nomination publique | 324 | -2,20 | 0,028 | 0,85 | 0,088 |
| constant_perimeter_pre2008 | is_fam_acc | Accession fondateur/héritier | 324 | -5,41 | <0,001 | 0,37 | <0,001 |

### 2.3 Percée des Grandes Écoles marocaines ventilée par régime
| segment | cohort | n_mandates | school_cov_n | ma_ge_n | ma_ge_pct | fr_ge_n | fr_ge_pct |
|---|---|---|---|---|---|---|---|
| eep_public | <2000 | 17 | 13 | 1 | 7,70 | 7 | 53,8 |
| eep_public | 2000-2007 | 32 | 30 | 4 | 13,3 | 20 | 66,7 |
| eep_public | 2008-2015 | 31 | 27 | 9 | 33,3 | 11 | 40,7 |
| eep_public | 2016-2020 | 12 | 10 | 5 | 50,0 | 3 | 30,0 |
| eep_public | 2021-2026 | 34 | 29 | 11 | 37,9 | 14 | 48,3 |
| eep_public | TREND_CA | 109 | 109 | 30 | 2,76 | 0 | 0,01 |
| listed_private_masi | <2000 | 36 | 28 | 3 | 10,7 | 13 | 46,4 |
| listed_private_masi | 2000-2007 | 28 | 24 | 2 | 8,30 | 19 | 79,2 |
| listed_private_masi | 2008-2015 | 28 | 23 | 4 | 17,4 | 10 | 43,5 |
| listed_private_masi | 2016-2020 | 30 | 24 | 2 | 8,30 | 13 | 54,2 |
| listed_private_masi | 2021-2026 | 32 | 22 | 8 | 36,4 | 10 | 45,5 |
| listed_private_masi | TREND_CA | 121 | 121 | 19 | 2,08 | 0 | 0,04 |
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
| all_dated_panel | overall | ALL | 388 | 265 | 123 | 7,07 | 6,33 | 8,67 | 61,3 | 41,6 | 8,41 |
| all_dated_panel | ownership_regime | eep_public | 126 | 86 | 40 | 6,58 | 5,63 | 7,63 | 62,6 | 35,6 | 7,95 |
| all_dated_panel | ownership_regime | foreign_subsidiary | 78 | 64 | 14 | 4,48 | 3,33 | 5,00 | 38,5 | 26,0 | 6,23 |
| all_dated_panel | ownership_regime | listed_private | 173 | 107 | 66 | 10,9 | 7,71 | 16,2 | 70,1 | 53,8 | 9,78 |
| all_dated_panel | ownership_regime | mixed_state_private | 10 | 8 | 2 | 6,01 | 3,92 | 7,25 | 62,5 | 12,5 | 6,22 |
| all_dated_panel | accession_group | founder_or_family_heir | 50 | 20 | 30 | 36,5 | 33,0 | 61,9 | 91,7 | 84,9 | 13,4 |
| all_dated_panel | accession_group | salaried_manager | 159 | 113 | 46 | 6,01 | 4,70 | 8,25 | 54,3 | 36,0 | 7,72 |
| all_dated_panel | accession_group | state_appointment | 114 | 76 | 38 | 7,00 | 6,28 | 9,66 | 66,1 | 37,4 | 8,25 |
| all_dated_panel | accession_group | foreign_parent_transfer | 59 | 52 | 7 | 4,48 | 3,21 | 5,08 | 39,5 | 18,2 | 5,34 |
| entrants_2000_plus | overall | ALL | 323 | 217 | 106 | 5,92 | 4,95 | 7,00 | 55,3 | 33,7 | 7,50 |
| entrants_2000_plus | ownership_regime | eep_public | 109 | 69 | 40 | 6,61 | 4,76 | 8,67 | 59,7 | 35,7 | 7,89 |
| entrants_2000_plus | ownership_regime | foreign_subsidiary | 69 | 55 | 14 | 3,96 | 3,12 | 4,66 | 32,6 | 19,6 | 5,51 |
| entrants_2000_plus | ownership_regime | listed_private | 134 | 85 | 49 | 6,69 | 5,50 | 10,0 | 62,7 | 40,7 | 8,30 |
| entrants_2000_plus | ownership_regime | mixed_state_private | 10 | 8 | 2 | 6,01 | 3,92 | 7,25 | 62,5 | 12,5 | 6,22 |
| entrants_2000_plus | accession_group | founder_or_family_heir | 21 | 7 | 14 | — | 10,0 | — | 79,4 | 65,0 | 11,5 |
| entrants_2000_plus | accession_group | salaried_manager | 150 | 104 | 46 | 5,87 | 4,66 | 7,71 | 54,2 | 34,4 | 7,54 |
| entrants_2000_plus | accession_group | state_appointment | 95 | 57 | 38 | 7,04 | 5,08 | 9,97 | 64,0 | 37,5 | 8,20 |
| entrants_2000_plus | accession_group | foreign_parent_transfer | 54 | 48 | 6 | 3,75 | 3,00 | 4,75 | 33,3 | 11,7 | 4,64 |

**Tests log-rank Mantel-Haenszel :**
| sample | factor | comparison | n | chi2 | dof | p_value |
|---|---|---|---|---|---|---|
| all_dated_panel | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 377 | 36,4 | 2 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs eep_public | 299 | 15,2 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs foreign_subsidiary | 251 | 30,9 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | eep_public vs foreign_subsidiary | 204 | 3,56 | 1 | 0,059 |
| all_dated_panel | accession_group_4way | 4 grouped accession modes | 382 | 87,0 | 3 | <0,001 |
| entrants_2000_plus | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 312 | 17,8 | 2 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs eep_public | 243 | 0,24 | 1 | 0,627 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs foreign_subsidiary | 203 | 16,1 | 1 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | eep_public vs foreign_subsidiary | 178 | 10,6 | 1 | 0,001 |
| entrants_2000_plus | accession_group_4way | 4 grouped accession modes | 320 | 40,8 | 3 | <0,001 |

---

## 3. Le passage de la dernière marche (`COMEX_N1` vs `CEO`)

*Tableaux complets :* [m3_n1_vs_ceo_bivariate.csv](tables/m3_n1_vs_ceo_bivariate.csv), [m3_firth_and_lpm_models.csv](tables/m3_firth_and_lpm_models.csv), [m3_gender_functional_ceiling.csv](tables/m3_gender_functional_ceiling.csv), [m3_consulting_paradox.csv](tables/m3_consulting_paradox.csv).

### 3.1 Comparaison bivariée et tests exacts de Fisher (3 spécifications)
**Spec A — Top 25 MASI apparié (`25` CEO vs `158` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 25 | 52,0 | 37 | 119 | 31,1 | 20,9 | 2,40 | 0,064 |
| Grande École marocaine | 1 | 25 | 4,00 | 38 | 119 | 31,9 | -27,9 | 0,09 | 0,003 |
| Diplôme international | 6 | 25 | 24,0 | 13 | 119 | 10,9 | 13,1 | 2,57 | 0,102 |
| Femme (genre F) | 2 | 25 | 8,00 | 37 | 158 | 23,4 | -15,4 | 0,28 | 0,113 |
| Passage conseil / IB | 3 | 25 | 12,0 | 34 | 123 | 27,6 | -15,6 | 0,36 | 0,130 |
| Passage secteur public / EEP | 4 | 25 | 16,0 | 21 | 117 | 17,9 | -1,90 | 0,87 | 1,000 |
| Carrière internationale | 14 | 25 | 56,0 | 62 | 122 | 50,8 | 5,20 | 1,23 | 0,667 |
| Fonction legal_hr | 0 | 25 | 0,00 | 23 | 158 | 14,6 | -14,6 | 0,00 | 0,048 |
| Fonction finance_audit | 8 | 25 | 32,0 | 34 | 158 | 21,5 | 10,5 | 1,72 | 0,305 |
| Fonction operations_engineering | 5 | 25 | 20,0 | 46 | 158 | 29,1 | -9,10 | 0,61 | 0,473 |
| Fonction commercial_marketing | 1 | 25 | 4,00 | 30 | 158 | 19,0 | -15,0 | 0,18 | 0,083 |
| Fonction general_management | 5 | 25 | 20,0 | 13 | 158 | 8,20 | 11,8 | 2,79 | 0,077 |

**Spec C — Robustesse hors `sonasid` et `cosumar` (`23` CEO vs `140` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 23 | 56,5 | 37 | 116 | 31,9 | 24,6 | 2,78 | 0,032 |
| Grande École marocaine | 1 | 23 | 4,30 | 37 | 116 | 31,9 | -27,5 | 0,10 | 0,005 |
| Diplôme international | 6 | 23 | 26,1 | 12 | 116 | 10,3 | 15,7 | 3,06 | 0,081 |
| Femme (genre F) | 2 | 23 | 8,70 | 30 | 140 | 21,4 | -12,7 | 0,35 | 0,255 |
| Passage conseil / IB | 3 | 23 | 13,0 | 34 | 120 | 28,3 | -15,3 | 0,38 | 0,192 |
| Passage secteur public / EEP | 4 | 23 | 17,4 | 21 | 114 | 18,4 | -1,00 | 0,93 | 1,000 |
| Carrière internationale | 12 | 23 | 52,2 | 60 | 118 | 50,8 | 1,30 | 1,05 | 1,000 |
| Fonction legal_hr | 0 | 23 | 0,00 | 21 | 140 | 15,0 | -15,0 | 0,00 | 0,046 |
| Fonction finance_audit | 8 | 23 | 34,8 | 32 | 140 | 22,9 | 11,9 | 1,80 | 0,294 |
| Fonction operations_engineering | 3 | 23 | 13,0 | 38 | 140 | 27,1 | -14,1 | 0,40 | 0,198 |
| Fonction commercial_marketing | 1 | 23 | 4,30 | 28 | 140 | 20,0 | -15,7 | 0,18 | 0,081 |
| Fonction general_management | 5 | 23 | 21,7 | 13 | 140 | 9,30 | 12,5 | 2,71 | 0,141 |

### 3.2 Régression logistique pénalisée de Firth et LPM à effets fixes entreprise
**Spec A (`firth_logit_cc`, `firth_logit_full`, `lpm_firm_fe`) :**
| model | n | events | converged | term | coef | odds_ratio | ci_low | ci_high | p_value | p_type |
|---|---|---|---|---|---|---|---|---|---|---|
| firth_logit_cc | 126 | 25 | True | intercept | -0,35 | 0,70 | 0,31 | 1,59 | — | PLRT |
| firth_logit_cc | 126 | 25 | True | female_f | -0,84 | 0,43 | 0,10 | 1,87 | 0,134 | PLRT |
| firth_logit_cc | 126 | 25 | True | fr_ge | 0,06 | 1,06 | 0,39 | 2,84 | 0,240 | PLRT |
| firth_logit_cc | 126 | 25 | True | ma_ge | -2,08 | 0,12 | 0,02 | 0,74 | 0,004 | PLRT |
| firth_logit_cc | 126 | 25 | True | cons_stint | -1,43 | 0,24 | 0,07 | 0,83 | 0,006 | PLRT |
| firth_logit_cc | 126 | 25 | True | pub_stint | -0,29 | 0,74 | 0,22 | 2,56 | 0,269 | PLRT |
| firth_logit_cc | 126 | 25 | True | fn_legal_hr | -2,35 | 0,10 | 0,01 | 1,71 | 0,022 | PLRT |
| firth_logit_full | 183 | 25 | True | intercept | -1,97 | 0,14 | 0,08 | 0,26 | — | PLRT |
| firth_logit_full | 183 | 25 | True | female_f | -0,58 | 0,56 | 0,14 | 2,22 | 0,189 | PLRT |
| firth_logit_full | 183 | 25 | True | fr_ge_obs | 1,08 | 2,96 | 1,25 | 7,00 | 0,006 | PLRT |
| firth_logit_full | 183 | 25 | True | legal_hr_obs | -1,76 | 0,17 | 0,01 | 2,99 | 0,089 | PLRT |
| lpm_firm_fe | 126 | 25 | True | intercept | 0,33 | — | 0,20 | 0,47 | <0,001 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | female_f | -0,06 | — | -0,22 | 0,10 | 0,492 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | fr_ge | 0,12 | — | -0,10 | 0,35 | 0,275 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | ma_ge | -0,18 | — | -0,36 | 0,01 | 0,065 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | cons_stint | -0,23 | — | -0,46 | 0,01 | 0,061 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | pub_stint | -0,04 | — | -0,37 | 0,29 | 0,807 | OLS_cluster |
| lpm_firm_fe | 126 | 25 | True | fn_legal_hr | -0,24 | — | -0,41 | -0,08 | 0,004 | OLS_cluster |

### 3.2b Contrôle générationnel à échantillon constant (`m3_generational_firth.csv`)
*Proxy en mémoire uniquement (`cohort_grad_proxy = graduation_year` sinon `birth_year + 23`, centré-réduit `(proxy - 1995) / 10` = par décennie plus jeune ; jamais écrit dans les CSV).* **Spec A (`firth_gen_sub_*` & `firth_gen_broad_*`) :**
| model | n | events | converged | term | coef | odds_ratio | ci_low | ci_high | p_value | p_type |
|---|---|---|---|---|---|---|---|---|---|---|
| firth_gen_sub_no_age | 70 | 20 | True | intercept | 0,11 | 1,11 | 0,36 | 3,44 | — | PLRT |
| firth_gen_sub_no_age | 70 | 20 | True | female_f | -0,24 | 0,78 | 0,13 | 4,78 | 0,602 | PLRT |
| firth_gen_sub_no_age | 70 | 20 | True | fr_ge | 0,05 | 1,05 | 0,29 | 3,77 | 0,353 | PLRT |
| firth_gen_sub_no_age | 70 | 20 | True | ma_ge | -2,03 | 0,13 | 0,02 | 0,91 | 0,015 | PLRT |
| firth_gen_sub_no_age | 70 | 20 | True | cons_stint | -1,50 | 0,22 | 0,06 | 0,87 | 0,010 | PLRT |
| firth_gen_sub_no_age | 70 | 20 | True | pub_stint | -0,21 | 0,81 | 0,16 | 4,04 | 0,482 | PLRT |
| firth_gen_sub_no_age | 70 | 20 | True | fn_legal_hr | -2,05 | 0,13 | 0,01 | 3,15 | 0,099 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | intercept | -0,73 | 0,48 | 0,12 | 1,96 | — | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | female_f | 0,63 | 1,88 | 0,28 | 12,7 | 0,543 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | fr_ge | 0,53 | 1,70 | 0,38 | 7,52 | 0,295 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | ma_ge | -1,42 | 0,24 | 0,03 | 1,81 | 0,125 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | cons_stint | -0,79 | 0,46 | 0,11 | 1,96 | 0,172 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | pub_stint | -1,22 | 0,30 | 0,04 | 2,28 | 0,200 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | fn_legal_hr | -1,47 | 0,23 | 0,01 | 6,00 | 0,364 | PLRT |
| firth_gen_sub_with_age | 70 | 20 | True | cohort_grad_dec | -1,42 | 0,24 | 0,09 | 0,65 | <0,001 | PLRT |
| firth_gen_broad_no_age | 81 | 20 | True | intercept | -0,62 | 0,54 | 0,20 | 1,41 | — | PLRT |
| firth_gen_broad_no_age | 81 | 20 | True | female_f | -0,09 | 0,92 | 0,17 | 4,79 | 0,547 | PLRT |
| firth_gen_broad_no_age | 81 | 20 | True | fr_ge_obs | 0,08 | 1,09 | 0,34 | 3,50 | 0,304 | PLRT |
| firth_gen_broad_no_age | 81 | 20 | True | ma_ge_obs | -1,82 | 0,16 | 0,03 | 1,05 | 0,022 | PLRT |
| firth_gen_broad_no_age | 81 | 20 | True | legal_hr_obs | -1,72 | 0,18 | 0,01 | 3,67 | 0,144 | PLRT |
| firth_gen_broad_with_age | 81 | 20 | True | intercept | -1,31 | 0,27 | 0,08 | 0,92 | — | PLRT |
| firth_gen_broad_with_age | 81 | 20 | True | female_f | 0,58 | 1,79 | 0,30 | 10,5 | 0,500 | PLRT |
| firth_gen_broad_with_age | 81 | 20 | True | fr_ge_obs | 0,42 | 1,53 | 0,38 | 6,09 | 0,294 | PLRT |
| firth_gen_broad_with_age | 81 | 20 | True | ma_ge_obs | -1,40 | 0,25 | 0,04 | 1,73 | 0,110 | PLRT |
| firth_gen_broad_with_age | 81 | 20 | True | legal_hr_obs | -1,16 | 0,31 | 0,01 | 6,76 | 0,470 | PLRT |
| firth_gen_broad_with_age | 81 | 20 | True | cohort_grad_dec | -1,36 | 0,26 | 0,11 | 0,59 | <0,001 | PLRT |

### 3.3 Mécanisme (a) : plafond de verre fonctionnel lié au genre
| function | n1_total | n1_female | n1_female_pct | share_of_n1_women_pct | ceo_masi_2026_n | ceo_masi_2026_share_pct | ceo_masi_hist_n | ceo_masi_hist_share_pct | ceo_masi_hist_female_n |
|---|---|---|---|---|---|---|---|---|---|
| legal_hr | 23 | 12 | 52,2 | 32,4 | 0 | 0,00 | 3 | 1,30 | 0 |
| strategy_consulting | 12 | 4 | 33,3 | 10,8 | 2 | 2,50 | 8 | 3,60 | 0 |
| commercial_marketing | 30 | 8 | 26,7 | 21,6 | 4 | 4,90 | 11 | 4,90 | 1 |
| operations_engineering | 46 | 8 | 17,4 | 21,6 | 15 | 18,5 | 38 | 17,0 | 0 |
| finance_audit | 34 | 4 | 11,8 | 10,8 | 16 | 19,8 | 39 | 17,4 | 3 |
| general_management | 13 | 1 | 7,70 | 2,70 | 25 | 30,9 | 85 | 37,9 | 3 |
| PIPELINE_COUNTERFACTUAL | 158 | 37 | 23,4 | 13,5 | 81 | 4,90 | 224 | 82,1 | 7 |

*Contrefactuel de tri fonctionnel :* en appliquant les taux actuels de féminisation N-1 de chaque fonction à la structure historique des fonctions pré-CEO au MASI (`2000–2026`), la part attendue de femmes CEO serait de **`13,5 %`** (contre **`23,4 %`** au N-1 et **`4,9 %`** observé chez les CEO MASI 2026). Le tri fonctionnel n'explique donc qu'une partie de l'écart ; le reste relève d'un filtre vertical supplémentaire.

### 3.4 Mécanisme (b) : paradoxe du conseil / banque d'affaires (`N-1` vs `CEO`)
| dimension | stratum | n1_k | n1_n | n1_pct | ceo_k | ceo_n | ceo_pct |
|---|---|---|---|---|---|---|---|
| by_function | legal_hr | 2 | 20 | 10,0 | 0 | 0 | — |
| by_function | strategy_consulting | 5 | 9 | 55,6 | 2 | 2 | 100,0 |
| by_function | commercial_marketing | 5 | 23 | 21,7 | 0 | 4 | 0,00 |
| by_function | operations_engineering | 1 | 28 | 3,60 | 0 | 15 | 0,00 |
| by_function | finance_audit | 14 | 30 | 46,7 | 5 | 15 | 33,3 |
| by_function | general_management | 7 | 13 | 53,8 | 0 | 19 | 0,00 |
| by_start_cohort | <2015 | 7 | 13 | 53,8 | 11 | 106 | 10,4 |
| by_start_cohort | 2015-2020 | 7 | 26 | 26,9 | 11 | 41 | 26,8 |
| by_start_cohort | 2021-2026 | 17 | 45 | 37,8 | 8 | 41 | 19,5 |
| by_start_cohort | date_inconnue | 3 | 39 | 7,70 | 0 | 0 | — |
| birth_year_summary | COMEX_N1 | 10 | 27 | 1970,1 | 15 | 158 | 1971,5 |
| birth_year_summary | CEO_Top25 | 1 | 14 | 1960,0 | 13 | 25 | 1968,0 |
| birth_year_summary | CEO_MASI | 2 | 30 | 1962,1 | 28 | 81 | 1965,5 |
| cohort_grad_proxy_summary | COMEX_N1 | 21 | 61 | 1997,0 | 34 | 158 | 1999,0 |
| cohort_grad_proxy_summary | CEO_Top25 | 3 | 20 | 1987,0 | 17 | 25 | 1991,0 |
| cohort_grad_proxy_summary | CEO_MASI | 6 | 48 | 1990,0 | 41 | 81 | 1997,5 |

---

## 4. Réseaux, incubateurs et circulation des élites (`networkx`)

*Tableaux complets :* [m4_revolving_door_centralities.csv](tables/m4_revolving_door_centralities.csv), [m4_regime_transition_matrix.csv](tables/m4_regime_transition_matrix.csv), [m4_incubator_network.csv](tables/m4_incubator_network.csv), [m4_incubators_consolidated.csv](tables/m4_incubators_consolidated.csv), [m4_communities.csv](tables/m4_communities.csv).

- **Graphe de circulation inter-entreprises (2000–2026)** : `43` dirigeants multi-mandats | `61` entreprises, `55` arêtes | `18` composantes connexes (composante géante : **`18`** entreprises) | assortativité par régime : **`0,297`** | modularité : **`0,817`** | transitions intra-régime : **`61,5 %`** (`n = 52`).
- **Graphe biparti des incubateurs (`prior_key_employers` nettoyés)** : `443` individus, `714` employeurs distincts | projection (degré ≥ 3) : `68` incubateurs, `146` liens, modularité : **`0,455`**.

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
| foreign_subsidiary | 3 | 10 | 3 | 0 | 0 | 16 | 62,5 |
| listed_private | 3 | 3 | 12 | 0 | 0 | 18 | 66,7 |
| mixed_state_private | 1 | 0 | 1 | 0 | 0 | 2 | 0,00 |
| unlisted_family | 0 | 0 | 5 | 0 | 1 | 6 | 16,7 |

### 4.3 Top 18 des incubateurs nationaux et internationaux (vue par entité juridique)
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
| CFG Bank | 6 | 3 | 0,87 | listed_private | 0,04 | 4 |

### 4.3b Top 15 des incubateurs consolidés par groupe mère (`622` groupes, projection degré ≥ 3 : `65` groupes, `149` liens, modularité `Q = 0,425`)
| incubator_group | n_alumni | n_sub_entities | n_regimes_reached | regime_entropy | dominant_regime | proj_betweenness | community_id |
|---|---|---|---|---|---|---|---|
| CDG (groupe) | 28 | 8 | 3 | 0,49 | eep_public | 0,10 | 2 |
| BNP Paribas / BMCI (groupe) | 26 | 10 | 4 | 1,00 | listed_private | 0,10 | 6 |
| Attijariwafa / Wafa (groupe) | 21 | 11 | 5 | 1,07 | listed_private | 0,08 | 4 |
| OCP (groupe) | 19 | 2 | 5 | 1,47 | eep_public | 0,06 | 2 |
| ONA / SNI / Al Mada (groupe) | 18 | 3 | 4 | 1,17 | listed_private | 0,20 | 1 |
| Société Générale (groupe) | 16 | 4 | 3 | 0,90 | listed_private | 0,02 | 6 |
| Bank of Africa / BMCE (groupe) | 14 | 2 | 5 | 1,33 | listed_private | 0,07 | 6 |
| Ministère des Finances | 13 | 1 | 4 | 0,94 | eep_public | 0,07 | 2 |
| Ministère de l'Équipement et des Transports (consolidé) | 12 | 4 | 1 | 0,00 | eep_public | 0,02 | 5 |
| Procter & Gamble | 11 | 1 | 4 | 1,17 | foreign_subsidiary | 0,10 | 3 |
| LafargeHolcim (groupe) | 11 | 8 | 4 | 1,03 | foreign_subsidiary | 0,00 | 1 |
| Crédit du Maroc | 10 | 1 | 3 | 0,90 | eep_public | 0,03 | 4 |
| BCP (groupe) | 10 | 3 | 5 | 1,42 | listed_private | 0,00 | 4 |
| Saham (groupe) | 9 | 4 | 2 | 0,64 | listed_private | 0,02 | 3 |
| CFG Bank (groupe) | 8 | 3 | 3 | 0,74 | listed_private | 0,03 | 5 |

### 4.4 Communautés détectées (modularité gloutonne)
| network | community_id | n_nodes | dominant_regime | regime_mix | sample_nodes |
|---|---|---|---|---|---|
| revolving_door_ceo | 1 | 10 | listed_private | listed_private:4;eep_public:3;foreign_subsidiary:3 | branoma;cih_bank;cosumar;credit_agricole_du_maroc;lesieur_cristal;managem;ocp_group;ona;sbm;smi |
| revolving_door_ceo | 2 | 5 | foreign_subsidiary | foreign_subsidiary:2;eep_public:1;unlisted_family:1;listed_private:1 | allianz_maroc;cnia_saada;cnss;saham_group;sanlam_maroc |
| revolving_door_ceo | 3 | 4 | listed_private | listed_private:2;mixed_state_private:1;foreign_subsidiary:1 | centrale_danone;cmt;maroc_leasing;wafa_assurance |
| revolving_door_ceo | 4 | 4 | eep_public | eep_public:4 | one;onee;onep;royal_air_maroc |
| revolving_door_ceo | 5 | 4 | eep_public | eep_public:3;foreign_subsidiary:1 | barid_al_maghrib;cdg_group;masen;totalenergies_marketing_maroc |
| revolving_door_ceo | 6 | 3 | eep_public | eep_public:1;mixed_state_private:1;foreign_subsidiary:1 | bcp;fonds_mohammed_vi;maroc_telecom |
| revolving_door_ceo | 7 | 3 | listed_private | listed_private:2;unlisted_family:1 | atlantasanad;holmarcom;les_eaux_minerales_d_oulmes |
| revolving_door_ceo | 8 | 3 | foreign_subsidiary | foreign_subsidiary:2;eep_public:1 | longometal_afrique;sonasid;tanger_med_group |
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
| revolving_door_ceo | 20 | 2 | unlisted_family | unlisted_family:1;listed_private:1 | best_financiere;label_vie |
| incubator_projection_deg3 | 1 | 15 | eep_public | eep_public:65;listed_private:23;foreign_subsidiary:5;mixed_state_private:4;unlisted_family:4 | CDG;ONA;Ministère des Finances;BCP;Royal Air Maroc;Ministère du Commerce et de l'Industrie;CIH Bank;Ministère de l'Habitat et de l'Urbanisme;SCR;ANRT |
| incubator_projection_deg3 | 2 | 13 | listed_private | listed_private:44;eep_public:32;foreign_subsidiary:8;unlisted_family:4;mixed_state_private:3 | BMCI;BNP Paribas;Attijariwafa Bank;Société Générale;Crédit du Maroc;Bank of Africa;Société Générale Maroc;BMCE Capital;Suez;Bourse de Casablanca |
| incubator_projection_deg3 | 3 | 9 | foreign_subsidiary | foreign_subsidiary:19;listed_private:10;eep_public:7;unlisted_family:4;mixed_state_private:1 | Procter & Gamble;Saham Group;Nestlé;FinanceCom;Danone;Alliances;Méditel;ONMT;Coca-Cola |
| incubator_projection_deg3 | 4 | 8 | listed_private | listed_private:23;foreign_subsidiary:5;eep_public:2;mixed_state_private:2;mutual_or_cooperative:1 | PwC;CFG Bank;EY;Deloitte;SNI / Al Mada;BCM;Optorg;REIM Partners |
| incubator_projection_deg3 | 5 | 8 | listed_private | listed_private:19;eep_public:16;unlisted_family:4;foreign_subsidiary:3;mixed_state_private:3 | OCP;Akwa Group;Cosumar;ONE;SAMIR;Gouvernement du Maroc;SOMED;CDER |
| incubator_projection_deg3 | 6 | 6 | eep_public | eep_public:25;listed_private:4;foreign_subsidiary:3;unlisted_family:3;mixed_state_private:1 | Ministère de l'Intérieur;LafargeHolcim;ODEP;Arthur Andersen;Ministère de l'Équipement;Ministère de l'Équipement et du Transport |
| incubator_projection_deg3 | 7 | 2 | foreign_subsidiary | foreign_subsidiary:10 | Heidelberg Materials;Italcementi |
| incubator_projection_deg3 | 8 | 1 | listed_private | listed_private:3 | Hikma |
| incubator_projection_deg3 | 9 | 1 | listed_private | listed_private:2;foreign_subsidiary:1 | Groupe Premium |
| incubator_projection_deg3 | 10 | 1 | listed_private | listed_private:3 | Crédit Agricole |
| incubator_projection_deg3 | 11 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | Redal |
| incubator_projection_deg3 | 12 | 1 | foreign_subsidiary | foreign_subsidiary:4 | Groupe Castel |
| incubator_projection_deg3 | 13 | 1 | listed_private | listed_private:3 | Ynna Holding |
| incubator_projection_deg3 | 14 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | TotalEnergies |
| incubator_consolidated_deg3 | 1 | 11 | foreign_subsidiary | foreign_subsidiary:25;listed_private:24;eep_public:8;unlisted_family:7 | ONA / SNI / Al Mada (groupe);LafargeHolcim (groupe);Danone (groupe);Nestlé;Cosumar;SAMIR;Gouvernement du Maroc;Alliances;AXA (groupe);Renault (groupe) |
| incubator_consolidated_deg3 | 2 | 10 | eep_public | eep_public:63;listed_private:18;foreign_subsidiary:5;mixed_state_private:4;unlisted_family:2 | CDG (groupe);OCP (groupe);Ministère des Finances;Ministère du Commerce et de l'Industrie;Akwa Group;ONEE / ONE / ONEP;Ministère de l'Habitat et de l'Urbanisme;SCR;CDER;CCG |
| incubator_consolidated_deg3 | 3 | 8 | listed_private | listed_private:15;foreign_subsidiary:13;eep_public:7;unlisted_family:3;mixed_state_private:1 | Procter & Gamble;Saham (groupe);FinanceCom;Méditel;ONMT;Coca-Cola;PSA / Peugeot (groupe);RMA Watanya |
| incubator_consolidated_deg3 | 4 | 8 | listed_private | listed_private:30;eep_public:19;unlisted_family:5;foreign_subsidiary:4;mixed_state_private:4 | Attijariwafa / Wafa (groupe);BCP (groupe);Crédit du Maroc;Royal Air Maroc;CIH Bank;Unilever (groupe);Sanam (groupe);ANRT |
| incubator_consolidated_deg3 | 5 | 8 | eep_public | eep_public:30;listed_private:13;foreign_subsidiary:2;unlisted_family:2;mixed_state_private:1 | Ministère de l'Équipement et des Transports (consolidé);Ministère de l'Intérieur;CFG Bank (groupe);ODEP;Arthur Andersen;BCM;Optorg;Agence pour l'Aménagement de la Vallée du Bouregreg |
| incubator_consolidated_deg3 | 6 | 7 | listed_private | listed_private:36;eep_public:21;foreign_subsidiary:7;unlisted_family:3;mutual_or_cooperative:2 | BNP Paribas / BMCI (groupe);Société Générale (groupe);Bank of Africa / BMCE (groupe);Suez;Bourse de Casablanca;APSF;AMMC |
| incubator_consolidated_deg3 | 7 | 4 | listed_private | listed_private:12;mixed_state_private:2;foreign_subsidiary:2;eep_public:1;mutual_or_cooperative:1 | PwC;EY;Deloitte;REIM Partners |
| incubator_consolidated_deg3 | 8 | 2 | foreign_subsidiary | foreign_subsidiary:10 | Heidelberg Materials;Italcementi |
| incubator_consolidated_deg3 | 9 | 1 | listed_private | listed_private:3 | Hikma |
| incubator_consolidated_deg3 | 10 | 1 | listed_private | listed_private:2;foreign_subsidiary:1 | Groupe Premium |
| incubator_consolidated_deg3 | 11 | 1 | foreign_subsidiary | foreign_subsidiary:4;eep_public:2 | TotalEnergies (groupe) |
| incubator_consolidated_deg3 | 12 | 1 | foreign_subsidiary | foreign_subsidiary:4;eep_public:2;listed_private:1 | Veolia (groupe) |
| incubator_consolidated_deg3 | 13 | 1 | listed_private | listed_private:3 | Crédit Agricole |
| incubator_consolidated_deg3 | 14 | 1 | foreign_subsidiary | foreign_subsidiary:4 | Groupe Castel |
| incubator_consolidated_deg3 | 15 | 1 | listed_private | listed_private:3 | Ynna Holding |

---

## 5. Exploration libre

*Tableaux complets :* [m5_size_effects.csv](tables/m5_size_effects.csv), [m5_opacity_determinants.csv](tables/m5_opacity_determinants.csv), [m5_women_ceos_all_regimes.csv](tables/m5_women_ceos_all_regimes.csv), [m5_women_ceos_anatomy.csv](tables/m5_women_ceos_anatomy.csv), [m5_age_at_appointment.csv](tables/m5_age_at_appointment.csv), [m5_school_concentration.csv](tables/m5_school_concentration.csv), [m5_governance_architecture.csv](tables/m5_governance_architecture.csv).

### 5.1 Effet de la taille (`revenue_mad_millions`, quartiles et corrélations de Spearman)
| quartile | n | rev_min_mad_m | rev_max_mad_m | school_cov_pct | neg_conf_pct | fr_ge_pct | ma_ge_pct | cons_ib_pct | intl_car_pct | female_pct | dissociated_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1_plus_petit | 45 | 0,00 | 1535,0 | 77,8 | 20,0 | 48,6 | 22,9 | 13,2 | 70,0 | 4,40 | 33,3 |
| Q2 | 44 | 1550,0 | 2950,0 | 61,4 | 36,4 | 37,0 | 14,8 | 8,70 | 71,4 | 6,80 | 52,3 |
| Q3 | 44 | 3050,0 | 6050,0 | 70,5 | 29,5 | 35,5 | 22,6 | 8,30 | 60,7 | 9,10 | 47,7 |
| Q4_plus_grand | 44 | 6190,0 | 113940,0 | 81,8 | 18,2 | 58,3 | 5,60 | 16,1 | 75,0 | 6,80 | 56,8 |
| SPEARMAN_fr_ge | 129 | 0,05 | 0,55 | — | — | — | — | — | — | — | — |
| SPEARMAN_ma_ge | 129 | -0,10 | 0,28 | — | — | — | — | — | — | — | — |
| SPEARMAN_consulting_ib | 116 | 0,03 | 0,72 | — | — | — | — | — | — | — | — |
| SPEARMAN_intl_career | 115 | 0,02 | 0,80 | — | — | — | — | — | — | — | — |
| SPEARMAN_opacity_neg_conf | 177 | -0,07 | 0,39 | — | — | — | — | — | — | — | — |
| SPEARMAN_female | 177 | 0,02 | 0,76 | — | — | — | — | — | — | — | — |
| SPEARMAN_moniste_dissocie | 177 | 0,12 | 0,10 | — | — | — | — | — | — | — | — |

### 5.2 Déterminants de l'opacité biographique (`[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`)
| dimension | group | n | neg_conf_n | neg_conf_pct | school_known_pct |
|---|---|---|---|---|---|
| ownership_regime | eep_public | 40 | 6 | 15,0 | 85,0 |
| ownership_regime | foreign_subsidiary | 54 | 15 | 27,8 | 72,2 |
| ownership_regime | listed_private | 66 | 8 | 12,1 | 86,4 |
| ownership_regime | mixed_state_private | 3 | 2 | 66,7 | 33,3 |
| ownership_regime | mutual_or_cooperative | 4 | 2 | 50,0 | 50,0 |
| ownership_regime | unlisted_family | 59 | 25 | 42,4 | 55,9 |

### 5.3 Concentration scolaire (indice HHI 0–10 000 et parts Top 3 / Top 5 / Top 10)
| segment | n_known_school | n_distinct_schools | hhi_0_10000 | top3_share_pct | top5_share_pct | top10_share_pct | top5_schools |
|---|---|---|---|---|---|---|---|
| CEO_Top25_2026 | 25 | 21 | 720,0 | 28,0 | 36,0 | 56,0 | CentraleSupélec:5;Autodidacte:1;Faculté de Médecine et de Pharmacie de Casablanca:1;École Spéciale d'Architecture:1;ENSTA Paris:1 |
| CEO_MASI_2026 | 70 | 51 | 278,0 | 18,6 | 25,7 | 40,0 | CentraleSupélec:5;EMI Rabat:5;ESCP Business School:3;HEC Paris:3;ESTP Paris:2 |
| CEO_EEP_2026 | 34 | 23 | 761,0 | 35,3 | 47,1 | 61,8 | EMI Rabat:7;EHTP Casablanca:3;École Polytechnique:2;CentraleSupélec:2;ISCAE:2 |
| CEO_Foreign_2026 | 39 | 30 | 388,0 | 17,9 | 28,2 | 48,7 | ESCP Business School:3;ESTP Paris:2;INSA Lyon:2;ENSMR (ex-ENIM):2;CentraleSupélec:2 |
| CEO_Family_2026 | 33 | 27 | 468,0 | 24,2 | 33,3 | 48,5 | Autodidacte:4;EPFL:2;Université Paris-Sorbonne:2;Télécom Paris (ex-ENST Paris):2;ESIC ESSICA Bordeaux:1 |
| COMEX_N1_2026 | 119 | 72 | 280,0 | 21,0 | 27,7 | 39,5 | EMI Rabat:12;ISCAE:8;EHTP Casablanca:5;INSEA Rabat:4;Université Hassan II de Casablanca:4 |
| Panel_2000_2007 | 78 | 38 | 611,0 | 34,6 | 47,4 | 62,8 | École Polytechnique:12;École des Ponts ParisTech:8;Mines Paris:7;CentraleSupélec:6;ESTP Paris:4 |
| Panel_2021_2026 | 64 | 32 | 737,0 | 39,1 | 48,4 | 65,6 | EMI Rabat:11;CentraleSupélec:10;EHTP Casablanca:4;Université Paris-Dauphine:3;Télécom Paris (ex-ENST Paris):3 |

### 5.4 Femmes CEO en 2026 (tous régimes, `20` mandats) et anatomie par canal d'accession
| company_id | ownership_regime | is_masi_2026 | full_name | accession_mode | accession_channel | primary_school_name | dominant_function_pre_ceo |
|---|---|---|---|---|---|---|---|
| balima | listed_private | true | Jacqueline Mathias | family_heir | family_or_founder |  | general_management |
| label_vie | listed_private | true | Naoual Ben Amar | internal_promotion | merit_managerial | EMI Rabat | commercial_marketing |
| sothema | listed_private | true | Lamia Tazi | family_heir | family_or_founder | Université de Liège | general_management |
| bcp | mixed_state_private | true | Naziha Belkeziz | internal_promotion | merit_managerial | Université Hassan II de Casablanca | finance_audit |
| atlantic_re | eep_public | false | Ouafae Mriouah | internal_promotion | merit_managerial | EMI Rabat | finance_audit |
| fonds_mohammed_vi | eep_public | false | Nezha Hayat | state_appointment | state_appointment | ESSEC Business School | finance_audit |
| marchica_med | eep_public | false | Loubna Boutaleb | state_appointment | state_appointment | EMI Rabat | operations_engineering |
| onhym | eep_public | false | Amina Benkhadra | state_appointment | state_appointment | École des Mines de Nancy | public_administration |
| srm_rabat_sale_kenitra | eep_public | false | Fatima Guennouni | state_appointment | state_appointment | EMI Rabat | operations_engineering |
| srm_tanger_tetouan_al_hoceima | eep_public | false | Bouchra Drissi Kamili | state_appointment | state_appointment |  | public_administration |
| aircelle_maroc | foreign_subsidiary | false | Wassima El Moutaouakil | internal_promotion | merit_managerial | ENSAM Meknès | operations_engineering |
| safran_aircraft_engine_services_morocco | foreign_subsidiary | false | Zahira Bouaouda | internal_promotion | merit_managerial | ISCAE | finance_audit |
| smt_tabacs | foreign_subsidiary | false | Alina Vicovan | foreign_parent_transfer | merit_managerial | Open University Business School | general_management |
| toyota_du_maroc | foreign_subsidiary | false | Salma Moukbil | internal_promotion | merit_managerial | Université Al Akhawayn (AUI) | commercial_marketing |
| akwa_group | unlisted_family | false | Soukayna Akhannouch | family_heir | family_or_founder |  | unknown |
| al_mada | unlisted_family | false | Noufissa Kessar | internal_promotion | merit_managerial | EPFL | finance_audit |
| diana_holding | unlisted_family | false | Rita Maria Zniber | family_heir | family_or_founder | Autodidacte | general_management |
| laboratoires_bottu | unlisted_family | false | Lamia Berrada | family_heir | family_or_founder | Université Paris Descartes | general_management |
| safari_group | unlisted_family | false | Saïda Karim Lamrani | family_heir | family_or_founder |  | general_management |
| smeia | unlisted_family | false | Saïda Karim Lamrani | family_heir | family_or_founder |  | general_management |

**Tests exacts de Fisher (`m5_women_ceos_anatomy.csv`) :**
| masi_scope | ownership_regime | accession_channel | female_rate_pct | odds_ratio | fisher_p |
|---|---|---|---|---|---|
| all_active_non_masi_vs_masi | Hors_MASI vs MASI (tous CEO) | 16/145 vs 4/81 | 11,0 | 2,39 | 0,147 |
| within_merit_non_masi_vs_masi | Hors_MASI vs MASI (managers méritocratiques seuls) | 6/58 vs 2/47 | 10,3 | 2,60 | 0,292 |
| within_women_state_fam_non_masi_vs_masi | Parmi 20 femmes : État/famille Hors_MASI vs MASI | 10/16 vs 2/4 | 62,5 | 1,67 | 1,000 |
| all_active_state_fam_vs_merit | Tous CEO : État/famille vs méritocratiques | 12/104 vs 8/105 | 11,5 | 1,58 | 0,358 |

### 5.5 Architecture de gouvernance (entreprises actives 2026) et signaux `signals.jsonl`
| dimension | key | count | pct_of_active_masi |
|---|---|---|---|
| signals_by_year | 2020 | 2 | — |
| signals_by_year | 2021 | 2 | — |
| signals_by_year | 2022 | 4 | — |
| signals_by_year | 2023 | 5 | — |
| signals_by_year | 2024 | 12 | — |
| signals_by_year | 2025 | 37 | — |
| signals_by_year | 2026 | 106 | — |

### 5.6 Âge à la prise de poste CEO (panel 2000–2026, `m5_age_at_appointment.csv`)
*`obs` = `start_year - birth_year` strictement observé ; `imp` = proxy en mémoire uniquement (`implied_birth_year`, borné `[18, 95]`).*
| dimension | group | n_obs | median_obs | mean_obs | n_imp | median_imp | mean_imp | test_name | test_stat | test_p |
|---|---|---|---|---|---|---|---|---|---|---|
| ownership_regime | listed_private | 67,0 | 45,0 | 44,0 | 83 | 45,0 | 44,1 |  | — | — |
| ownership_regime | eep_public | 64,0 | 48,5 | 48,4 | 71 | 48,0 | 48,3 |  | — | — |
| ownership_regime | foreign_subsidiary | 31,0 | 49,0 | 49,7 | 38 | 49,0 | 49,3 |  | — | — |
| ownership_regime | TEST_KRUSKAL | 168,0 | — | — | 198 | — | — | Kruskal-Wallis | 10,1 | 0,006 |
| accession_group | founder_or_family_heir | 24,0 | 37,0 | 38,5 | 28 | 37,0 | 38,0 |  | — | — |
| accession_group | salaried_manager | 54,0 | 46,0 | 47,0 | 70 | 47,0 | 47,4 |  | — | — |
| accession_group | state_appointment | 68,0 | 49,0 | 48,5 | 75 | 49,0 | 48,4 |  | — | — |
| accession_group | foreign_parent_transfer | 20,0 | 54,5 | 52,1 | 23 | 52,0 | 50,5 |  | — | — |
| accession_group | TEST_KRUSKAL | 168,0 | — | — | 198 | — | — | Kruskal-Wallis | 24,6 | <0,001 |
| school_bucket | fr_grande_ecole | 101,0 | 46,0 | 46,7 | 110 | 46,0 | 46,8 |  | — | — |
| school_bucket | ma_grande_ecole | 20,0 | 44,5 | 44,4 | 30 | 45,0 | 45,2 |  | — | — |
| school_bucket | intl | 9,00 | 49,0 | 46,2 | 15 | 45,0 | 44,5 |  | — | — |
| school_bucket | fr_university | 21,0 | 50,0 | 47,0 | 25 | 50,0 | 46,6 |  | — | — |
| school_bucket | ma_university | 5,00 | 53,0 | 54,0 | 6 | 53,0 | 53,3 |  | — | — |
| school_bucket | TEST_MW_fr_vs_ma_ge | — | — | — | 140 | — | -1,60 | Mann-Whitney (ma-fr) | 1817,5 | 0,396 |
| cohort | <2000 | 37,0 | 41,0 | 41,2 | 39 | 41,0 | 40,5 |  | — | — |
| cohort | 2000-2007 | 51,0 | 46,0 | 47,1 | 52 | 46,0 | 46,8 |  | — | — |
| cohort | 2008-2015 | 45,0 | 45,0 | 46,1 | 48 | 46,5 | 46,4 |  | — | — |
| cohort | 2016-2020 | 18,0 | 52,5 | 52,6 | 25 | 52,0 | 50,9 |  | — | — |
| cohort | 2021-2026 | 17,0 | 55,0 | 55,2 | 34 | 52,5 | 51,5 |  | — | — |
| cohort | TEST_SPEARMAN_start_year | 168,0 | — | — | 198 | — | — | Spearman rho | 0,35 | <0,001 |
| cohort_2000_plus_non_founder | 2000-2007 | 49,0 | 47,0 | 47,6 | 50 | 46,5 | 47,3 |  | — | — |
| cohort_2000_plus_non_founder | 2008-2015 | 41,0 | 47,0 | 46,9 | 44 | 47,0 | 47,1 |  | — | — |
| cohort_2000_plus_non_founder | 2016-2020 | 16,0 | 52,5 | 52,8 | 22 | 52,0 | 51,1 |  | — | — |
| cohort_2000_plus_non_founder | 2021-2026 | 16,0 | 54,0 | 54,7 | 32 | 52,5 | 51,5 |  | — | — |
| cohort_2000_plus_non_founder | TEST_SPEARMAN_2000_plus_non_founder_imp | 122,0 | — | — | 148 | — | — | Spearman rho (imp) | 0,21 | 0,011 |
| cohort_2000_plus_non_founder | TEST_SPEARMAN_2000_plus_non_founder_obs | 122,0 | — | — | 122 | — | — | Spearman rho (obs) | 0,26 | 0,004 |
| gender | F | 8,00 | 50,5 | 51,5 | 11 | 49,0 | 50,5 |  | — | — |
| gender | M | 160,0 | 46,5 | 46,7 | 187 | 46,0 | 46,6 |  | — | — |
| gender | TEST_MW_F_vs_M | — | — | — | 198 | — | 3,90 | Mann-Whitney (F-M) | 1282,0 | 0,170 |

---

*Prochaine étape suggérée : arbitrage conjoint sur les résultats de ce rapport pour sélectionner les 5 à 7 figures finales du working paper et lancer la rédaction académique (Task Packet 6).*
