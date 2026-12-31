# Capital relationnel (Conseils & Institutions) et anatomie des cas déviants — Task Packet 5J

**Date :** 31 décembre 2026 | **Baseline comparée :** commit `18e29cc` (fin Packet 5I)  
**Nouvelles tables primaires :** `data/board_seats.csv` (`267` sièges, `25/25` conseils du Top 25 MASI, `223` administrateurs uniques) et `data/institutional_roles.csv` (`51` rôles vérifiés, `39` dirigeants uniques).

---

## 1. Conseils d'administration croisés — Top 25 MASI (`m7_board_interlocks.csv`)

- **Architecture du graphe projeté** : `25` entreprises, `46` arêtes, densité **`15,3 %`**, composante connexe principale **`80,0 %`** (`n_seats=267 | uniq_dirs=223 | multi_dirs=31 | giant=20/25 | n_comp=6`).

### 1.1 Accès aux conseils : `CEO Top 25` vs `COMEX_N1` (tests exacts de Fisher)
| Indicateur | CEO | N-1 | CEO % | N-1 % | p Fisher | Détail |
|---|---|---|---|---|---|---|
| `any_top25_board` | 13 | 16 | 52,0 % | 10,1 % | <0,001 | CEO 13/25 vs N1 16/158 | OR=9.61 |
| `external_top25_board` | 2 | 1 | 8,0 % | 0,6 % | 0,049 | CEO 2/25 vs N1 1/158 | OR=13.65 |
| `multi_top25_boards_ge2` | 2 | 0 | 8,0 % | 0,0 % | 0,018 | CEO 2/25 vs N1 0/158 |

### 1.2 Top 12 des sponsors institutionnels siégeant au Top 25 MASI
| Entité représentée | Sièges | Conseils | % du Top 25 | Entreprises |
|---|---|---|---|---|
| Al Mada | 22 | 5 | 20,0 % | attijariwafa_bank;holcim_maroc;managem;sonasid;wafa_assurance |
| Holmarcom | 11 | 3 | 12,0 % | bmci;cih_bank;credit_du_maroc |
| CIMR | 9 | 7 | 28,0 % | bcp;cfg_bank;ciments_du_maroc;cosumar;holcim_maroc;lesieur_cristal;sonasid |
| Avril | 8 | 1 | 4,0 % | lesieur_cristal |
| MAMDA-MCMA | 6 | 4 | 16,0 % | bcp;cosumar;lesieur_cristal;sonasid |
| e& (Etisalat) | 6 | 1 | 4,0 % | maroc_telecom |
| ArcelorMittal / NSI | 6 | 1 | 4,0 % | sonasid |
| TAQA | 6 | 1 | 4,0 % | taqa_morocco |
| CDG | 5 | 3 | 12,0 % | bank_of_africa;cih_bank;holcim_maroc |
| Holcim | 5 | 1 | 4,0 % | holcim_maroc |
| TotalEnergies | 5 | 1 | 4,0 % | totalenergies_marketing_maroc |
| Mediterrania Capital Partners | 4 | 2 | 8,0 % | akdital;tgcc |

### 1.3 Top 12 des administrateurs multi-sièges (`>= 2` conseils)
| Administrateur | Conseils | Détail (`individual_id`, entités, sociétés) |
|---|---|---|
| Hassan Boulaknadal | 6 | id=hassan_boulaknadal | reps=CIMR | boards=bcp;cfg_bank;cih_bank;cosumar;holcim_maroc;lesieur_cristal |
| Boubker Jaï | 4 | id=boubker_jai | reps=Al Mada;Wafa Assurance | boards=cosumar;lesieur_cristal;marsa_maroc;wafa_assurance |
| Abdelmjid Tazlaoui | 3 | id=abdelmjid_tazlaoui | reps=Al Mada | boards=attijariwafa_bank;holcim_maroc;wafa_assurance |
| Dayae Oudghiri | 3 | id=— | reps= | boards=cih_bank;sgtm;sonasid |
| Hicham Belmrah | 3 | id=hicham_belmrah | reps=MAMDA-MCMA | boards=bcp;cosumar;lesieur_cristal |
| Karim Chiouar | 3 | id=— | reps=Holmarcom | boards=bmci;cih_bank;credit_du_maroc |
| Larbi Lahlou | 3 | id=— | reps=MAMDA-MCMA | boards=bcp;cosumar;sonasid |
| Mohamed Hassan Bensalah | 3 | id=mohamed_hassan_bensalah | reps=Holmarcom | boards=bmci;cih_bank;credit_du_maroc |
| Noufissa Kessar | 3 | id=noufissa_kessar | reps=Al Mada | boards=attijariwafa_bank;holcim_maroc;managem |
| Aïda Alami Mejjati | 2 | id=— | reps=CIMR | boards=lesieur_cristal;sonasid |
| Aymane Taud | 2 | id=aymane_taud | reps=Al Mada | boards=attijariwafa_bank;wafa_assurance |
| Azeddine Guessous | 2 | id=azeddine_guessous | reps=RMA | boards=bank_of_africa;sonasid |

