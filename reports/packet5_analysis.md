# Analyse quantitative, tests économétriques et réseaux — Task Packet 5 (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Source :** Task Packet 5J (conseils d'administration croisés Top 25, capital institutionnel, anatomie des cas déviants, 0 erreur)  
**Reproductibilité :** `python scripts/analysis/run_all.py` → exporte 34 tableaux CSV dans `reports/tables/` et génère intégralement ce rapport. *(Aucune figure finale produite dans ce packet.)*

---

## Synthèse critique : robuste, fragile et inattendu

### A. Résultats statistiquement robustes (confirmés sur contrôles de sensibilité)
- **L'actionnariat domine le secteur en 2026** : sur `5` des `9` variables testées (4 régimes principaux, `n = 219` mandats), `ownership_regime` affiche un pseudo-R² de McFadden supérieur à `sector` regroupé. Variables où l'actionnariat l'emporte nettement : nomination publique (`R² = 0,84` vs `0,27`, `p LR = <0,001`), fondateur/héritier (`R² = 0,33` vs `0,10`, `p LR = <0,001`), passage public (`p LR = <0,001`), carrière internationale (`p LR = <0,001`) et Grande École marocaine (`p LR = <0,001`). À l'inverse, `sector` domine nettement pour `ops/ingénierie` (`p LR(sect.|act.) = <0,001`).
- **Percée des Grandes Écoles marocaines** — panel complet (`CA p = <0,001`, `OR/décennie = 1,68`, `p cluster = 0,002`) vs périmètre constant pré-2008 (`CA p = 0,003`, `OR/décennie = 1,46`, `p cluster = 0,025`).
- **Hausse du passage conseil / IB chez les CEO** — panel complet (`CA p = 0,003`, `OR/décennie = 1,79`, `p cluster = <0,001`) vs périmètre constant pré-2008 (`CA p = 0,007`, `OR/décennie = 1,85`, `p cluster = <0,001`).
- **La longévité du mandat dépend fortement du mode d'accession** : test log-rank 4 groupes (`chi2 = 88,52`, `p = <0,001` sur tous mandats datés ; `chi2 = 41,57`, `p = <0,001` sur entrants `>= 2000`).
- **Écarts de survie par régime de propriété (3 régimes)** : `chi2 = 36,75`, `p = <0,001` (tous mandats datés) vs `chi2 = 20,28`, `p = <0,001` (contrôle sans troncature gauche `>= 2000`).
- **Écart Grande École marocaine (CEO vs N-1)** : Top 25 CEO `4,0 %` vs N-1 `31,7 %` — Fisher `p = 0,003` (Spec A appariée), `p = 0,003` (Spec B MASI élargi), `p = 0,005` (Spec C hors `sonasid`/`cosumar`).
- **Écart Grande École française (CEO vs N-1)** : Top 25 CEO `52,0 %` vs N-1 `30,0 %` — Fisher `p = 0,040` (Spec A appariée), `p = 0,061` (Spec B MASI élargi), `p = 0,030` (Spec C hors `sonasid`/`cosumar`).
- **Exclusion de `legal_hr` au poste de CEO** : Top 25 CEO `0,0 %` vs N-1 `14,6 %` — Fisher `p = 0,048` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,046` (Spec C hors `sonasid`/`cosumar`).
- **Effet multivarié Firth `ma_ge` (Spec A)** : `OR = 0,13`, `p PLRT = 0,005`.

### B. Résultats fragiles, sensibles ou non significatifs
- **Recul des Grandes Écoles françaises** — panel complet (`CA p = 0,005`, `OR/décennie = 0,82`, `p cluster = 0,062`) vs périmètre constant pré-2008 (`CA p = 0,034`, `OR/décennie = 0,87`, `p cluster = 0,234`).
- **Féminisation des nominations CEO** — panel complet (`CA p = <0,001`, `OR/décennie = 2,21`, `p cluster = 0,042`) vs périmètre constant pré-2008 (`CA p = 0,009`, `OR/décennie = 1,78`, `p cluster = 0,182`).
- **Paradoxe conseil / IB (N-1 > CEO)** : Top 25 CEO `8,0 %` vs N-1 `26,4 %` — Fisher `p = 0,066` (Spec A appariée), `p = 0,005` (Spec B MASI élargi), `p = 0,066` (Spec C hors `sonasid`/`cosumar`).
- **Sous-représentation des femmes au sommet vs N-1** : Top 25 CEO `8,0 %` vs N-1 `23,4 %` — Fisher `p = 0,113` (Spec A appariée), `p = <0,001` (Spec B MASI élargi), `p = 0,255` (Spec C hors `sonasid`/`cosumar`).

### C. Pistes inattendues de l'exploration libre
- **La majorité des femmes CEO en 2026 dirigent hors du MASI** : **`16 / 20`** femmes CEO (`80,0 %`) sont à la tête d'EEP, de groupes familiaux non cotés ou de filiales étrangères, contre seulement **`4`** dans l'indice MASI. Parmi les seuls managers méritocratiques (hors État/famille) : `6/62 vs 2/48` (Fisher `p = 0,462`) ; parmi les `20` femmes, État/famille représente `10/16 vs 2/4` (Fisher `p = 1,000`).
- **Contrôle générationnel (`cohort_grad_proxy`, Spec A à échantillon constant `n = 83`)** : `cohort_grad_dec` (+10 ans plus jeune) affiche `OR = 0,25` (`p PLRT = <0,001`) ; avant → après ajout de l'âge : `ma_ge` `OR = 0,16 → 0,27` (`p = 0,023 → 0,150`), `cons_stint` `OR = 0,18 → 0,40` (`p = 0,005 → 0,156`).
- **Âge à la prise de poste CEO (`2000–2026`, proxy `implied_birth_year`)** : différenciation nette selon le mode d'accession (Kruskal-Wallis `H = 29,16`, `p = <0,001`), corrélation temporelle globale `rho = 0,329` (`p = <0,001`, `n = 247`) ; contrôle **entrants `>= 2000` hors fondateurs/héritiers** : `rho = 0,165` (`p = 0,023`, `n = 189`).
- **L'opacité biographique dépend du régime, pas de la taille** : la corrélation de Spearman entre `log10(CA)` et `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` est non significative (`rho = -0,048`, `p = 0,504`), de même que celle avec `moniste_dissocie` (`rho = 0,111`, `p = 0,124`).
- **Réseau des élites : forte homophilie de circulation, fort ancrage dans quelques incubateurs** : parmi les **`43`** dirigeants multi-mandats, **`61,5 %`** des `52` transitions chronologiques restent dans le même régime de propriété (assortativité `r = 0,297`, modularité `Q = 0,817`), et le graphe projeté des `742` employeurs antérieurs nettoyés présente une modularité `Q = 0,447`.
- **Re-concentration scolaire plutôt que diversification (2000–2026)** : sur le panel, l'indice HHI des écoles passe de `547` (`2000–2007`, dominée par Ponts/X/Mines Paris) à **`698`** (`2021–2026`, polarisée autour d'EMI Rabat et CentraleSupélec).
- **Effet architecture de gouvernance** : sur `231` entreprises actives en 2026, le modèle **`moniste_dissocie`** domine (`98`), devant **`moniste_cumule`** (`80`), tandis que le modèle **`dualiste`** devient résiduel (`15` sociétés actives) après les bascules documentées dans `signals.jsonl` (`208` signaux).

---

## 1. Actionnariat contre secteur en 2026 (`n = 226` mandats / `219` uniques)

*Tableaux complets :* [m1_profiles_by_regime.csv](tables/m1_profiles_by_regime.csv), [m1_ownership_vs_sector_tests.csv](tables/m1_ownership_vs_sector_tests.csv), [m1_eep_substrata.csv](tables/m1_eep_substrata.csv).

### 1.1 Profils des CEO courants par `ownership_regime` (couverture explicite)
| ownership_regime | stratum_type | n_mandates | school_cov_n | school_cov_pct | fr_ge_pct | ma_ge_pct | family_or_founder_pct | state_appointment_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| listed_private | main_test | 65 | 58 | 89,2 | 43,1 | 15,5 | 46,2 | 0,00 | 19,4 | 8,30 | 57,1 | 4,60 |
| eep_public | main_test | 40 | 35 | 87,5 | 37,1 | 42,9 | 0,00 | 92,5 | 90,0 | 14,7 | 45,2 | 15,0 |
| unlisted_family | main_test | 60 | 34 | 56,7 | 55,9 | 8,80 | 61,8 | 0,00 | 22,5 | 13,9 | 71,9 | 10,0 |
| foreign_subsidiary | main_test | 54 | 37 | 68,5 | 43,2 | 10,8 | 2,10 | 2,10 | 25,0 | 15,8 | 94,6 | 7,40 |
| mixed_state_private | small_descriptive | 3 | 1 | 33,3 | 0,00 | 0,00 | 0,00 | 0,00 | 50,0 | 0,00 | 0,00 | 33,3 |
| mutual_or_cooperative | small_descriptive | 4 | 2 | 50,0 | 0,00 | 0,00 | 0,00 | 33,3 | 50,0 | 66,7 | 0,00 | 0,00 |
| ALL | all | 226 | 167 | 73,9 | 43,7 | 18,6 | 30,4 | 18,2 | 38,6 | 13,1 | 66,2 | 8,80 |

### 1.2 Duel `ownership_regime` (4 régimes principaux) vs `sector` regroupé
| label | n_obs | cramer_v_own_corr | cramer_v_sec_corr | mcfadden_r2_own | mcfadden_r2_sec | mcfadden_r2_both | p_lr_own_given_sec | p_lr_sec_given_own | dominant_predictor |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 164 | 0,00 | 0,13 | 0,01 | 0,05 | 0,07 | 0,328 | 0,158 | sector |
| Grande École marocaine | 164 | 0,30 | 0,15 | 0,10 | 0,08 | 0,23 | <0,001 | 0,010 | ownership |
| Fondateur ou héritier familial | 208 | 0,56 | 0,28 | 0,33 | 0,10 | 0,41 | <0,001 | 0,024 | ownership |
| Nomination publique | 208 | 0,93 | 0,45 | 0,84 | 0,27 | 0,91 | <0,001 | 0,153 | ownership |
| Passage secteur public / EEP | 162 | 0,60 | 0,40 | 0,29 | 0,17 | 0,35 | <0,001 | 0,259 | ownership |
| Passage conseil / IB | 149 | 0,00 | 0,19 | 0,01 | 0,14 | 0,16 | 0,511 | 0,071 | sector |
| Carrière internationale | 149 | 0,36 | 0,27 | 0,14 | 0,11 | 0,21 | <0,001 | 0,121 | ownership |
| Femme (genre F) | 219 | 0,05 | 0,10 | 0,03 | 0,10 | 0,15 | 0,078 | 0,067 | sector |
| Fonction ops / ingénierie | 208 | 0,21 | 0,42 | 0,05 | 0,23 | 0,26 | 0,055 | <0,001 | sector |

### 1.3 Hétérogénéité interne des `eep_public` (cotés MASI vs marchands vs agences publiques)
| eep_substratum | n_mandates | entities | school_cov_n | fr_ge_pct | ma_ge_pct | public_stint_pct | consulting_ib_pct | intl_career_pct | female_n | female_pct | mean_score10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| eep_listed_masi | 2 | cih_bank;marsa_maroc | 2 | 50,0 | 0,00 | 50,0 | 0,00 | 50,0 | 0 | 0,00 | 0,92 |
| eep_unlisted_commercial | 32 | 32 entités | 28 | 35,7 | 46,4 | 93,8 | 19,2 | 50,0 | 5 | 15,6 | 0,85 |
| eep_public_agency | 6 | amdl;amee;cmr;cnss;marchica_med;sonarges | 5 | 40,0 | 40,0 | 83,3 | 0,00 | 20,0 | 1 | 16,7 | 0,85 |
| ALL_EEP | 40 | 40 entités | 35 | 37,1 | 42,9 | 90,0 | 14,7 | 45,2 | 6 | 15,0 | 0,85 |

*Note :* agence publique active actuellement vacante exclue du compte mandats : `agence_bouregreg`.

---

## 2. Dynamique 2000–2026, effet de composition et survie (`n = 390` mandats panel)

*Tableaux complets :* [m2_cohorts_full_vs_constant.csv](tables/m2_cohorts_full_vs_constant.csv), [m2_cohort_trends.csv](tables/m2_cohort_trends.csv), [m2_moroccan_schools_by_regime.csv](tables/m2_moroccan_schools_by_regime.csv), [m2_km_survival_summary.csv](tables/m2_km_survival_summary.csv), [m2_logrank_tests.csv](tables/m2_logrank_tests.csv).

### 2.1 Cohortes de nomination : panel complet vs périmètre constant (`n = 112` entreprises actives dès ≤ 2007)
**Panel complet :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 65 | 83,1 | 9,30 | 57,4 | 3,70 | 1,50 | 0,00 | 16,9 | 30,8 |
| 2000-2007 | 92 | 92,4 | 8,20 | 70,6 | 7,10 | 1,10 | 9,40 | 48,9 | 32,6 |
| 2008-2015 | 88 | 88,6 | 16,7 | 56,4 | 9,00 | 2,30 | 13,9 | 43,2 | 29,5 |
| 2016-2020 | 58 | 87,9 | 23,5 | 43,1 | 19,6 | 8,60 | 12,8 | 50,0 | 15,5 |
| 2021-2026 | 85 | 77,6 | 30,3 | 45,5 | 15,2 | 10,6 | 16,7 | 47,1 | 36,5 |

**Périmètre constant pré-2008 (hors SRM 2024–2025 et créations/IPO post-2007) :**
| cohort | n_mandates | school_cov_pct | ma_ge_pct | fr_ge_pct | intl_pct | female_pct | cons_ib_pct | acc_salaried_pct | acc_state_pct |
|---|---|---|---|---|---|---|---|---|---|
| <2000 | 65 | 83,1 | 9,30 | 57,4 | 3,70 | 1,50 | 0,00 | 16,9 | 30,8 |
| 2000-2007 | 92 | 92,4 | 8,20 | 70,6 | 7,10 | 1,10 | 9,40 | 48,9 | 32,6 |
| 2008-2015 | 66 | 87,9 | 17,2 | 55,2 | 8,60 | 1,50 | 11,9 | 45,5 | 24,2 |
| 2016-2020 | 43 | 88,4 | 21,1 | 47,4 | 21,1 | 7,00 | 8,80 | 48,8 | 11,6 |
| 2021-2026 | 62 | 77,4 | 25,0 | 47,9 | 18,8 | 8,10 | 16,4 | 56,5 | 21,0 |

### 2.2 Tests de tendance (Cochran-Armitage + logit continu par décennie, SE clusterisées)
| scope | variable | label | n_obs | ca_z | ca_p | logit_or_per_decade | logit_p_cluster |
|---|---|---|---|---|---|---|---|
| full_panel | ma_ge_known | Grande École marocaine | 334 | 3,93 | <0,001 | 1,68 | 0,002 |
| full_panel | fr_ge_known | Grande École française | 334 | -2,79 | 0,005 | 0,82 | 0,062 |
| full_panel | intl_known | Diplôme international | 334 | 2,77 | 0,006 | 1,82 | 0,003 |
| full_panel | female_f | Femme (genre F) | 388 | 3,42 | <0,001 | 2,21 | 0,042 |
| full_panel | cons_known | Passage conseil / IB | 343 | 2,95 | 0,003 | 1,79 | <0,001 |
| full_panel | is_salaried_acc | Accession manager salarié | 388 | 2,92 | 0,003 | 1,34 | 0,002 |
| full_panel | is_state_acc | Accession nomination publique | 388 | -0,06 | 0,950 | 1,03 | 0,763 |
| full_panel | is_fam_acc | Accession fondateur/héritier | 388 | -5,64 | <0,001 | 0,42 | <0,001 |
| constant_perimeter_pre2008 | ma_ge_known | Grande École marocaine | 283 | 2,93 | 0,003 | 1,46 | 0,025 |
| constant_perimeter_pre2008 | fr_ge_known | Grande École française | 283 | -2,12 | 0,034 | 0,87 | 0,234 |
| constant_perimeter_pre2008 | intl_known | Diplôme international | 283 | 3,17 | 0,002 | 1,99 | 0,002 |
| constant_perimeter_pre2008 | female_f | Femme (genre F) | 328 | 2,61 | 0,009 | 1,78 | 0,182 |
| constant_perimeter_pre2008 | cons_known | Passage conseil / IB | 293 | 2,71 | 0,007 | 1,85 | <0,001 |
| constant_perimeter_pre2008 | is_salaried_acc | Accession manager salarié | 328 | 3,83 | <0,001 | 1,49 | <0,001 |
| constant_perimeter_pre2008 | is_state_acc | Accession nomination publique | 328 | -2,27 | 0,023 | 0,85 | 0,087 |
| constant_perimeter_pre2008 | is_fam_acc | Accession fondateur/héritier | 328 | -5,32 | <0,001 | 0,39 | <0,001 |

### 2.3 Percée des Grandes Écoles marocaines ventilée par régime
| segment | cohort | n_mandates | school_cov_n | ma_ge_n | ma_ge_pct | fr_ge_n | fr_ge_pct |
|---|---|---|---|---|---|---|---|
| eep_public | <2000 | 17 | 13 | 1 | 7,70 | 7 | 53,8 |
| eep_public | 2000-2007 | 32 | 31 | 4 | 12,9 | 21 | 67,7 |
| eep_public | 2008-2015 | 31 | 27 | 9 | 33,3 | 11 | 40,7 |
| eep_public | 2016-2020 | 12 | 10 | 5 | 50,0 | 3 | 30,0 |
| eep_public | 2021-2026 | 34 | 30 | 12 | 40,0 | 14 | 46,7 |
| eep_public | TREND_CA | 111 | 111 | 31 | 2,97 | 0 | 0,00 |
| listed_private_masi | <2000 | 35 | 30 | 4 | 13,3 | 14 | 46,7 |
| listed_private_masi | 2000-2007 | 28 | 27 | 2 | 7,40 | 22 | 81,5 |
| listed_private_masi | 2008-2015 | 27 | 24 | 4 | 16,7 | 11 | 45,8 |
| listed_private_masi | 2016-2020 | 29 | 27 | 3 | 11,1 | 15 | 55,6 |
| listed_private_masi | 2021-2026 | 31 | 23 | 8 | 34,8 | 11 | 47,8 |
| listed_private_masi | TREND_CA | 131 | 131 | 21 | 1,88 | 0 | 0,06 |
| top25_masi | <2000 | 16 | 15 | 0 | 0,00 | 11 | 73,3 |
| top25_masi | 2000-2007 | 21 | 19 | 0 | 0,00 | 16 | 84,2 |
| top25_masi | 2008-2015 | 17 | 16 | 1 | 6,20 | 10 | 62,5 |
| top25_masi | 2016-2020 | 18 | 17 | 3 | 17,6 | 8 | 47,1 |
| top25_masi | 2021-2026 | 18 | 17 | 3 | 17,6 | 6 | 35,3 |
| top25_masi | TREND_CA | 84 | 84 | 7 | 2,50 | 0 | 0,01 |
| foreign_subsidiary | <2000 | 10 | 8 | 0 | 0,00 | 7 | 87,5 |
| foreign_subsidiary | 2000-2007 | 18 | 16 | 0 | 0,00 | 10 | 62,5 |
| foreign_subsidiary | 2008-2015 | 21 | 19 | 0 | 0,00 | 15 | 78,9 |
| foreign_subsidiary | 2016-2020 | 14 | 11 | 2 | 18,2 | 3 | 27,3 |
| foreign_subsidiary | 2021-2026 | 18 | 12 | 0 | 0,00 | 5 | 41,7 |
| foreign_subsidiary | TREND_CA | 66 | 66 | 2 | 1,08 | 0 | 0,28 |

### 2.4 Durées de mandat : Kaplan-Meier (censure à droite au `2026-12-30`) et sensibilité entrants ≥ 2000
| sample | factor | group | n | events_ended | censored_2026 | median_years | median_ci_lo | median_ci_hi | surv_5y_pct | surv_10y_pct | rmst_15y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_dated_panel | overall | ALL | 388 | 265 | 123 | 7,07 | 6,33 | 8,67 | 61,3 | 41,6 | 8,41 |
| all_dated_panel | ownership_regime | eep_public | 126 | 86 | 40 | 6,58 | 5,63 | 7,63 | 62,6 | 35,6 | 7,95 |
| all_dated_panel | ownership_regime | foreign_subsidiary | 81 | 67 | 14 | 4,50 | 3,42 | 5,50 | 40,3 | 25,2 | 6,23 |
| all_dated_panel | ownership_regime | listed_private | 169 | 104 | 65 | 11,7 | 8,41 | 16,5 | 69,5 | 54,3 | 9,79 |
| all_dated_panel | ownership_regime | mixed_state_private | 10 | 8 | 2 | 6,01 | 3,92 | 7,25 | 62,5 | 12,5 | 6,22 |
| all_dated_panel | accession_group | founder_or_family_heir | 50 | 20 | 30 | 36,5 | 33,0 | 61,9 | 91,7 | 84,9 | 13,4 |
| all_dated_panel | accession_group | salaried_manager | 163 | 115 | 48 | 6,33 | 4,78 | 8,83 | 55,3 | 37,4 | 7,89 |
| all_dated_panel | accession_group | state_appointment | 116 | 78 | 38 | 7,04 | 6,42 | 9,97 | 66,8 | 38,8 | 8,37 |
| all_dated_panel | accession_group | foreign_parent_transfer | 59 | 52 | 7 | 4,48 | 3,21 | 5,08 | 39,5 | 18,2 | 5,34 |
| entrants_2000_plus | overall | ALL | 323 | 217 | 106 | 5,92 | 4,95 | 7,00 | 55,3 | 33,7 | 7,50 |
| entrants_2000_plus | ownership_regime | eep_public | 109 | 69 | 40 | 6,61 | 4,76 | 8,67 | 59,7 | 35,7 | 7,89 |
| entrants_2000_plus | ownership_regime | foreign_subsidiary | 71 | 57 | 14 | 4,02 | 3,21 | 4,66 | 33,9 | 17,4 | 5,37 |
| entrants_2000_plus | ownership_regime | listed_private | 131 | 83 | 48 | 6,69 | 5,42 | 10,0 | 62,0 | 41,6 | 8,34 |
| entrants_2000_plus | ownership_regime | mixed_state_private | 10 | 8 | 2 | 6,01 | 3,92 | 7,25 | 62,5 | 12,5 | 6,22 |
| entrants_2000_plus | accession_group | founder_or_family_heir | 21 | 7 | 14 | — | 10,0 | — | 79,4 | 65,0 | 11,5 |
| entrants_2000_plus | accession_group | salaried_manager | 152 | 104 | 48 | 6,01 | 4,70 | 8,25 | 54,6 | 34,9 | 7,60 |
| entrants_2000_plus | accession_group | state_appointment | 96 | 58 | 38 | 7,04 | 5,63 | 10,4 | 64,4 | 38,4 | 8,26 |
| entrants_2000_plus | accession_group | foreign_parent_transfer | 54 | 48 | 6 | 3,75 | 3,00 | 4,75 | 33,3 | 11,7 | 4,64 |

**Tests log-rank Mantel-Haenszel :**
| sample | factor | comparison | n | chi2 | dof | p_value |
|---|---|---|---|---|---|---|
| all_dated_panel | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 376 | 36,7 | 2 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs eep_public | 295 | 15,0 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | listed_private vs foreign_subsidiary | 250 | 31,6 | 1 | <0,001 |
| all_dated_panel | ownership_regime_pair | eep_public vs foreign_subsidiary | 207 | 3,27 | 1 | 0,070 |
| all_dated_panel | accession_group_4way | 4 grouped accession modes | 388 | 88,5 | 3 | <0,001 |
| entrants_2000_plus | ownership_regime_3main | listed_private vs eep_public vs foreign_subsidiary | 311 | 20,3 | 2 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs eep_public | 240 | 0,27 | 1 | 0,603 |
| entrants_2000_plus | ownership_regime_pair | listed_private vs foreign_subsidiary | 202 | 18,3 | 1 | <0,001 |
| entrants_2000_plus | ownership_regime_pair | eep_public vs foreign_subsidiary | 180 | 12,1 | 1 | <0,001 |
| entrants_2000_plus | accession_group_4way | 4 grouped accession modes | 323 | 41,6 | 3 | <0,001 |

---

## 3. Le passage de la dernière marche (`COMEX_N1` vs `CEO`)

*Tableaux complets :* [m3_n1_vs_ceo_bivariate.csv](tables/m3_n1_vs_ceo_bivariate.csv), [m3_firth_and_lpm_models.csv](tables/m3_firth_and_lpm_models.csv), [m3_gender_functional_ceiling.csv](tables/m3_gender_functional_ceiling.csv), [m3_consulting_paradox.csv](tables/m3_consulting_paradox.csv).

### 3.1 Comparaison bivariée et tests exacts de Fisher (3 spécifications)
**Spec A — Top 25 MASI apparié (`25` CEO vs `158` N-1) :**
| label | ceo_k | ceo_n | ceo_pct | n1_k | n1_n | n1_pct | diff_pp | odds_ratio | fisher_p |
|---|---|---|---|---|---|---|---|---|---|
| Grande École française | 13 | 25 | 52,0 | 36 | 120 | 30,0 | 22,0 | 2,53 | 0,040 |
| Grande École marocaine | 1 | 25 | 4,00 | 38 | 120 | 31,7 | -27,7 | 0,09 | 0,003 |
| Diplôme international | 6 | 25 | 24,0 | 13 | 120 | 10,8 | 13,2 | 2,60 | 0,100 |
| Femme (genre F) | 2 | 25 | 8,00 | 37 | 158 | 23,4 | -15,4 | 0,28 | 0,113 |
| Passage conseil / IB | 2 | 25 | 8,00 | 32 | 121 | 26,4 | -18,4 | 0,24 | 0,066 |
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
| Grande École française | 13 | 23 | 56,5 | 36 | 117 | 30,8 | 25,8 | 2,92 | 0,030 |
| Grande École marocaine | 1 | 23 | 4,30 | 37 | 117 | 31,6 | -27,3 | 0,10 | 0,005 |
| Diplôme international | 6 | 23 | 26,1 | 12 | 117 | 10,3 | 15,8 | 3,09 | 0,080 |
| Femme (genre F) | 2 | 23 | 8,70 | 30 | 140 | 21,4 | -12,7 | 0,35 | 0,255 |
| Passage conseil / IB | 2 | 23 | 8,70 | 32 | 118 | 27,1 | -18,4 | 0,26 | 0,066 |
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
| firth_logit_cc | 124 | 25 | True | intercept | -0,34 | 0,71 | 0,32 | 1,60 | — | PLRT |
| firth_logit_cc | 124 | 25 | True | female_f | -0,92 | 0,40 | 0,09 | 1,74 | 0,111 | PLRT |
| firth_logit_cc | 124 | 25 | True | fr_ge | 0,19 | 1,21 | 0,44 | 3,30 | 0,225 | PLRT |
| firth_logit_cc | 124 | 25 | True | ma_ge | -2,05 | 0,13 | 0,02 | 0,77 | 0,005 | PLRT |
| firth_logit_cc | 124 | 25 | True | cons_stint | -1,87 | 0,15 | 0,04 | 0,64 | 0,001 | PLRT |
| firth_logit_cc | 124 | 25 | True | pub_stint | -0,35 | 0,70 | 0,20 | 2,45 | 0,254 | PLRT |
| firth_logit_cc | 124 | 25 | True | fn_legal_hr | -2,34 | 0,10 | 0,01 | 1,74 | 0,023 | PLRT |
| firth_logit_full | 183 | 25 | True | intercept | -1,98 | 0,14 | 0,07 | 0,25 | — | PLRT |
| firth_logit_full | 183 | 25 | True | female_f | -0,58 | 0,56 | 0,14 | 2,22 | 0,189 | PLRT |
| firth_logit_full | 183 | 25 | True | fr_ge_obs | 1,13 | 3,08 | 1,30 | 7,31 | 0,005 | PLRT |
| firth_logit_full | 183 | 25 | True | legal_hr_obs | -1,76 | 0,17 | 0,01 | 2,99 | 0,089 | PLRT |
| lpm_firm_fe | 124 | 25 | True | intercept | 0,36 | — | 0,22 | 0,50 | <0,001 | OLS_cluster |
| lpm_firm_fe | 124 | 25 | True | female_f | -0,07 | — | -0,22 | 0,08 | 0,368 | OLS_cluster |
| lpm_firm_fe | 124 | 25 | True | fr_ge | 0,15 | — | -0,09 | 0,38 | 0,217 | OLS_cluster |
| lpm_firm_fe | 124 | 25 | True | ma_ge | -0,17 | — | -0,36 | 0,02 | 0,074 | OLS_cluster |
| lpm_firm_fe | 124 | 25 | True | cons_stint | -0,27 | — | -0,53 | -0,01 | 0,039 | OLS_cluster |
| lpm_firm_fe | 124 | 25 | True | pub_stint | -0,03 | — | -0,35 | 0,29 | 0,855 | OLS_cluster |
| lpm_firm_fe | 124 | 25 | True | fn_legal_hr | -0,26 | — | -0,43 | -0,09 | 0,003 | OLS_cluster |

### 3.2b Contrôle générationnel à échantillon constant (`m3_generational_firth.csv`)
*Proxy en mémoire uniquement (`cohort_grad_proxy = graduation_year` sinon `birth_year + 23`, centré-réduit `(proxy - 1995) / 10` = par décennie plus jeune ; jamais écrit dans les CSV).* **Spec A (`firth_gen_sub_*` & `firth_gen_broad_*`) :**
| model | n | events | converged | term | coef | odds_ratio | ci_low | ci_high | p_value | p_type |
|---|---|---|---|---|---|---|---|---|---|---|
| firth_gen_sub_no_age | 83 | 20 | True | intercept | -0,30 | 0,74 | 0,27 | 2,05 | — | PLRT |
| firth_gen_sub_no_age | 83 | 20 | True | female_f | -0,46 | 0,63 | 0,12 | 3,23 | 0,369 | PLRT |
| firth_gen_sub_no_age | 83 | 20 | True | fr_ge | 0,32 | 1,38 | 0,41 | 4,63 | 0,264 | PLRT |
| firth_gen_sub_no_age | 83 | 20 | True | ma_ge | -1,85 | 0,16 | 0,02 | 1,04 | 0,023 | PLRT |
| firth_gen_sub_no_age | 83 | 20 | True | cons_stint | -1,73 | 0,18 | 0,04 | 0,78 | 0,005 | PLRT |
| firth_gen_sub_no_age | 83 | 20 | True | pub_stint | 0,03 | 1,03 | 0,22 | 4,76 | 0,487 | PLRT |
| firth_gen_sub_no_age | 83 | 20 | True | fn_legal_hr | -2,06 | 0,13 | 0,01 | 2,54 | 0,065 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | intercept | -0,95 | 0,39 | 0,11 | 1,39 | — | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | female_f | 0,21 | 1,23 | 0,21 | 7,44 | 0,672 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | fr_ge | 0,55 | 1,73 | 0,43 | 6,93 | 0,249 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | ma_ge | -1,29 | 0,27 | 0,04 | 1,94 | 0,150 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | cons_stint | -0,93 | 0,40 | 0,08 | 1,94 | 0,156 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | pub_stint | -0,91 | 0,40 | 0,06 | 2,88 | 0,315 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | fn_legal_hr | -1,60 | 0,20 | 0,01 | 4,52 | 0,237 | PLRT |
| firth_gen_sub_with_age | 83 | 20 | True | cohort_grad_dec | -1,37 | 0,25 | 0,10 | 0,63 | <0,001 | PLRT |
| firth_gen_broad_no_age | 100 | 20 | True | intercept | -0,96 | 0,38 | 0,16 | 0,94 | — | PLRT |
| firth_gen_broad_no_age | 100 | 20 | True | female_f | -0,27 | 0,76 | 0,16 | 3,53 | 0,406 | PLRT |
| firth_gen_broad_no_age | 100 | 20 | True | fr_ge_obs | 0,31 | 1,36 | 0,45 | 4,09 | 0,223 | PLRT |
| firth_gen_broad_no_age | 100 | 20 | True | ma_ge_obs | -1,67 | 0,19 | 0,03 | 1,18 | 0,032 | PLRT |
| firth_gen_broad_no_age | 100 | 20 | True | legal_hr_obs | -1,83 | 0,16 | 0,01 | 2,90 | 0,094 | PLRT |
| firth_gen_broad_with_age | 100 | 20 | True | intercept | -1,60 | 0,20 | 0,06 | 0,64 | — | PLRT |
| firth_gen_broad_with_age | 100 | 20 | True | female_f | 0,51 | 1,67 | 0,30 | 9,19 | 0,495 | PLRT |
| firth_gen_broad_with_age | 100 | 20 | True | fr_ge_obs | 0,57 | 1,77 | 0,47 | 6,63 | 0,213 | PLRT |
| firth_gen_broad_with_age | 100 | 20 | True | ma_ge_obs | -1,31 | 0,27 | 0,04 | 1,84 | 0,125 | PLRT |
| firth_gen_broad_with_age | 100 | 20 | True | legal_hr_obs | -1,61 | 0,20 | 0,01 | 3,95 | 0,200 | PLRT |
| firth_gen_broad_with_age | 100 | 20 | True | cohort_grad_dec | -1,41 | 0,24 | 0,11 | 0,55 | <0,001 | PLRT |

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
| by_function | legal_hr | 1 | 19 | 5,30 | 0 | 0 | — |
| by_function | strategy_consulting | 5 | 9 | 55,6 | 2 | 2 | 100,0 |
| by_function | commercial_marketing | 5 | 23 | 21,7 | 0 | 4 | 0,00 |
| by_function | operations_engineering | 1 | 28 | 3,60 | 0 | 15 | 0,00 |
| by_function | finance_audit | 13 | 29 | 44,8 | 4 | 15 | 26,7 |
| by_function | general_management | 7 | 13 | 53,8 | 0 | 19 | 0,00 |
| by_start_cohort | <2015 | 8 | 17 | 47,1 | 6 | 105 | 5,70 |
| by_start_cohort | 2015-2020 | 6 | 33 | 18,2 | 8 | 41 | 19,5 |
| by_start_cohort | 2021-2026 | 17 | 51 | 33,3 | 7 | 42 | 16,7 |
| by_start_cohort | date_inconnue | 1 | 20 | 5,00 | 0 | 0 | — |
| birth_year_summary | COMEX_N1 | 12 | 51 | 1971,9 | 36 | 158 | 1974,6 |
| birth_year_summary | CEO_Top25 | 0 | 15 | 1959,9 | 15 | 25 | — |
| birth_year_summary | CEO_MASI | 2 | 41 | 1964,6 | 39 | 81 | 1972,0 |
| cohort_grad_proxy_summary | COMEX_N1 | 22 | 80 | 1997,0 | 50 | 158 | 1999,5 |
| cohort_grad_proxy_summary | CEO_Top25 | 2 | 20 | 1986,5 | 18 | 25 | 1997,0 |
| cohort_grad_proxy_summary | CEO_MASI | 5 | 55 | 1990,0 | 49 | 81 | 2004,0 |

---

## 4. Réseaux, incubateurs et circulation des élites (`networkx`)

*Tableaux complets :* [m4_revolving_door_centralities.csv](tables/m4_revolving_door_centralities.csv), [m4_regime_transition_matrix.csv](tables/m4_regime_transition_matrix.csv), [m4_incubator_network.csv](tables/m4_incubator_network.csv), [m4_incubators_consolidated.csv](tables/m4_incubators_consolidated.csv), [m4_communities.csv](tables/m4_communities.csv).

- **Graphe de circulation inter-entreprises (2000–2026)** : `43` dirigeants multi-mandats | `61` entreprises, `55` arêtes | `18` composantes connexes (composante géante : **`18`** entreprises) | assortativité par régime : **`0,297`** | modularité : **`0,817`** | transitions intra-régime : **`61,5 %`** (`n = 52`).
- **Graphe biparti des incubateurs (`prior_key_employers` nettoyés)** : `452` individus, `742` employeurs distincts | projection (degré ≥ 3) : `71` incubateurs, `158` liens, modularité : **`0,447`**.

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
| CDG | 23 | 2 | 0,39 | eep_public | 0,13 | 2 |
| OCP | 19 | 5 | 1,47 | listed_private | 0,11 | 4 |
| BMCI | 15 | 4 | 1,08 | eep_public | 0,09 | 3 |
| ONA | 14 | 4 | 1,12 | listed_private | 0,13 | 2 |
| Ministère des Finances | 13 | 4 | 0,94 | eep_public | 0,11 | 2 |
| Procter & Gamble | 12 | 4 | 1,12 | foreign_subsidiary | 0,10 | 2 |
| Crédit du Maroc | 11 | 3 | 0,92 | eep_public | 0,05 | 3 |
| Société Générale | 11 | 3 | 0,86 | listed_private | 0,04 | 3 |
| Attijariwafa Bank | 11 | 5 | 1,29 | listed_private | 0,05 | 3 |
| BNP Paribas | 11 | 4 | 1,16 | listed_private | 0,02 | 3 |
| Bank of Africa | 10 | 5 | 1,42 | listed_private | 0,05 | 3 |
| BCP | 8 | 4 | 1,25 | mixed_state_private | 0,00 | 2 |
| Royal Air Maroc | 8 | 3 | 0,97 | eep_public | 0,02 | 2 |
| Ministère de l'Intérieur | 8 | 1 | 0,00 | eep_public | 0,01 | 5 |
| CFG Bank | 7 | 4 | 1,15 | listed_private | 0,07 | 1 |
| Ministère du Commerce et de l'Industrie | 7 | 2 | 0,60 | eep_public | 0,02 | 2 |
| LafargeHolcim | 7 | 4 | 1,28 | foreign_subsidiary | 0,00 | 1 |
| Société Générale Maroc | 6 | 2 | 0,64 | listed_private | 0,00 | 3 |

### 4.3b Top 15 des incubateurs consolidés par groupe mère (`650` groupes, projection degré ≥ 3 : `66` groupes, `160` liens, modularité `Q = 0,417`)
| incubator_group | n_alumni | n_sub_entities | n_regimes_reached | regime_entropy | dominant_regime | proj_betweenness | community_id |
|---|---|---|---|---|---|---|---|
| CDG (groupe) | 28 | 8 | 3 | 0,49 | eep_public | 0,09 | 3 |
| BNP Paribas / BMCI (groupe) | 27 | 10 | 4 | 0,98 | listed_private | 0,08 | 1 |
| Attijariwafa / Wafa (groupe) | 21 | 11 | 5 | 1,07 | listed_private | 0,09 | 1 |
| OCP (groupe) | 20 | 2 | 5 | 1,48 | eep_public | 0,09 | 3 |
| ONA / SNI / Al Mada (groupe) | 18 | 3 | 4 | 1,17 | listed_private | 0,20 | 2 |
| Société Générale (groupe) | 17 | 4 | 3 | 0,92 | listed_private | 0,02 | 1 |
| Bank of Africa / BMCE (groupe) | 15 | 2 | 5 | 1,29 | listed_private | 0,06 | 1 |
| Ministère des Finances | 13 | 1 | 4 | 0,94 | eep_public | 0,07 | 3 |
| Procter & Gamble | 12 | 1 | 4 | 1,12 | foreign_subsidiary | 0,10 | 4 |
| Ministère de l'Équipement et des Transports (consolidé) | 12 | 4 | 1 | 0,00 | eep_public | 0,02 | 5 |
| Crédit du Maroc | 11 | 1 | 3 | 0,92 | eep_public | 0,03 | 1 |
| LafargeHolcim (groupe) | 11 | 8 | 4 | 1,03 | foreign_subsidiary | 0,00 | 5 |
| BCP (groupe) | 10 | 3 | 5 | 1,42 | listed_private | 0,00 | 7 |
| Saham (groupe) | 10 | 4 | 2 | 0,61 | listed_private | 0,03 | 4 |
| CFG Bank (groupe) | 9 | 3 | 4 | 1,00 | listed_private | 0,04 | 7 |

### 4.4 Communautés détectées (modularité gloutonne)
| network | community_id | n_nodes | dominant_regime | regime_mix | sample_nodes |
|---|---|---|---|---|---|
| revolving_door_ceo | 1 | 10 | listed_private | listed_private:4;foreign_subsidiary:3;eep_public:3 | branoma;cih_bank;cosumar;credit_agricole_du_maroc;lesieur_cristal;managem;ocp_group;ona;sbm;smi |
| revolving_door_ceo | 2 | 5 | foreign_subsidiary | foreign_subsidiary:2;eep_public:1;listed_private:1;unlisted_family:1 | allianz_maroc;cnia_saada;cnss;saham_group;sanlam_maroc |
| revolving_door_ceo | 3 | 4 | listed_private | listed_private:2;foreign_subsidiary:1;mixed_state_private:1 | centrale_danone;cmt;maroc_leasing;wafa_assurance |
| revolving_door_ceo | 4 | 4 | eep_public | eep_public:4 | one;onee;onep;royal_air_maroc |
| revolving_door_ceo | 5 | 4 | eep_public | eep_public:3;foreign_subsidiary:1 | barid_al_maghrib;cdg_group;masen;totalenergies_marketing_maroc |
| revolving_door_ceo | 6 | 3 | foreign_subsidiary | foreign_subsidiary:1;eep_public:1;mixed_state_private:1 | bcp;fonds_mohammed_vi;maroc_telecom |
| revolving_door_ceo | 7 | 3 | listed_private | listed_private:2;unlisted_family:1 | atlantasanad;holmarcom;les_eaux_minerales_d_oulmes |
| revolving_door_ceo | 8 | 3 | foreign_subsidiary | foreign_subsidiary:2;eep_public:1 | longometal_afrique;sonasid;tanger_med_group |
| revolving_door_ceo | 9 | 3 | eep_public | eep_public:3 | agence_bouregreg;al_omrane;marchica_med |
| revolving_door_ceo | 10 | 2 | listed_private | listed_private:2 | attijariwafa_bank;bcm |
| revolving_door_ceo | 11 | 2 | listed_private | listed_private:2 | fenie_brossette;zellidja |
| revolving_door_ceo | 12 | 2 | listed_private | listed_private:2 | auto_nejma;vicenne |
| revolving_door_ceo | 13 | 2 | listed_private | listed_private:1;foreign_subsidiary:1 | maghrebail;risma |
| revolving_door_ceo | 14 | 2 | foreign_subsidiary | foreign_subsidiary:2 | holcim_maroc;lafarge_ciments |
| revolving_door_ceo | 15 | 2 | eep_public | eep_public:2 | marsa_maroc;odep |
| revolving_door_ceo | 16 | 2 | listed_private | listed_private:1;unlisted_family:1 | bank_of_africa;o_capital_group |
| revolving_door_ceo | 17 | 2 | listed_private | listed_private:1;unlisted_family:1 | sanam_holding;unimer |
| revolving_door_ceo | 18 | 2 | unlisted_family | unlisted_family:2 | safari_group;smeia |
| revolving_door_ceo | 19 | 2 | foreign_subsidiary | foreign_subsidiary:2 | sopriam;stellantis_maroc |
| revolving_door_ceo | 20 | 2 | listed_private | listed_private:1;unlisted_family:1 | best_financiere;label_vie |
| incubator_projection_deg3 | 1 | 17 | listed_private | listed_private:40;foreign_subsidiary:12;eep_public:10;unlisted_family:7;mixed_state_private:4 | LafargeHolcim;CFG Bank;Arthur Andersen;Saham Group;PwC;EY;Deloitte;FinanceCom;BCM;SNI / Al Mada |
| incubator_projection_deg3 | 2 | 16 | eep_public | eep_public:67;listed_private:26;foreign_subsidiary:12;unlisted_family:5;mixed_state_private:4 | CDG;ONA;Ministère des Finances;Procter & Gamble;BCP;Royal Air Maroc;Ministère du Commerce et de l'Industrie;CIH Bank;Ministère de l'Habitat et de l'Urbanisme;Agence pour l'Aménagement de la Vallée du Bouregreg |
| incubator_projection_deg3 | 3 | 13 | listed_private | listed_private:45;eep_public:35;foreign_subsidiary:8;unlisted_family:4;mixed_state_private:3 | BMCI;BNP Paribas;Société Générale;Attijariwafa Bank;Crédit du Maroc;Bank of Africa;Société Générale Maroc;BMCE Capital;Bourse de Casablanca;Suez |
| incubator_projection_deg3 | 4 | 13 | listed_private | listed_private:20;eep_public:18;foreign_subsidiary:17;unlisted_family:5;mixed_state_private:3 | OCP;Akwa Group;SAMIR;ONE;Nestlé;Cosumar;Danone;SOMED;TotalEnergies;Alliances |
| incubator_projection_deg3 | 5 | 4 | eep_public | eep_public:23;listed_private:1 | Ministère de l'Intérieur;ODEP;Ministère de l'Équipement;Ministère de l'Équipement et du Transport |
| incubator_projection_deg3 | 6 | 2 | foreign_subsidiary | foreign_subsidiary:10 | Heidelberg Materials;Italcementi |
| incubator_projection_deg3 | 7 | 1 | foreign_subsidiary | foreign_subsidiary:3 | Hikma |
| incubator_projection_deg3 | 8 | 1 | listed_private | listed_private:2;foreign_subsidiary:1 | Groupe Premium |
| incubator_projection_deg3 | 9 | 1 | listed_private | listed_private:3 | Crédit Agricole |
| incubator_projection_deg3 | 10 | 1 | eep_public | eep_public:2;foreign_subsidiary:1 | Redal |
| incubator_projection_deg3 | 11 | 1 | foreign_subsidiary | foreign_subsidiary:4 | Groupe Castel |
| incubator_projection_deg3 | 12 | 1 | listed_private | listed_private:3 | Ynna Holding |
| incubator_consolidated_deg3 | 1 | 12 | listed_private | listed_private:63;eep_public:36;foreign_subsidiary:9;unlisted_family:6;mutual_or_cooperative:2 | BNP Paribas / BMCI (groupe);Attijariwafa / Wafa (groupe);Société Générale (groupe);Bank of Africa / BMCE (groupe);Crédit du Maroc;Unilever (groupe);Sanam (groupe);CIH Bank;Bourse de Casablanca;Suez |
| incubator_consolidated_deg3 | 2 | 11 | listed_private | listed_private:33;foreign_subsidiary:9;eep_public:7;unlisted_family:4;mixed_state_private:2 | ONA / SNI / Al Mada (groupe);PwC;EY;Deloitte;SAMIR;Cosumar;SOMED;Optorg;AXA (groupe);REIM Partners |
| incubator_consolidated_deg3 | 3 | 10 | eep_public | eep_public:63;listed_private:18;foreign_subsidiary:6;mixed_state_private:4;unlisted_family:2 | CDG (groupe);OCP (groupe);Ministère des Finances;Ministère du Commerce et de l'Industrie;Akwa Group;ONEE / ONE / ONEP;Ministère de l'Habitat et de l'Urbanisme;CCG;CDER;SCR |
| incubator_consolidated_deg3 | 4 | 8 | listed_private | listed_private:16;foreign_subsidiary:14;eep_public:7;unlisted_family:3;mixed_state_private:1 | Procter & Gamble;Saham (groupe);FinanceCom;Coca-Cola;Méditel;RMA Watanya;PSA / Peugeot (groupe);ONMT |
| incubator_consolidated_deg3 | 5 | 7 | eep_public | eep_public:31;foreign_subsidiary:8;listed_private:5;unlisted_family:4;mixed_state_private:1 | Ministère de l'Équipement et des Transports (consolidé);LafargeHolcim (groupe);Ministère de l'Intérieur;ODEP;Arthur Andersen;Renault (groupe);Agence pour l'Aménagement de la Vallée du Bouregreg |
| incubator_consolidated_deg3 | 6 | 5 | foreign_subsidiary | foreign_subsidiary:18;listed_private:3;eep_public:2;unlisted_family:1 | Danone (groupe);TotalEnergies (groupe);Nestlé;Alliances;Addoha |
| incubator_consolidated_deg3 | 7 | 5 | listed_private | listed_private:16;eep_public:8;unlisted_family:3;foreign_subsidiary:3;mixed_state_private:3 | BCP (groupe);CFG Bank (groupe);Royal Air Maroc;BCM;ANRT |
| incubator_consolidated_deg3 | 8 | 2 | foreign_subsidiary | foreign_subsidiary:10 | Heidelberg Materials;Italcementi |
| incubator_consolidated_deg3 | 9 | 1 | foreign_subsidiary | foreign_subsidiary:3 | Hikma |
| incubator_consolidated_deg3 | 10 | 1 | listed_private | listed_private:2;foreign_subsidiary:1 | Groupe Premium |
| incubator_consolidated_deg3 | 11 | 1 | foreign_subsidiary | foreign_subsidiary:4;eep_public:2;listed_private:1 | Veolia (groupe) |
| incubator_consolidated_deg3 | 12 | 1 | listed_private | listed_private:3 | Crédit Agricole |
| incubator_consolidated_deg3 | 13 | 1 | foreign_subsidiary | foreign_subsidiary:4 | Groupe Castel |
| incubator_consolidated_deg3 | 14 | 1 | listed_private | listed_private:3 | Ynna Holding |

---

## 5. Exploration libre

*Tableaux complets :* [m5_size_effects.csv](tables/m5_size_effects.csv), [m5_opacity_determinants.csv](tables/m5_opacity_determinants.csv), [m5_women_ceos_all_regimes.csv](tables/m5_women_ceos_all_regimes.csv), [m5_women_ceos_anatomy.csv](tables/m5_women_ceos_anatomy.csv), [m5_age_at_appointment.csv](tables/m5_age_at_appointment.csv), [m5_aging_mechanism.csv](tables/m5_aging_mechanism.csv), [m5_school_concentration.csv](tables/m5_school_concentration.csv), [m5_governance_architecture.csv](tables/m5_governance_architecture.csv).

### 5.1 Effet de la taille (`revenue_mad_millions`, quartiles et corrélations de Spearman)
| quartile | n | rev_min_mad_m | rev_max_mad_m | school_cov_pct | neg_conf_pct | fr_ge_pct | ma_ge_pct | cons_ib_pct | intl_car_pct | female_pct | dissociated_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1_plus_petit | 49 | 0,00 | 1535,0 | 75,5 | 22,4 | 45,9 | 24,3 | 15,4 | 72,7 | 4,10 | 36,7 |
| Q2 | 48 | 1550,0 | 3088,0 | 66,7 | 31,2 | 37,5 | 18,8 | 7,10 | 69,2 | 6,20 | 50,0 |
| Q3 | 48 | 3124,0 | 6050,0 | 64,6 | 35,4 | 32,3 | 25,8 | 12,0 | 60,7 | 10,4 | 45,8 |
| Q4_plus_grand | 48 | 6190,0 | 113940,0 | 79,2 | 20,8 | 55,3 | 5,30 | 12,1 | 72,5 | 8,30 | 56,2 |
| SPEARMAN_fr_ge | 138 | 0,07 | 0,39 | — | — | — | — | — | — | — | — |
| SPEARMAN_ma_ge | 138 | -0,10 | 0,22 | — | — | — | — | — | — | — | — |
| SPEARMAN_consulting_ib | 125 | -0,02 | 0,83 | — | — | — | — | — | — | — | — |
| SPEARMAN_intl_career | 127 | -0,01 | 0,95 | — | — | — | — | — | — | — | — |
| SPEARMAN_opacity_neg_conf | 193 | -0,05 | 0,50 | — | — | — | — | — | — | — | — |
| SPEARMAN_female | 193 | 0,05 | 0,53 | — | — | — | — | — | — | — | — |
| SPEARMAN_moniste_dissocie | 193 | 0,11 | 0,12 | — | — | — | — | — | — | — | — |

### 5.2 Déterminants de l'opacité biographique (`[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`)
| dimension | group | n | neg_conf_n | neg_conf_pct | school_known_pct |
|---|---|---|---|---|---|
| ownership_regime | eep_public | 40 | 5 | 12,5 | 87,5 |
| ownership_regime | foreign_subsidiary | 54 | 16 | 29,6 | 68,5 |
| ownership_regime | listed_private | 65 | 7 | 10,8 | 89,2 |
| ownership_regime | mixed_state_private | 3 | 2 | 66,7 | 33,3 |
| ownership_regime | mutual_or_cooperative | 4 | 2 | 50,0 | 50,0 |
| ownership_regime | unlisted_family | 60 | 25 | 41,7 | 56,7 |

### 5.3 Concentration scolaire (indice HHI 0–10 000 et parts Top 3 / Top 5 / Top 10)
| segment | n_known_school | n_distinct_schools | hhi_0_10000 | top3_share_pct | top5_share_pct | top10_share_pct | top5_schools |
|---|---|---|---|---|---|---|---|
| CEO_Top25_2026 | 25 | 21 | 720,0 | 28,0 | 36,0 | 56,0 | CentraleSupélec:5;Autodidacte:1;Faculté de Médecine et de Pharmacie de Casablanca:1;École Spéciale d'Architecture:1;ENSTA Paris:1 |
| CEO_MASI_2026 | 71 | 51 | 276,0 | 18,3 | 25,4 | 39,4 | CentraleSupélec:5;EMI Rabat:5;ESCP Business School:3;HEC Paris:3;ESTP Paris:2 |
| CEO_EEP_2026 | 35 | 24 | 727,0 | 34,3 | 45,7 | 60,0 | EMI Rabat:7;EHTP Casablanca:3;École Polytechnique:2;CentraleSupélec:2;ISCAE:2 |
| CEO_Foreign_2026 | 37 | 29 | 402,0 | 18,9 | 29,7 | 48,6 | ESCP Business School:3;ESTP Paris:2;ENSMR (ex-ENIM):2;CentraleSupélec:2;Université Pierre-et-Marie-Curie (Paris VI):2 |
| CEO_Family_2026 | 34 | 26 | 484,0 | 23,5 | 35,3 | 52,9 | Autodidacte:4;EPFL:2;Université Paris-Sorbonne:2;Télécom Paris (ex-ENST Paris):2;INSA Lyon:2 |
| COMEX_N1_2026 | 120 | 70 | 297,0 | 21,7 | 28,3 | 40,8 | EMI Rabat:13;ISCAE:8;EHTP Casablanca:5;INSEA Rabat:4;Université Hassan II de Casablanca:4 |
| Panel_2000_2007 | 84 | 43 | 547,0 | 32,1 | 45,2 | 59,5 | École Polytechnique:12;École des Ponts ParisTech:8;Mines Paris:7;CentraleSupélec:6;ESTP Paris:5 |
| Panel_2021_2026 | 66 | 34 | 698,0 | 37,9 | 47,0 | 63,6 | EMI Rabat:11;CentraleSupélec:10;EHTP Casablanca:4;Université Paris-Dauphine:3;Télécom Paris (ex-ENST Paris):3 |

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
| within_merit_non_masi_vs_masi | Hors_MASI vs MASI (managers méritocratiques seuls) | 6/62 vs 2/48 | 9,70 | 2,46 | 0,462 |
| within_women_state_fam_non_masi_vs_masi | Parmi 20 femmes : État/famille Hors_MASI vs MASI | 10/16 vs 2/4 | 62,5 | 1,67 | 1,000 |
| all_active_state_fam_vs_merit | Tous CEO : État/famille vs méritocratiques | 12/104 vs 8/110 | 11,5 | 1,66 | 0,350 |

### 5.5 Architecture de gouvernance (entreprises actives 2026) et signaux `signals.jsonl`
| dimension | key | count | pct_of_active_masi |
|---|---|---|---|
| signals_by_year | 2020 | 2 | — |
| signals_by_year | 2021 | 2 | — |
| signals_by_year | 2022 | 4 | — |
| signals_by_year | 2023 | 5 | — |
| signals_by_year | 2024 | 12 | — |
| signals_by_year | 2025 | 38 | — |
| signals_by_year | 2026 | 122 | — |

### 5.6 Âge à la prise de poste CEO (panel 2000–2026, `m5_age_at_appointment.csv`)
*`obs` = `start_year - birth_year` strictement observé ; `imp` = proxy en mémoire uniquement (`implied_birth_year`, borné `[18, 95]`).*
| dimension | group | n_obs | median_obs | mean_obs | n_imp | median_imp | mean_imp | test_name | test_stat | test_p |
|---|---|---|---|---|---|---|---|---|---|---|
| ownership_regime | listed_private | 86,0 | 45,0 | 44,3 | 111 | 45,0 | 44,5 |  | — | — |
| ownership_regime | eep_public | 73,0 | 48,0 | 48,4 | 81 | 47,0 | 48,1 |  | — | — |
| ownership_regime | foreign_subsidiary | 41,0 | 49,0 | 49,2 | 47 | 48,0 | 48,9 |  | — | — |
| ownership_regime | TEST_KRUSKAL | 208,0 | — | — | 247 | — | — | Kruskal-Wallis | 8,25 | 0,016 |
| accession_group | founder_or_family_heir | 29,0 | 38,0 | 38,3 | 34 | 36,5 | 37,8 |  | — | — |
| accession_group | salaried_manager | 77,0 | 47,0 | 47,2 | 99 | 47,0 | 47,5 |  | — | — |
| accession_group | state_appointment | 76,0 | 48,0 | 48,4 | 84 | 47,5 | 48,1 |  | — | — |
| accession_group | foreign_parent_transfer | 26,0 | 52,0 | 51,5 | 30 | 51,5 | 50,1 |  | — | — |
| accession_group | TEST_KRUSKAL | 208,0 | — | — | 247 | — | — | Kruskal-Wallis | 29,2 | <0,001 |
| school_bucket | fr_grande_ecole | 122,0 | 47,0 | 47,1 | 140 | 47,0 | 47,2 |  | — | — |
| school_bucket | ma_grande_ecole | 28,0 | 46,5 | 45,6 | 41 | 46,0 | 45,0 |  | — | — |
| school_bucket | intl | 16,0 | 45,0 | 44,6 | 21 | 45,0 | 44,0 |  | — | — |
| school_bucket | fr_university | 27,0 | 49,0 | 46,6 | 29 | 49,0 | 46,2 |  | — | — |
| school_bucket | ma_university | 5,00 | 53,0 | 54,0 | 6 | 53,0 | 53,3 |  | — | — |
| school_bucket | TEST_MW_fr_vs_ma_ge | — | — | — | 181 | — | -2,20 | Mann-Whitney (ma-fr) | 3172,5 | 0,306 |
| cohort | <2000 | 39,0 | 41,0 | 40,5 | 44 | 39,0 | 39,3 |  | — | — |
| cohort | 2000-2007 | 61,0 | 47,0 | 47,5 | 64 | 47,0 | 47,3 |  | — | — |
| cohort | 2008-2015 | 60,0 | 46,5 | 46,3 | 66 | 47,0 | 46,5 |  | — | — |
| cohort | 2016-2020 | 25,0 | 53,0 | 52,3 | 31 | 52,0 | 50,6 |  | — | — |
| cohort | 2021-2026 | 23,0 | 53,0 | 52,1 | 42 | 52,0 | 51,1 |  | — | — |
| cohort | TEST_SPEARMAN_start_year | 208,0 | — | — | 247 | — | — | Spearman rho | 0,33 | <0,001 |
| cohort_2000_plus_non_founder | 2000-2007 | 59,0 | 47,0 | 48,0 | 62 | 47,0 | 47,7 |  | — | — |
| cohort_2000_plus_non_founder | 2008-2015 | 54,0 | 47,0 | 46,9 | 60 | 47,0 | 47,0 |  | — | — |
| cohort_2000_plus_non_founder | 2016-2020 | 23,0 | 53,0 | 52,3 | 28 | 52,0 | 50,7 |  | — | — |
| cohort_2000_plus_non_founder | 2021-2026 | 21,0 | 53,0 | 52,2 | 39 | 52,0 | 51,4 |  | — | — |
| cohort_2000_plus_non_founder | TEST_SPEARMAN_2000_plus_non_founder_imp | 157,0 | — | — | 189 | — | — | Spearman rho (imp) | 0,17 | 0,023 |
| cohort_2000_plus_non_founder | TEST_SPEARMAN_2000_plus_non_founder_obs | 157,0 | — | — | 157 | — | — | Spearman rho (obs) | 0,19 | 0,015 |
| gender | F | 8,00 | 50,5 | 51,5 | 13 | 49,0 | 49,5 |  | — | — |
| gender | M | 200,0 | 47,0 | 46,8 | 234 | 47,0 | 46,6 |  | — | — |
| gender | TEST_MW_F_vs_M | — | — | — | 247 | — | 3,00 | Mann-Whitney (F-M) | 1794,0 | 0,277 |

### 5.7 Mécanisme du vieillissement managérial (`>= 2000`, hors fondateurs/héritiers, `m5_aging_mechanism.csv`)
*Décomposition en 10 blocs : biais d'observation (`birth_only` vs `grad_only`), durée de carrière post-diplôme (`start_year - graduation_year`, sans hypothèse `+23`), régimes, modes d'accession, secteurs, primo vs multi-mandats, lien avec le prédécesseur, cohorte de naissance, stock vs flux et OLS emboîtés (SE HC3 et clusterisées par entreprise).*
| block | metric | n_total | n_valid | median_2000_2007 | median_2008_2015 | median_2016_2020 | median_2021_2026 | delta_2126_vs_0007 | spearman_rho | p_value |
|---|---|---|---|---|---|---|---|---|---|---|
| obs_vs_grad | ALL_2000_plus_non_founder | 302 | 189 | 47,0 | 47,0 | 52,0 | 52,0 | 5,00 | 0,17 | 0,023 |
| obs_vs_grad | birth_only_obs | 302 | 157 | 47,0 | 47,0 | 53,0 | 53,0 | 6,00 | 0,19 | 0,015 |
| obs_vs_grad | grad_only_proxy23 | 302 | 77 | 48,0 | 47,0 | 48,5 | 52,0 | 4,00 | 0,18 | 0,121 |
| career_length_grad | years_since_graduation | 302 | 77 | 25,0 | 24,0 | 25,5 | 29,0 | 4,00 | 0,18 | 0,121 |
| by_regime | listed_private | 112 | 71 | 47,0 | 45,5 | 52,0 | 52,0 | 5,00 | 0,15 | 0,197 |
| by_regime | eep_public | 109 | 71 | 46,0 | 47,0 | 49,0 | 53,0 | 7,00 | 0,24 | 0,040 |
| by_regime | foreign_subsidiary | 69 | 39 | 49,5 | 47,0 | 56,0 | 48,0 | -1,50 | -0,02 | 0,910 |
| by_regime | MASI_top25 | 71 | 51 | 49,0 | 48,5 | 52,5 | 54,5 | 5,50 | 0,27 | 0,052 |
| by_regime | MASI_other | 91 | 48 | 49,5 | 45,0 | 48,5 | 50,0 | 0,50 | 0,03 | 0,865 |
| by_accession | internal_promotion | 94 | 58 | 46,0 | 47,0 | 52,5 | 52,0 | 6,00 | 0,32 | 0,015 |
| by_accession | external_private_hire | 58 | 33 | 46,0 | 47,5 | 52,5 | 45,0 | -1,00 | 0,02 | 0,911 |
| by_accession | state_appointment | 96 | 71 | 47,0 | 47,0 | 49,0 | 53,0 | 6,00 | 0,24 | 0,042 |
| by_accession | foreign_parent_transfer | 54 | 27 | 55,5 | 44,0 | 50,5 | 52,0 | -3,50 | -0,21 | 0,290 |
| by_sector | Banque_Assurance | 80 | 53 | 46,0 | 48,0 | 52,0 | 53,5 | 7,50 | 0,31 | 0,023 |
| by_sector | Industrie_BTP_Auto | 56 | 31 | 50,0 | 45,0 | 51,0 | 43,0 | -7,00 | -0,06 | 0,748 |
| by_sector | Energie_Mines_Telecoms | 54 | 41 | 49,0 | 47,0 | 53,0 | 51,0 | 2,00 | 0,05 | 0,750 |
| by_sector | Services_Dist_Transport_Holding | 112 | 64 | 47,0 | 47,0 | 47,0 | 53,5 | 6,50 | 0,26 | 0,042 |
| first_vs_serial | first_time_ceo | 273 | 164 | 46,0 | 47,0 | 52,0 | 52,0 | 6,00 | 0,17 | 0,032 |
| first_vs_serial | serial_ceo | 29 | 25 | 51,0 | 52,0 | 52,0 | 61,0 | 10,0 | 0,24 | 0,239 |
| first_vs_serial | serial_share_pct | 302 | 29 | 9,20 | 12,3 | 5,80 | 9,80 | 0,60 | — | — |
| predecessor_links | pred_duration_vs_incoming_age | 231 | 142 | 4,20 | 5,80 | 5,10 | 4,70 | 0,50 | -0,13 | 0,132 |
| predecessor_links | pred_exit_age_vs_incoming_age | 144 | 93 | 56,0 | 52,5 | 59,0 | 57,5 | 1,50 | 0,21 | 0,040 |
| cohort_birth_year | implied_birth_year_median | 302 | 189 | 1956,0 | 1965,0 | 1966,0 | 1972,0 | 16,0 | 0,64 | <0,001 |
| stock_vs_flow | active_2026 | 92 | 56 | 49,0 | 46,0 | 49,0 | 51,5 | 2,50 | 0,19 | 0,168 |
| stock_vs_flow | ended_mandates | 210 | 133 | 47,0 | 47,0 | 52,0 | 55,0 | 8,00 | 0,20 | 0,023 |
| stock_vs_flow | constant_perimeter_pre2008 | 248 | 155 | 47,0 | 47,0 | 52,5 | 52,0 | 5,00 | 0,19 | 0,015 |

**Décomposition OLS multivariée (`age_at_start_imp ~ start_year_dec + contrôles`, années/décennie) :**
| metric | n_valid | coef | se | p_value | r2 | adj_r2 | detail |
|---|---|---|---|---|---|---|---|
| M1_unadjusted:const | 181 | 46,3 | 1,07 | <0,001 | 0,03 | 0,03 | HC3 p=0.00000 | cluster_firm p=0.00000 |
| M1_unadjusted:start_year_dec | 181 | 1,83 | 0,78 | 0,019 | 0,03 | 0,03 | HC3 p=0.01861 | cluster_firm p=0.03007 |
| M2_regime_accession:const | 181 | 45,3 | 1,48 | <0,001 | 0,05 | 0,01 | HC3 p=0.00000 | cluster_firm p=0.00000 |
| M2_regime_accession:start_year_dec | 181 | 1,76 | 0,79 | 0,026 | 0,05 | 0,01 | HC3 p=0.02620 | cluster_firm p=0.04029 |
| M2_regime_accession:is_eep | 181 | -0,49 | 3,24 | 0,881 | 0,05 | 0,01 | HC3 p=0.88072 | cluster_firm p=0.85426 |
| M2_regime_accession:is_for | 181 | 1,27 | 1,80 | 0,479 | 0,05 | 0,01 | HC3 p=0.47914 | cluster_firm p=0.50980 |
| M2_regime_accession:is_ext | 181 | 0,79 | 1,93 | 0,684 | 0,05 | 0,01 | HC3 p=0.68352 | cluster_firm p=0.62230 |
| M2_regime_accession:is_state | 181 | 1,87 | 3,12 | 0,550 | 0,05 | 0,01 | HC3 p=0.54996 | cluster_firm p=0.46894 |
| M2_regime_accession:is_fpt | 181 | 1,63 | 2,03 | 0,422 | 0,05 | 0,01 | HC3 p=0.42176 | cluster_firm p=0.46674 |
| M3_full_controls:const | 181 | 40,6 | 2,11 | <0,001 | 0,15 | 0,10 | HC3 p=0.00000 | cluster_firm p=0.00000 |
| M3_full_controls:start_year_dec | 181 | 2,54 | 0,84 | 0,002 | 0,15 | 0,10 | HC3 p=0.00240 | cluster_firm p=0.00235 |
| M3_full_controls:is_serial | 181 | 5,24 | 1,71 | 0,002 | 0,15 | 0,10 | HC3 p=0.00217 | cluster_firm p=0.00098 |
| M3_full_controls:is_ma_ge_f | 181 | -2,16 | 1,48 | 0,143 | 0,15 | 0,10 | HC3 p=0.14319 | cluster_firm p=0.11914 |
| M3_full_controls:is_fem_f | 181 | 2,80 | 2,10 | 0,183 | 0,15 | 0,10 | HC3 p=0.18308 | cluster_firm p=0.11791 |
| M3_full_controls:is_const_pre2008 | 181 | 4,25 | 1,65 | 0,010 | 0,15 | 0,10 | HC3 p=0.01002 | cluster_firm p=0.02079 |
| M3_full_controls:is_eep | 181 | 1,40 | 2,70 | 0,605 | 0,15 | 0,10 | HC3 p=0.60510 | cluster_firm p=0.48699 |
| M3_full_controls:is_for | 181 | 0,21 | 1,78 | 0,907 | 0,15 | 0,10 | HC3 p=0.90673 | cluster_firm p=0.91003 |
| M3_full_controls:is_ext | 181 | -0,07 | 1,90 | 0,970 | 0,15 | 0,10 | HC3 p=0.96959 | cluster_firm p=0.96807 |
| M3_full_controls:is_state | 181 | -0,01 | 2,63 | 0,999 | 0,15 | 0,10 | HC3 p=0.99861 | cluster_firm p=0.99813 |
| M3_full_controls:is_fpt | 181 | 2,09 | 2,02 | 0,300 | 0,15 | 0,10 | HC3 p=0.30025 | cluster_firm p=0.34393 |

---

## 6. Tests de robustesse économétrique et structurelle (Task Packet 5I)

*Tableaux complets :* [m6_ipw_aging_robustness.csv](tables/m6_ipw_aging_robustness.csv), [m6_independent_groups.csv](tables/m6_independent_groups.csv), [m6_governance_power_heterogeneity.csv](tables/m6_governance_power_heterogeneity.csv), [m6_historical_regime_and_n1_sensitivity.csv](tables/m6_historical_regime_and_n1_sensitivity.csv).

### 6.1 Biais de sélection MNAR sur l'âge (IPW stabilisé & bornes 2021–2026)
| section | model_or_scenario | n | n_obs_age | obs_rate_pct | slope_yrs_per_dec | se | p_value | detail |
|---|---|---|---|---|---|---|---|---|
| coverage_by_period | 2000-2007 | 84 | 60 | 71,4 | — | — | — | med_age_obs=47.0 |
| coverage_by_period | 2008-2015 | 77 | 57 | 74,0 | — | — | — | med_age_obs=47.0 |
| coverage_by_period | 2016-2020 | 49 | 26 | 53,1 | — | — | — | med_age_obs=52.0 |
| coverage_by_period | 2021-2026 | 80 | 38 | 47,5 | — | — | — | med_age_obs=52.0 |
| unweighted_vs_ipw | M1_unadjusted:unweighted | 181 | 181 | 62,4 | 1,83 | 0,78 | 0,019 | R2=0.033 |
| unweighted_vs_ipw | M1_unadjusted:ipw_stabilized | 181 | 181 | 62,4 | 1,56 | 0,83 | 0,061 | R2=0.024 | w_range=[0.73,2.14] |
| unweighted_vs_ipw | M2_regime_accession:unweighted | 181 | 181 | 62,4 | 1,76 | 0,79 | 0,026 | R2=0.046 |
| unweighted_vs_ipw | M2_regime_accession:ipw_stabilized | 181 | 181 | 62,4 | 1,47 | 0,84 | 0,080 | R2=0.042 | w_range=[0.73,2.14] |
| unweighted_vs_ipw | M3_full_controls:unweighted | 181 | 181 | 62,4 | 1,98 | 0,86 | 0,021 | R2=0.064 |
| unweighted_vs_ipw | M3_full_controls:ipw_stabilized | 181 | 181 | 62,4 | 1,57 | 0,91 | 0,084 | R2=0.053 | w_range=[0.73,2.14] |
| mnar_tipping_point | delta_star_p005 | 290 | 181 | 47,5 | -6,00 | — | 0,050 | Managers 2021-2026 non observés devraient être 6.00 ans plus jeunes pour p>=0,05 |

### 6.2 Dépendance intra-groupe (tous actifs vs groupes racines vs pondération `1/k`)
| section | scheme | metric | n_entities | n_groups | pct_or_val | detail |
|---|---|---|---|---|---|---|
| profile_shares | all_active_unweighted | fr_ge | 167 | 135 | 43,7 |  |
| profile_shares | all_active_unweighted | ma_ge | 167 | 135 | 18,6 |  |
| profile_shares | all_active_unweighted | female | 226 | 183 | 8,80 |  |
| profile_shares | all_active_unweighted | cons_stint | 153 | 121 | 13,1 |  |
| profile_shares | all_active_unweighted | public_stint | 166 | 132 | 38,6 |  |
| profile_shares | all_active_unweighted | intl_career | 151 | 125 | 66,2 |  |
| profile_shares | all_active_unweighted | family_or_founder | 214 | 171 | 30,4 |  |
| profile_shares | all_active_unweighted | state_appointment | 214 | 171 | 18,2 |  |
| profile_shares | independent_root_groups_only | fr_ge | 134 | 134 | 39,6 |  |
| profile_shares | independent_root_groups_only | ma_ge | 134 | 134 | 19,4 |  |
| profile_shares | independent_root_groups_only | female | 183 | 183 | 9,30 |  |
| profile_shares | independent_root_groups_only | cons_stint | 120 | 120 | 13,3 |  |
| profile_shares | independent_root_groups_only | public_stint | 131 | 131 | 39,7 |  |
| profile_shares | independent_root_groups_only | intl_career | 121 | 121 | 66,9 |  |
| profile_shares | independent_root_groups_only | family_or_founder | 171 | 171 | 32,7 |  |
| profile_shares | independent_root_groups_only | state_appointment | 171 | 171 | 20,5 |  |
| profile_shares | inverse_group_size_1_over_k | fr_ge | 167 | 135 | 40,3 |  |
| profile_shares | inverse_group_size_1_over_k | ma_ge | 167 | 135 | 21,0 |  |
| profile_shares | inverse_group_size_1_over_k | female | 226 | 183 | 8,30 |  |
| profile_shares | inverse_group_size_1_over_k | cons_stint | 153 | 121 | 13,4 |  |
| profile_shares | inverse_group_size_1_over_k | public_stint | 166 | 132 | 39,9 |  |
| profile_shares | inverse_group_size_1_over_k | intl_career | 151 | 125 | 67,5 |  |
| profile_shares | inverse_group_size_1_over_k | family_or_founder | 214 | 171 | 30,8 |  |
| profile_shares | inverse_group_size_1_over_k | state_appointment | 214 | 171 | 20,1 |  |
| own_vs_sector_cramers_v | all_active_unweighted | ma_ge_cramers_v | 164 | 132 | 0,30 | V_own=0.297 (p=0.0006) vs V_sec=0.149 (p=0.1891) |
| own_vs_sector_cramers_v | all_active_unweighted | state_appt_cramers_v | 208 | 166 | 0,93 | V_own=0.932 (p=0.0000) vs V_sec=0.481 (p=0.0000) |
| own_vs_sector_cramers_v | all_active_unweighted | family_founder_cramers_v | 208 | 166 | 0,56 | V_own=0.560 (p=0.0000) vs V_sec=0.328 (p=0.0004) |
| own_vs_sector_cramers_v | independent_root_groups_only | ma_ge_cramers_v | 131 | 131 | 0,31 | V_own=0.313 (p=0.0013) vs V_sec=0.173 (p=0.1751) |
| own_vs_sector_cramers_v | independent_root_groups_only | state_appt_cramers_v | 166 | 166 | 0,97 | V_own=0.975 (p=0.0000) vs V_sec=0.554 (p=0.0000) |
| own_vs_sector_cramers_v | independent_root_groups_only | family_founder_cramers_v | 166 | 166 | 0,66 | V_own=0.661 (p=0.0000) vs V_sec=0.316 (p=0.0031) |

### 6.3 Hétérogénéité du pouvoir réel derrière `CEO` (PDG vs DG vs Directoire vs EEP)
| governance_structure | n_active_2026 | n_panel_dated | median_age_start_imp | fr_ge_pct | ma_ge_pct | female_pct | family_or_founder_pct | cons_stint_pct | km_median_tenure_yrs | km_s5_pct | km_s10_pct | test_stat | test_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| moniste_cumule | 80 | 110 | 43,5 | 46,0 | 7,90 | 10,0 | 68,4 | 6,20 | 10,9 | 69,0 | 56,1 | — | — |
| moniste_dissocie | 94 | 143 | 45,0 | 43,3 | 16,7 | 5,30 | 9,40 | 21,7 | 5,08 | 50,5 | 32,6 | — | — |
| dualiste | 15 | 40 | 51,0 | 35,7 | 21,4 | 6,70 | 6,70 | 6,70 | 6,21 | 66,0 | 36,3 | — | — |
| eep_conseil_admin | 32 | 94 | 48,0 | 39,3 | 46,4 | 18,8 | 0,00 | 15,4 | 7,07 | 65,4 | 38,2 | — | — |
| TEST_KRUSKAL_age_start | 221 | 387 | — | — | — | — | — | — | — | — | — | 4,64 | 0,200 |
| TEST_LOGRANK_tenure | 221 | 387 | — | — | — | — | — | — | — | — | — | 30,2 | <0,001 |
| TEST_CHI2_female | 221 | 387 | — | — | — | — | — | — | — | — | — | 0,10 | 0,142 |
| TEST_CHI2_ma_ge | 221 | 387 | — | — | — | — | — | — | — | — | — | 0,31 | <0,001 |

### 6.4 Régime dynamique `regime_at_mandate_start` (`77` mandats modifiés, `75` sur le panel) et sensibilité N-1
| part | spec | metric | n | val_primary | val_secondary | p_value | converged | detail |
|---|---|---|---|---|---|---|---|---|
| regime_diff_summary | all_mandates_vs_panel | n_regime_changed | 653 | 77,0 | 75,0 | — | True | all_mandates=77/653 | panel_ceo=75/390 |
| A_ma_ge_trend | static_2026:listed_private | ma_ge_0007_to_2126_pct | 149 | 8,10 | 34,8 | 0,037 | True | CA Z=2.09 |
| A_km_survival_all | static_2026:listed_private | median_tenure_yrs | 169 | 11,7 | 69,5 | — | True | events=104 | S10=54.3% |
| A_ma_ge_trend | static_2026:eep_public | ma_ge_0007_to_2126_pct | 111 | 12,9 | 40,0 | 0,003 | True | CA Z=2.97 |
| A_km_survival_all | static_2026:eep_public | median_tenure_yrs | 126 | 6,58 | 62,6 | — | True | events=86 | S10=35.6% |
| A_ma_ge_trend | static_2026:foreign_subsidiary | ma_ge_0007_to_2126_pct | 66 | 0,00 | 0,00 | 0,281 | True | CA Z=1.08 |
| A_km_survival_all | static_2026:foreign_subsidiary | median_tenure_yrs | 81 | 4,50 | 40,3 | — | True | events=67 | S10=25.2% |
| A_logrank_3reg | static_2026:all_dated | chi2_logrank | 376 | 36,8 | — | <0,001 | True |  |
| A_logrank_3reg | static_2026:entrants_2000_plus | chi2_logrank | 311 | 20,3 | — | <0,001 | True |  |
| A_ma_ge_trend | dynamic_start:listed_private | ma_ge_0007_to_2126_pct | 110 | 3,40 | 31,6 | 0,001 | True | CA Z=3.24 |
| A_km_survival_all | dynamic_start:listed_private | median_tenure_yrs | 126 | 9,39 | 62,6 | — | True | events=77 | S10=45.9% |
| A_ma_ge_trend | dynamic_start:eep_public | ma_ge_0007_to_2126_pct | 113 | 12,5 | 40,0 | 0,002 | True | CA Z=3.08 |
| A_km_survival_all | dynamic_start:eep_public | median_tenure_yrs | 131 | 7,00 | 64,3 | — | True | events=91 | S10=35.8% |
| A_ma_ge_trend | dynamic_start:foreign_subsidiary | ma_ge_0007_to_2126_pct | 66 | 0,00 | 7,10 | 0,109 | True | CA Z=1.60 |
| A_km_survival_all | dynamic_start:foreign_subsidiary | median_tenure_yrs | 81 | 4,59 | 39,8 | — | True | events=65 | S10=21.5% |
| A_logrank_3reg | dynamic_start:all_dated | chi2_logrank | 338 | 25,3 | — | <0,001 | True |  |
| A_logrank_3reg | dynamic_start:entrants_2000_plus | chi2_logrank | 295 | 15,7 | — | <0,001 | True |  |
| B_n1_firth_sensitivity | baseline_5i | is_ma_f | 124 | 0,12 | -2,12 | 0,001 | True | events=25 | CI=[0.02,0.68] |
| B_n1_firth_sensitivity | baseline_5i | is_cons | 124 | 0,18 | -1,70 | 0,003 | True | events=25 | CI=[0.04,0.75] |
| B_n1_firth_sensitivity | baseline_5i | is_fem_f | 124 | 0,26 | -1,36 | 0,019 | True | events=25 | CI=[0.06,1.08] |
| B_n1_firth_sensitivity | excl_general_management | is_ma_f | 107 | 0,12 | -2,08 | 0,002 | True | events=20 | CI=[0.02,0.72] |
| B_n1_firth_sensitivity | excl_general_management | is_cons | 107 | 0,23 | -1,45 | 0,018 | True | events=20 | CI=[0.05,1.04] |
| B_n1_firth_sensitivity | excl_general_management | is_fem_f | 107 | 0,15 | -1,88 | 0,007 | True | events=20 | CI=[0.03,0.91] |
| B_n1_firth_sensitivity | control_general_management | is_ma_f | 124 | 0,13 | -2,07 | 0,002 | True | events=25 | CI=[0.02,0.72] |
| B_n1_firth_sensitivity | control_general_management | is_cons | 124 | 0,18 | -1,69 | 0,003 | True | events=25 | CI=[0.05,0.75] |
| B_n1_firth_sensitivity | control_general_management | is_fem_f | 124 | 0,27 | -1,33 | 0,022 | True | events=25 | CI=[0.06,1.12] |
| B_n1_firth_sensitivity | control_general_management | is_gm | 124 | 1,29 | 0,26 | 0,305 | True | events=25 | CI=[0.38,4.44] |
| B_n1_comex_size_weight | lpm_unweighted_cluster | is_ma_f | 124 | -0,25 | 0,07 | <0,001 | True | R2=0.136 |
| B_n1_comex_size_weight | lpm_unweighted_cluster | is_cons | 124 | -0,23 | 0,07 | 0,001 | True | R2=0.136 |
| B_n1_comex_size_weight | lpm_unweighted_cluster | is_fem_f | 124 | -0,17 | 0,06 | 0,004 | True | R2=0.136 |
| B_n1_comex_size_weight | lpm_equal_firm_weight_1_over_n | is_ma_f | 124 | -0,39 | 0,20 | 0,044 | True | R2=0.209 |
| B_n1_comex_size_weight | lpm_equal_firm_weight_1_over_n | is_cons | 124 | -0,36 | 0,17 | 0,031 | True | R2=0.209 |
| B_n1_comex_size_weight | lpm_equal_firm_weight_1_over_n | is_fem_f | 124 | -0,27 | 0,16 | 0,089 | True | R2=0.209 |

---

## 7. Capital relationnel et anatomie des cas déviants (Task Packet 5J)

*Tableaux complets :* [m7_board_interlocks.csv](tables/m7_board_interlocks.csv), [m7_institutional_capital.csv](tables/m7_institutional_capital.csv), [m7_deviant_cases_profiles.csv](tables/m7_deviant_cases_profiles.csv), [m7_women_age_premium_decomposition.csv](tables/m7_women_age_premium_decomposition.csv).

### 7.1 Conseils d'administration croisés Top 25 MASI (`267` sièges, `31` multi-administrateurs, composante géante `20/25`)
| section | entity | count | count_secondary | pct_a | pct_b | p_value | detail |
|---|---|---|---|---|---|---|---|
| network_summary | top25_interlock_graph | 25 | 46 | 15,3 | 80,0 | — | n_seats=267 | uniq_dirs=223 | multi_dirs=31 | giant=20/25 | n_comp=6 |
| institutional_sponsor | Al Mada | 22 | 5 | 20,0 | — | — | attijariwafa_bank;holcim_maroc;managem;sonasid;wafa_assurance |
| institutional_sponsor | Holmarcom | 11 | 3 | 12,0 | — | — | bmci;cih_bank;credit_du_maroc |
| institutional_sponsor | CIMR | 9 | 7 | 28,0 | — | — | bcp;cfg_bank;ciments_du_maroc;cosumar;holcim_maroc;lesieur_cristal;sonasid |
| institutional_sponsor | Avril | 8 | 1 | 4,00 | — | — | lesieur_cristal |
| institutional_sponsor | MAMDA-MCMA | 6 | 4 | 16,0 | — | — | bcp;cosumar;lesieur_cristal;sonasid |
| institutional_sponsor | e& (Etisalat) | 6 | 1 | 4,00 | — | — | maroc_telecom |
| institutional_sponsor | ArcelorMittal / NSI | 6 | 1 | 4,00 | — | — | sonasid |
| institutional_sponsor | TAQA | 6 | 1 | 4,00 | — | — | taqa_morocco |
| institutional_sponsor | CDG | 5 | 3 | 12,0 | — | — | bank_of_africa;cih_bank;holcim_maroc |
| institutional_sponsor | Holcim | 5 | 1 | 4,00 | — | — | holcim_maroc |
| institutional_sponsor | TotalEnergies | 5 | 1 | 4,00 | — | — | totalenergies_marketing_maroc |
| institutional_sponsor | Mediterrania Capital Partners | 4 | 2 | 8,00 | — | — | akdital;tgcc |
| institutional_sponsor | Heidelberg Materials | 4 | 1 | 4,00 | — | — | ciments_du_maroc |
| institutional_sponsor | État Marocain | 4 | 2 | 8,00 | — | — | maroc_telecom;marsa_maroc |
| institutional_sponsor | Tanger Med | 4 | 1 | 4,00 | — | — | marsa_maroc |
| ceo_vs_n1_board_test | any_top25_board | 13 | 16 | 52,0 | 10,1 | <0,001 | CEO 13/25 vs N1 16/158 | OR=9.61 |
| ceo_vs_n1_board_test | external_top25_board | 2 | 1 | 8,00 | 0,60 | 0,049 | CEO 2/25 vs N1 1/158 | OR=13.65 |
| ceo_vs_n1_board_test | multi_top25_boards_ge2 | 2 | 0 | 8,00 | 0,00 | 0,018 | CEO 2/25 vs N1 0/158 |

### 7.2 Capital institutionnel (`51` rôles / `39` individus uniques)
| section | group | category | k | n | pct | odds_ratio | fisher_p | detail |
|---|---|---|---|---|---|---|---|---|
| fisher_test | CEO_Top25_vs_COMEX_N1 | any_inst_role | 12 | 25 | 48,0 | 28,2 | <0,001 | 12/25 vs 5/158 |
| fisher_test | CEO_Top25_vs_COMEX_N1 | cgem_patronat | 11 | 25 | 44,0 | 30,2 | <0,001 | 11/25 vs 4/158 |
| fisher_test | CEO_Top25_vs_COMEX_N1 | government_minister | 1 | 25 | 4,00 | — | 0,137 | 1/25 vs 0/158 |
| fisher_test | CEO_Top25_vs_COMEX_N1 | regulator_central_bank | 1 | 25 | 4,00 | 6,54 | 0,255 | 1/25 vs 1/158 |
| fisher_test | CEO_MASI_vs_COMEX_N1 | any_inst_role | 23 | 79 | 29,1 | 12,6 | <0,001 | 23/79 vs 5/158 |
| fisher_test | CEO_MASI_vs_COMEX_N1 | cgem_patronat | 20 | 79 | 25,3 | 13,1 | <0,001 | 20/79 vs 4/158 |
| fisher_test | CEO_MASI_vs_COMEX_N1 | government_minister | 3 | 79 | 3,80 | — | 0,036 | 3/79 vs 0/158 |
| fisher_test | CEO_MASI_vs_COMEX_N1 | regulator_central_bank | 1 | 79 | 1,30 | 2,01 | 1,000 | 1/79 vs 1/158 |
| fisher_test | EEP_vs_listed_private_MASI | any_inst_role | 12 | 40 | 30,0 | 0,99 | 1,000 | 12/40 vs 19/63 |
| fisher_test | EEP_vs_listed_private_MASI | cgem_patronat | 3 | 40 | 7,50 | 0,22 | 0,020 | 3/40 vs 17/63 |
| fisher_test | EEP_vs_listed_private_MASI | government_minister | 2 | 40 | 5,00 | 1,61 | 0,641 | 2/40 vs 2/63 |
| fisher_test | EEP_vs_listed_private_MASI | regulator_central_bank | 5 | 40 | 12,5 | — | 0,008 | 5/40 vs 0/63 |
| fisher_test | listed_private_vs_foreign_MASI | any_inst_role | 19 | 63 | 30,2 | 2,16 | 0,491 | 19/63 vs 2/12 |
| fisher_test | listed_private_vs_foreign_MASI | cgem_patronat | 17 | 63 | 27,0 | 4,07 | 0,273 | 17/63 vs 1/12 |
| fisher_test | listed_private_vs_foreign_MASI | government_minister | 2 | 63 | 3,20 | 0,36 | 0,412 | 2/63 vs 1/12 |
| fisher_test | listed_private_vs_foreign_MASI | regulator_central_bank | 0 | 63 | 0,00 | 0,00 | 0,160 | 0/63 vs 1/12 |

### 7.3 Décomposition leave-one-out du surcoût d'âge féminin (`m7_women_age_premium_decomposition.csv`)
| section | label | regime | accession_mode | n | age_or_coef | dev_vs_male_med | p_value | detail |
|---|---|---|---|---|---|---|---|---|
| m3_baseline | ALL_M3_managers | all | all | 181 | 2,80 | — | 0,183 | Coefficient is_fem_f dans OLS M3 (HC3) |
| regime_medians | eep_public_F_vs_M | eep_public | all | 6 | 51,0 | 4,00 | — | M_med=47.0 | F_n=6 | M_n=65 |
| regime_medians | listed_private_F_vs_M | listed_private | all | 4 | 47,0 | -1,00 | — | M_med=48.0 | F_n=4 | M_n=67 |
| regime_medians | foreign_subsidiary_F_vs_M | foreign_subsidiary | all | 0 | — | — | — | M_med=49.0 | F_n=0 | M_n=39 |
| woman_case_and_loo | Nezha Hayat (fonds_mohammed_vi) | eep_public | state_appointment | 180 | 62,0 | 15,0 | 0,362 | LOO_coef=+1.662 (delta=-1.138) |
| woman_case_and_loo | Nadia Laraki (anp) | eep_public | state_appointment | 180 | 55,0 | 8,00 | 0,300 | LOO_coef=+2.382 (delta=-0.418) |
| woman_case_and_loo | Fatima Guennouni (srm_rabat_sale_kenitra) | eep_public | state_appointment | 180 | 53,0 | 6,00 | 0,294 | LOO_coef=+2.367 (delta=-0.433) |
| woman_case_and_loo | Rachida Benabdallah (agma) | listed_private | internal_promotion | 180 | 52,0 | 4,00 | 0,231 | LOO_coef=+2.799 (delta=-0.001) |
| woman_case_and_loo | Habiba Laklalech (onda) | eep_public | state_appointment | 180 | 49,0 | 2,00 | 0,120 | LOO_coef=+3.441 (delta=+0.641) |
| woman_case_and_loo | Souad Benbachir Hassani (cfg_bank) | listed_private | internal_promotion | 180 | 49,0 | 1,00 | 0,242 | LOO_coef=+2.690 (delta=-0.111) |
| woman_case_and_loo | Amina Benkhadra (onhym) | eep_public | state_appointment | 180 | 49,0 | 2,00 | 0,223 | LOO_coef=+2.907 (delta=+0.107) |
| woman_case_and_loo | Mounia Boucetta (madaef) | eep_public | internal_promotion | 180 | 47,0 | 0,00 | 0,240 | LOO_coef=+2.708 (delta=-0.092) |
| woman_case_and_loo | Naoual Ben Amar (label_vie) | listed_private | internal_promotion | 180 | 45,0 | -3,00 | 0,099 | LOO_coef=+3.565 (delta=+0.765) |
| woman_case_and_loo | Soumaya Tazi (immorente_invest) | listed_private | external_private_hire | 180 | 40,0 | -8,00 | 0,074 | LOO_coef=+3.688 (delta=+0.888) |
| subgroup_sensitivity | excl_state_appointment_women | private_only_F | non_state | 176 | 0,32 | -2,48 | 0,901 | F_remaining=5 |
| subgroup_sensitivity | excl_private_women | state_only_F | state_appointment | 176 | 5,41 | 2,61 | 0,092 | F_remaining=5 |

---

*Prochaine étape suggérée : arbitrage conjoint sur les résultats de ce rapport pour sélectionner les 5 à 7 figures finales du working paper et lancer la rédaction académique (Task Packet 6).*