### 1.4 Synthèse par conseil (25/25 sociétés du Top 25 MASI)
| Société | Sièges | Interlocks | % Femmes | % Indép. | Détail graphe |
|---|---|---|---|---|---|
| `addoha` | 7 | 0 | 28,6 | 42,9 | degree=0 | betw=0.000 | type=conseil_administration |
| `akdital` | 12 | 4 | 41,7 | 33,3 | degree=3 | betw=0.181 | type=conseil_administration |
| `alliances` | 10 | 0 | 30,0 | 30,0 | degree=0 | betw=0.000 | type=conseil_administration |
| `attijariwafa_bank` | 12 | 4 | 25,0 | 33,3 | degree=3 | betw=0.002 | type=conseil_administration |
| `auto_nejma` | 7 | 0 | 42,9 | 28,6 | degree=0 | betw=0.000 | type=conseil_administration |
| `bank_of_africa` | 12 | 5 | 41,7 | 41,7 | degree=4 | betw=0.010 | type=conseil_administration |
| `bcp` | 11 | 3 | 18,2 | 27,3 | degree=6 | betw=0.001 | type=conseil_administration |
| `bmci` | 11 | 6 | 45,5 | 27,3 | degree=3 | betw=0.002 | type=conseil_surveillance |
| `cfg_bank` | 13 | 4 | 30,8 | 23,1 | degree=7 | betw=0.027 | type=conseil_administration |
| `cih_bank` | 12 | 6 | 33,3 | 33,3 | degree=10 | betw=0.189 | type=conseil_administration |
| `ciments_du_maroc` | 10 | 1 | 40,0 | 20,0 | degree=1 | betw=0.000 | type=conseil_administration |
| `cosumar` | 11 | 6 | 18,2 | 27,3 | degree=9 | betw=0.104 | type=conseil_administration |
| `credit_du_maroc` | 8 | 5 | 37,5 | 25,0 | degree=2 | betw=0.000 | type=conseil_surveillance |
| `holcim_maroc` | 12 | 4 | 41,7 | 16,7 | degree=9 | betw=0.076 | type=conseil_administration |
| `lesieur_cristal` | 15 | 5 | 33,3 | 13,3 | degree=8 | betw=0.039 | type=conseil_administration |
| `managem` | 9 | 2 | 33,3 | 33,3 | degree=3 | betw=0.009 | type=conseil_administration |
| `maroc_telecom` | 10 | 0 | 20,0 | 10,0 | degree=0 | betw=0.000 | type=conseil_administration |
| `marsa_maroc` | 9 | 1 | 11,1 | 11,1 | degree=3 | betw=0.000 | type=conseil_administration |
| `sgtm` | 9 | 4 | 44,4 | 33,3 | degree=4 | betw=0.217 | type=conseil_administration |
| `sonasid` | 14 | 6 | 42,9 | 14,3 | degree=8 | betw=0.121 | type=conseil_administration |
| `sothema` | 11 | 1 | 36,4 | 18,2 | degree=1 | betw=0.000 | type=conseil_administration |
| `taqa_morocco` | 8 | 0 | 25,0 | 25,0 | degree=0 | betw=0.000 | type=conseil_surveillance |
| `tgcc` | 11 | 3 | 45,5 | 27,3 | degree=2 | betw=0.065 | type=conseil_administration |
| `totalenergies_marketing_maroc` | 9 | 1 | 33,3 | 22,2 | degree=1 | betw=0.000 | type=conseil_administration |
| `wafa_assurance` | 14 | 4 | 28,6 | 21,4 | degree=5 | betw=0.011 | type=conseil_administration |

---

## 2. Capital institutionnel (`m7_institutional_capital.csv`)

### 2.1 Tests exacts de Fisher (`CEO vs COMEX_N1` et par régime)
| Comparaison | Catégorie | Effectifs | OR | p Fisher |
|---|---|---|---|---|
| `CEO_Top25_vs_COMEX_N1` | `any_inst_role` | 12/25 vs 5/158 | 28,25 | <0,001 |
| `CEO_Top25_vs_COMEX_N1` | `cgem_patronat` | 11/25 vs 4/158 | 30,25 | <0,001 |
| `CEO_Top25_vs_COMEX_N1` | `government_minister` | 1/25 vs 0/158 | — | 0,137 |
| `CEO_Top25_vs_COMEX_N1` | `regulator_central_bank` | 1/25 vs 1/158 | 6,54 | 0,255 |
| `CEO_MASI_vs_COMEX_N1` | `any_inst_role` | 23/79 vs 5/158 | 12,57 | <0,001 |
| `CEO_MASI_vs_COMEX_N1` | `cgem_patronat` | 20/79 vs 4/158 | 13,05 | <0,001 |
| `CEO_MASI_vs_COMEX_N1` | `government_minister` | 3/79 vs 0/158 | — | 0,036 |
| `CEO_MASI_vs_COMEX_N1` | `regulator_central_bank` | 1/79 vs 1/158 | 2,01 | 1,000 |
| `EEP_vs_listed_private_MASI` | `any_inst_role` | 12/40 vs 19/63 | 0,99 | 1,000 |
| `EEP_vs_listed_private_MASI` | `cgem_patronat` | 3/40 vs 17/63 | 0,22 | 0,020 |
| `EEP_vs_listed_private_MASI` | `government_minister` | 2/40 vs 2/63 | 1,61 | 0,641 |
| `EEP_vs_listed_private_MASI` | `regulator_central_bank` | 5/40 vs 0/63 | — | 0,008 |
| `listed_private_vs_foreign_MASI` | `any_inst_role` | 19/63 vs 2/12 | 2,16 | 0,491 |
| `listed_private_vs_foreign_MASI` | `cgem_patronat` | 17/63 vs 1/12 | 4,07 | 0,273 |
| `listed_private_vs_foreign_MASI` | `government_minister` | 2/63 vs 1/12 | 0,36 | 0,412 |
| `listed_private_vs_foreign_MASI` | `regulator_central_bank` | 0/63 vs 1/12 | 0,00 | 0,160 |

### 2.2 Prévalences par groupe et catégorie
| Groupe | Catégorie | k/n | % |
|---|---|---|---|
| `CEO_Top25` | `any_inst_role` | 12/25 | 48,0 % |
| `CEO_Top25` | `cgem_patronat` | 11/25 | 44,0 % |
| `CEO_Top25` | `government_minister` | 1/25 | 4,0 % |
| `CEO_Top25` | `regulator_central_bank` | 1/25 | 4,0 % |
| `CEO_MASI` | `any_inst_role` | 23/79 | 29,1 % |
| `CEO_MASI` | `cgem_patronat` | 20/79 | 25,3 % |
| `CEO_MASI` | `government_minister` | 3/79 | 3,8 % |
| `CEO_MASI` | `regulator_central_bank` | 1/79 | 1,3 % |
| `CEO_EEP` | `any_inst_role` | 12/40 | 30,0 % |
| `CEO_EEP` | `cgem_patronat` | 3/40 | 7,5 % |
| `CEO_EEP` | `government_minister` | 2/40 | 5,0 % |
| `CEO_EEP` | `regulator_central_bank` | 5/40 | 12,5 % |
| `COMEX_N1` | `any_inst_role` | 5/158 | 3,2 % |
| `COMEX_N1` | `cgem_patronat` | 4/158 | 2,5 % |
| `COMEX_N1` | `government_minister` | 0/158 | 0,0 % |
| `COMEX_N1` | `regulator_central_bank` | 1/158 | 0,6 % |
| `CEO_MASI_EEP_listed_private` | `any_inst_role` | 19/63 | 30,2 % |
| `CEO_MASI_EEP_listed_private` | `cgem_patronat` | 17/63 | 27,0 % |
| `CEO_MASI_EEP_listed_private` | `government_minister` | 2/63 | 3,2 % |
| `CEO_MASI_EEP_listed_private` | `regulator_central_bank` | 0/63 | 0,0 % |
| `CEO_MASI_EEP_foreign_sub` | `any_inst_role` | 2/12 | 16,7 % |
| `CEO_MASI_EEP_foreign_sub` | `cgem_patronat` | 1/12 | 8,3 % |
| `CEO_MASI_EEP_foreign_sub` | `government_minister` | 1/12 | 8,3 % |
| `CEO_MASI_EEP_foreign_sub` | `regulator_central_bank` | 1/12 | 8,3 % |

> **Résultat majeur :** le capital institutionnel sépare massivement le `#1` du `N-1` (`CEO Top 25` **`48,0 %`** vs `COMEX_N1` **`3,2 %`**, `OR = 28,25`, `p < 0,001`), en particulier via la **CGEM et les fédérations patronales** (`44,0 %` vs `2,5 %`, `OR = 30,25`, `p < 0,001`). L'architecture institutionnelle se scinde nettement par régime : **`listed_private` domine le patronat CGEM** (`27,0 %` vs `7,5 %` EEP, `p = 0,020`), tandis que **`eep_public` monopolise les passages régulateurs / banque centrale** (`12,5 %` vs `0,0 %`, `p = 0,008`).

---

## 3. Anatomie des cas déviants & surcoût d'âge féminin

- **Effectifs de cas déviants extraits (`m7_deviant_cases_profiles.csv`, `69` lignes)** : `woman_non_family_ceo` = `21`, `non_ge_masi_eep_ceo` = `21`, `young_non_family_ceo_lt38` = `17`, `legal_hr_ceo` = `6`, `strategy_consulting_ceo` = `3`, `ma_ge_top25_ceo` = `1`.

### 3.1 Décomposition leave-one-out du surcoût d'âge féminin (`m7_women_age_premium_decomposition.csv`)
Dans l'OLS M3 (`>= 2000`, hors fondateurs/héritiers), l'écart féminin atteint **`+4,82` ans (`p = 0,033`, `n = 143` dont `8` femmes)**. Le leave-one-out révèle un effet **structurel mais sensible aux extrêmes sur petit échantillon** : retirer `Nezha Hayat` (`62` ans, `+14` ans vs médiane masculine EEP) ramène le coefficient à `+3,71` ans (`p = 0,086`), mais **le signe positif persiste dans 100 % des retraits** (`+3,71` à `+5,88` ans) et se retrouve tant dans le privé (`+4,67` ans) que dans les nominations publiques (`+4,96` ans).

| Section | Cas / Scénario | Régime | Accession | `n` | Âge / β | Δ vs méd. H | p | Détail |
|---|---|---|---|---|---|---|---|---|
| `m3_baseline` | ALL_M3_managers | `all` | `all` | 143 | 4,82 | — | 0,033 | Coefficient is_fem_f dans OLS M3 (HC3) |
| `regime_medians` | eep_public_F_vs_M | `eep_public` | `all` | 6 | 51,00 | 3,0 | — | M_med=48.0 | F_n=6 | M_n=55 |
| `regime_medians` | listed_private_F_vs_M | `listed_private` | `all` | 2 | 48,50 | 2,0 | — | M_med=46.5 | F_n=2 | M_n=48 |
| `regime_medians` | foreign_subsidiary_F_vs_M | `foreign_subsidiary` | `all` | 0 | — | — | — | M_med=49.0 | F_n=0 | M_n=32 |
| `woman_case_and_loo` | Nezha Hayat (fonds_mohammed_vi) | `eep_public` | `state_appointment` | 142 | 62,00 | 14,0 | 0,086 | LOO_coef=+3.710 (delta=-1.108) |
| `woman_case_and_loo` | Nadia Laraki (anp) | `eep_public` | `state_appointment` | 142 | 55,00 | 7,0 | 0,079 | LOO_coef=+4.572 (delta=-0.246) |
| `woman_case_and_loo` | Fatima Guennouni (srm_rabat_sale_kenitra) | `eep_public` | `state_appointment` | 142 | 53,00 | 5,0 | 0,080 | LOO_coef=+4.573 (delta=-0.244) |
| `woman_case_and_loo` | Rachida Benabdallah (agma) | `listed_private` | `internal_promotion` | 142 | 52,00 | 5,5 | 0,065 | LOO_coef=+4.802 (delta=-0.015) |
| `woman_case_and_loo` | Amina Benkhadra (onhym) | `eep_public` | `state_appointment` | 142 | 49,00 | 1,0 | 0,040 | LOO_coef=+5.327 (delta=+0.509) |
| `woman_case_and_loo` | Habiba Laklalech (onda) | `eep_public` | `state_appointment` | 142 | 49,00 | 1,0 | 0,008 | LOO_coef=+5.881 (delta=+1.064) |
| `woman_case_and_loo` | Mounia Boucetta (madaef) | `eep_public` | `internal_promotion` | 142 | 47,00 | -1,0 | 0,057 | LOO_coef=+4.220 (delta=-0.597) |
| `woman_case_and_loo` | Naoual Ben Amar (label_vie) | `listed_private` | `internal_promotion` | 142 | 45,00 | -1,5 | 0,021 | LOO_coef=+5.571 (delta=+0.754) |
| `subgroup_sensitivity` | excl_state_appointment_women | `private_only_F` | `non_state` | 138 | 4,67 | -0,2 | 0,334 | F_remaining=3 |
| `subgroup_sensitivity` | excl_private_women | `state_only_F` | `state_appointment` | 140 | 4,96 | 0,1 | 0,092 | F_remaining=5 |

### 3.2 Répertoire complet des cas déviants (`m7_deviant_cases_profiles.csv`)
| Type | Société | Dirigeant | Accession | Âge déb. | École | Fonction | C.A. T25 | Institutions |
|---|---|---|---|---|---|---|---|---|
| `woman_non_family_ceo` | `agma` | Rachida Benabdallah | `internal_promotion` | 52,0 | École Polytechnique | `general_management` | 0 | — |
| `woman_non_family_ceo` | `anp` | Nadia Laraki | `state_appointment` | 55,0 | École des Ponts ParisTech | `public_administration` | 0 | — |
| `woman_non_family_ceo` | `atlantic_re` | Ouafae Mriouah | `internal_promotion` | — | EMI Rabat | `finance_audit` | 1 | — |
| `woman_non_family_ceo` | `bcp` | Naziha Belkeziz | `internal_promotion` | 56,0 | Université Hassan II de Casablanca | `finance_audit` | 1 | cgem_patronat |
| `woman_non_family_ceo` | `centrale_danone` | Nathalie Alquier | `foreign_parent_transfer` | — | HEC Paris | `commercial_marketing` | 0 | — |
| `woman_non_family_ceo` | `cfg_bank` | Souad Benbachir Hassani | `internal_promotion` | — | ESSEC Business School | `finance_audit` | 1 | — |
| `woman_non_family_ceo` | `fonds_mohammed_vi` | Nezha Hayat | `state_appointment` | 62,0 | ESSEC Business School | `finance_audit` | 0 | regulator_central_bank |
| `woman_non_family_ceo` | `immorente_invest` | Soumaya Tazi | `external_private_hire` | — | École des Ponts ParisTech | `finance_audit` | 1 | — |
| `woman_non_family_ceo` | `label_vie` | Naoual Ben Amar | `internal_promotion` | 45,0 | EMI Rabat | `commercial_marketing` | 0 | — |
| `woman_non_family_ceo` | `madaef` | Mounia Boucetta | `internal_promotion` | 47,0 | EMI Rabat | `public_administration` | 0 | — |
| `woman_non_family_ceo` | `marchica_med` | Loubna Boutaleb | `state_appointment` | — | EMI Rabat | `operations_engineering` | 0 | — |
| `woman_non_family_ceo` | `nexans_maroc` | Selma Alami | `internal_promotion` | — | nan | `operations_engineering` | 0 | — |
| `woman_non_family_ceo` | `onda` | Habiba Laklalech | `state_appointment` | 49,0 | École Polytechnique | `strategy_consulting` | 2 | — |
| `woman_non_family_ceo` | `onhym` | Amina Benkhadra | `state_appointment` | 49,0 | École des Mines de Nancy | `public_administration` | 1 | government_minister |
| `woman_non_family_ceo` | `srm_rabat_sale_kenitra` | Fatima Guennouni | `state_appointment` | 53,0 | EMI Rabat | `operations_engineering` | 0 | — |
| `woman_non_family_ceo` | `srm_tanger_tetouan_al_hoceima` | Bouchra Drissi Kamili | `state_appointment` | — | nan | `public_administration` | 0 | — |
| `woman_non_family_ceo` | `aircelle_maroc` | Wassima El Moutaouakil | `internal_promotion` | 43,0 | ENSAM Meknès | `operations_engineering` | 0 | — |
| `woman_non_family_ceo` | `al_mada` | Noufissa Kessar | `internal_promotion` | — | EPFL | `finance_audit` | 3 | — |
| `woman_non_family_ceo` | `safran_aircraft_engine_services_morocco` | Zahira Bouaouda | `internal_promotion` | 50,0 | ISCAE | `finance_audit` | 0 | — |
| `woman_non_family_ceo` | `smt_tabacs` | Alina Vicovan | `foreign_parent_transfer` | — | Open University Business School | `general_management` | 0 | — |
| `woman_non_family_ceo` | `toyota_du_maroc` | Salma Moukbil | `internal_promotion` | 36,0 | Université Al Akhawayn (AUI) | `commercial_marketing` | 0 | — |
| `non_ge_masi_eep_ceo` | `addoha` | Anas Sefrioui | `founder` | 31,0 | Autodidacte | `entrepreneur_founder` | 1 | — |
| `non_ge_masi_eep_ceo` | `afriquia_gaz` | Ali Wakrim | `family_heir` | — | Université de Pau et des Pays de l'Adour (UPPA) | `general_management` | 0 | — |
| `non_ge_masi_eep_ceo` | `akdital` | Rochdi Talib | `founder` | 53,0 | Faculté de Médecine et de Pharmacie de Casablanca | `entrepreneur_founder` | 1 | cgem_patronat |
| `non_ge_masi_eep_ceo` | `al_barid_bank` | Al-Amine Nejjar | `state_appointment` | 56,0 | Université Paris-Dauphine | `finance_audit` | 0 | ministerial_cabinet |
| `non_ge_masi_eep_ceo` | `aradei_capital` | Nasser Benjelloun | `internal_promotion` | — | Université Paris-Dauphine | `finance_audit` | 0 | — |
| `non_ge_masi_eep_ceo` | `atlantasanad` | Mohamed Hassan Bensalah | `family_heir` | 50,0 | Université Paris-Sorbonne | `general_management` | 3 | cgem_patronat;royal_commission_csmd |
| `non_ge_masi_eep_ceo` | `barid_al_maghrib` | Ahmed Amin Benjelloun Touimi | `state_appointment` | 52,0 | Université Pierre-et-Marie-Curie (Paris VI) | `finance_audit` | 0 | — |
| `non_ge_masi_eep_ceo` | `bcp` | Naziha Belkeziz | `internal_promotion` | 56,0 | Université Hassan II de Casablanca | `finance_audit` | 1 | cgem_patronat |
| `non_ge_masi_eep_ceo` | `cmt` | Abdellah Mouttaqi | `internal_promotion` | 50,0 | Université Cadi Ayyad | `public_administration` | 0 | royal_commission_csmd |
| `non_ge_masi_eep_ceo` | `cosumar` | Imad Ghammad | `internal_promotion` | — | Institut Galilée - Université Paris XIII | `operations_engineering` | 0 | cgem_patronat |
| `non_ge_masi_eep_ceo` | `ctm` | Ezzoubeir Errhaimini | `internal_promotion` | — | Université Al Akhawayn (AUI) | `finance_audit` | 0 | cgem_patronat |
| `non_ge_masi_eep_ceo` | `dari_couspate` | Hassan Khalil | `family_heir` | 39,0 | Université de Lyon | `operations_engineering` | 0 | — |
| `non_ge_masi_eep_ceo` | `hps` | Abdeslam Alaoui Smaili | `founder` | 29,0 | Université Paul-Sabatier Toulouse | `entrepreneur_founder` | 0 | — |
| `non_ge_masi_eep_ceo` | `laprophan` | Farid Bennis | `family_heir` | — | Université de Montpellier | `general_management` | 0 | cgem_patronat |
| `non_ge_masi_eep_ceo` | `les_eaux_minerales_d_oulmes` | Mohamed Hassan Bensalah | `family_heir` | 23,0 | Université Paris-Sorbonne | `general_management` | 3 | cgem_patronat;royal_commission_csmd |
| `non_ge_masi_eep_ceo` | `mdjs` | Younes El Mechrafi | `state_appointment` | 44,0 | Université de Lille | `operations_engineering` | 0 | ministerial_cabinet |
| `non_ge_masi_eep_ceo` | `microdata` | Hassane Amor | `founder` | — | Université de Toulouse | `entrepreneur_founder` | 0 | — |
| `non_ge_masi_eep_ceo` | `residences_dar_saada` | Fayçal Idrissi Qaitouni | `internal_promotion` | 41,0 | IAE Toulouse (Université Toulouse I) | `finance_audit` | 0 | — |
| `non_ge_masi_eep_ceo` | `salafin` | Aziz Cherkaoui | `internal_promotion` | 51,0 | Université de Grenoble | `finance_audit` | 0 | — |
| `non_ge_masi_eep_ceo` | `sonasid` | Ismaïl Akalay | `external_private_hire` | 57,0 | Université Pierre-et-Marie-Curie (Paris VI) | `operations_engineering` | 0 | cgem_patronat |
| `non_ge_masi_eep_ceo` | `t2s_group` | Abderraouf Sordo | `founder` | 33,0 | Université Paul-Sabatier Toulouse | `entrepreneur_founder` | 0 | — |
| `legal_hr_ceo` | `aluminium_du_maroc` | Abdelouahed El Alami | `family_heir` | — | nan | `legal_hr` | 0 | — |
| `legal_hr_ceo` | `holcim_maroc` | Jean-Marie Schmitz | `foreign_parent_transfer` | 55,0 | Sciences Po Paris | `legal_hr` | 0 | — |
| `legal_hr_ceo` | `holcim_maroc_legacy` | Rachid Seffar | `internal_promotion` | — | Université de Technologie de Compiègne (UTC) | `legal_hr` | 0 | — |
| `legal_hr_ceo` | `lafarge_ciments` | Jean-Marie Schmitz | `foreign_parent_transfer` | 55,0 | Sciences Po Paris | `legal_hr` | 0 | — |
| `legal_hr_ceo` | `leoni_morocco` | Hicham Hannioui | `internal_promotion` | — | nan | `legal_hr` | 0 | — |
| `legal_hr_ceo` | `marsa_maroc` | Said Asbaai | `internal_promotion` | — | EHTP Casablanca | `legal_hr` | 0 | — |
| `strategy_consulting_ceo` | `eqdom` | Amine Lahrichi | `internal_promotion` | — | ESCP Business School | `strategy_consulting` | 0 | — |
| `strategy_consulting_ceo` | `masen` | Tarik Ameziane Moufaddal | `state_appointment` | 45,0 | EMI Rabat | `strategy_consulting` | 0 | cgem_patronat |
| `strategy_consulting_ceo` | `sanlam_maroc` | Yahia Chraïbi | `internal_promotion` | 38,0 | ESCP Business School | `strategy_consulting` | 0 | — |
| `ma_ge_top25_ceo` | `cfg_bank` | Younes Benjelloun | `internal_promotion` | 54,0 | ISCAE | `finance_audit` | 0 | — |
| `young_non_family_ceo_lt38` | `aradei_capital` | Nawfal Bendefa | `external_private_hire` | 36,0 | University of Florida | `finance_audit` | 0 | — |
| `young_non_family_ceo_lt38` | `attijariwafa_bank` | Abdelaziz El Alami Hassani | `state_appointment` | 30,0 | HEC Paris | `public_administration` | 0 | — |
| `young_non_family_ceo_lt38` | `bcm` | Abdelaziz El Alami Hassani | `internal_promotion` | 34,0 | HEC Paris | `public_administration` | 0 | — |
| `young_non_family_ceo_lt38` | `cash_plus` | Hazim Sebbata | `external_private_hire` | 37,0 | ENCG Settat | `general_management` | 0 | — |
| `young_non_family_ceo_lt38` | `cdg_group` | Mustapha Bakkoury | `state_appointment` | 37,0 | École des Ponts ParisTech | `finance_audit` | 0 | — |
| `young_non_family_ceo_lt38` | `cnia_saada` | Ahmed Mehdi Tazi | `internal_promotion` | 36,0 | Télécom SudParis (ex-INT) | `strategy_consulting` | 0 | — |
| `young_non_family_ceo_lt38` | `immorente_invest` | Khalil Mengad | `internal_promotion` | 37,0 | HEC Paris | `finance_audit` | 0 | — |
| `young_non_family_ceo_lt38` | `marsa_maroc` | Mohammed Abdeljalil | `state_appointment` | 37,0 | École des Ponts ParisTech | `operations_engineering` | 0 | — |
| `young_non_family_ceo_lt38` | `odep` | Mohammed Abdeljalil | `state_appointment` | 37,0 | École des Ponts ParisTech | `operations_engineering` | 0 | — |
| `young_non_family_ceo_lt38` | `oncf` | Karim Ghellab | `state_appointment` | 33,0 | École des Ponts ParisTech | `public_administration` | 0 | — |
| `young_non_family_ceo_lt38` | `rebab_company` | Khaleefa Almheiri | `foreign_parent_transfer` | 36,0 | University of Wisconsin-Madison | `general_management` | 0 | — |
| `young_non_family_ceo_lt38` | `salafin` | Amine Bouabid | `internal_promotion` | 34,0 | INSEA Rabat | `finance_audit` | 0 | — |
| `young_non_family_ceo_lt38` | `sni` | Hassan Bouhemou | `internal_promotion` | 37,0 | École Polytechnique | `finance_audit` | 0 | — |
| `young_non_family_ceo_lt38` | `soread_2m` | Salim Cheikh | `state_appointment` | 36,0 | ISCAE | `commercial_marketing` | 0 | — |
| `young_non_family_ceo_lt38` | `totalenergies_marketing_maroc` | Arnaud Le Foll | `foreign_parent_transfer` | 35,0 | École Polytechnique | `strategy_consulting` | 0 | — |
| `young_non_family_ceo_lt38` | `vicenne` | Adil Bennani | `internal_promotion` | 32,0 | ESG Paris (PSB) | `commercial_marketing` | 0 | cgem_patronat |
| `young_non_family_ceo_lt38` | `wafabank` | Abdelhak Bennani | `external_private_hire` | 31,0 | École Supérieure de Commerce (ESC) | `finance_audit` | 0 | — |

---

## 4. Invariants vivants & quadruple validation (`D-48`, `D-49`)

- **`scripts/validate_data.py`** : valide désormais **5 CSV** (`companies.csv`, `individuals.csv`, `mandates.csv`, `board_seats.csv`, `institutional_roles.csv`) + `signals.jsonl` (`all(is_deep_url)`, FKs, énumérations, unicité `(company_id, director_id)`).
- **`tests/test_data_invariants.py`** : ajout de `L3_BOARD_SEATS_INTEGRITY` (`HARD`, couvrant `25/25` Top 25 MASI), `L3_INSTITUTIONAL_ROLES_INTEGRITY` (`HARD`) et des 4 nouvelles tables `m7_*.csv` (`34` CSV au total).
- **Quadruple validation** : `validate_data.py` **`STATUT : OK (0 erreur)`** | `run_all.py` **`exit 0`** (`34` CSV, `packet5_analysis.md` `785` lignes) | `run_invariants.py` **`OK (0 HARD, 0 SOFT non acquitté)`** | `pytest` **`6 passed`**.
