# Rapport de calibration — Task Packet 2 (`morocco-ceo-study`)

**Date de référence de la coupe :** 30 décembre 2026  
**Périmètre :** arbitrage complet de `data/companies.csv` (seuil 1,5 Md MAD + arbitrages `A1`–`A7`), mise en conformité publique du dépôt (`data/raw/` exclu de Git, loi 09-08 / RGPD), et collecte exhaustive des dirigeants exécutifs numéro 1 en poste au 30 décembre 2026 (`role_type = CEO`, `is_current_2026 = true`).  
**Hors périmètre (packets suivants) :** historique 2000–2025 (Packet 3) et groupe de contrôle COMEX/DGD N-1 (Packet 4).

---

## 1. Synthèse des arbitrages `companies.csv` et hygiène du dépôt public

- **Hygiène Git publique** : `data/raw/` ajouté à `.gitignore` et retiré de l'index Git (`git rm -r --cached data/raw/`). Contrôle automatisé dans `scripts/validate_data.py` : **`git ls-files data/raw/` est strictement vide**.
- **Évolution Packet 1 → Packet 2 (`data/companies.csv`)** :
  - **255 → 252 lignes** (retrait des 3 entités non-MASI / non-EEP / hors Top 100 < 1,5 Md MAD : `gromic`, `savola_morocco`, `lc_waikiki_maroc`, décision `D-11`).
  - **232 entités actives**, **20 historiques** (`merged`/`delisted`), **191 consolidées `top_level`**.
  - **81 sociétés actives MASI 2026** dont **79 / 81 (97,5 %)** dotées désormais d'un chiffre d'affaires / PNB / Primes vérifié sur **l'exercice 2025** (+29 valeurs complétées ; seules `ennakl_automobiles` publiant en TND et `ib_maroc` en difficulté de reporting restent vides).
  - **Nouvelles colonnes booléennes** : `is_joint_venture = true` (**5**), `is_holding_head = true` (**20**), `is_public_agency = true` (**7**), `has_autonomous_ceo = true` (**230**).
  - **Reclassements `ownership_regime` (actifs)** : `listed_private` (**66**), `unlisted_family` (**60**), `foreign_subsidiary` (**58**), `eep_public` (**41**), `mutual_or_cooperative` (**4**), `mixed_state_private` (**3** : `bcp`, `maroc_leasing`, `jesa`).
  - **Architecture de gouvernance (actifs)** : `moniste_dissocie` (**99**), `moniste_cumule` (**80**), `eep_conseil_admin` (**33**), `dualiste` (**15**), `autre` (**5**).
  - **Corrections factuelles (`D-19`)** : `sopriam` (100 % Stellantis début 2025), `stam` (60 % TGCC mai 2025), `ctm` (O Capital Group ~79,8 %, hors CDG), `marsa_maroc` (60 % public / Tanger Med Dev Log), `cih_bank` (> 50 % CDG), `bgn_energy_maroc` & `global_engines` (`foreign_subsidiary`), `laprophan` (famille Bennis), `alf_sahel` (groupe Mohemmane), `winxo` (Hogespar / H. Agzenai), `mutuelle_taamine_chaabi` (dissociée de MAMDA).
- **Population CEO collectée** :
  - **`data/individuals.csv`** : **221 dirigeants uniques** (dont 7 multi-mandats dédupliqués).
  - **`data/mandates.csv`** : **229 mandats CEO courants** couvrant **229 / 230** entités `has_autonomous_ceo = true` (+ 1 vacance explicitement documentée : `agence_bouregreg`).

---

## 2. Taux de complétude biographique (`data_completeness_score`, 10 critères)

Le score est calculé automatiquement sur 10 critères binaires vérifiés (`gender`, `primary_school_name`, `primary_school_category`, `primary_study_country`, `dominant_function_pre_ceo`, `public_sector_stint`, `consulting_or_ib_stint`, `international_career`, `start_date`, `accession_mode`).

- **Global (`n = 221` dirigeants uniques)** : Moyenne = **0,72** | Médiane = **0,90** | Part ≥ 0,70 = **139 (62,9 %)** | Part < 0,40 = **36 (16,3 %)**.

### Ventilation par `ownership_regime` (au niveau des `229` mandats courants)

| Régime de propriété | Mandats (`n`) | Score moyen | Score médian | Part ≥ 0,70 | Part < 0,40 | École connue | Date prise de poste connue |
|---|---:|---:|---:|---:|---:|---:|---:|
| `eep_public` | 40 | **0,91** | 1,00 | 85,0 % | **0,0 %** | 33 / 40 | 39 / 40 |
| `listed_private` | 66 | **0,83** | 1,00 | 74,2 % | **4,5 %** | 46 / 66 | 55 / 66 |
| `foreign_subsidiary` | 56 | **0,63** | 0,70 | 53,6 % | 17,9 % | 32 / 56 | 33 / 56 |
| `mutual_or_cooperative` | 4 | **0,62** | 0,65 | 50,0 % | 25,0 % | 2 / 4 | 2 / 4 |
| `unlisted_family` | 60 | **0,61** | 0,65 | 50,0 % | **36,7 %** | 28 / 60 | 27 / 60 |
| `mixed_state_private` | 3 | **0,60** | 0,40 | 33,3 % | 0,0 % | 1 / 3 | 2 / 3 |

*Constat majeur :* l'écart de transparence est massif entre la sphère régulée/publique (**EEP 0,91** et **cotées privées 0,83**, avec des médianes à **1,00**) et le secteur privé non coté / filiales étrangères non cotées (**`unlisted_family` 0,61** dont **36,7 %** sous 0,40 ; **`foreign_subsidiary` 0,63**). Sur les **81 sociétés MASI** (tous régimes confondus), le score moyen atteint **0,85** (médiane **1,00**).

---

## 3. Premiers ordres de grandeur descriptifs bruts

### 3.1 Genre et nationalité (`n = 221` dirigeants uniques)

- **Genre** : `M` = **201 (91,0 %)** | `F` = **20 (9,0 %)** *(ex. Noufissa Kessar / Al Mada, Naziha Belkeziz / BCP, Nezha Hayat / FM6I, Amina Benkhadra / ONHYM, Ouafae Mriouah / Atlantic Re, Loubna Boutaleb / Marchica Med, Fatima Guennouni / SRM RSK, Bouchra Drissi Kamili / SRM TTA, Soukayna Akhannouch / Akwa Group, Lamia Tazi / Sothema, Naoual Ben Amar / Label'Vie, Rita Maria Zniber / Diana Holding, Saïda Karim Lamrani / Safari Group & SMEIA, Wassima El Moutaouakil / Safran Nacelles Morocco, Zahira Bouaouda / SAESM, Lamia Berrada / Laboratoires Bottu, Salma Moukbil / Toyota du Maroc, Jacqueline Mathias / Balima, Alina Vicovan / SMT, Olla Saleh Mohammad / BGN Energy Maroc)*.
- **Nationalité** : `MA` = **181 (81,9 %)** | `unknown` = **25 (11,3 %)** | `FR` = **9 (4,1 %)** | `FR;MA` = **2 (0,9 %)** | `TR`, `AE`, `TN`, `DE` = **1 chacun (0,5 %)**.

### 3.2 Formation supérieure et pays d'étude (`n = 221`)

| `primary_school_category` | Nombre | Part | `primary_study_country` | Nombre | Part |
|---|---:|---:|---|---:|---:|
| `unknown` | 82 | 37,1 % | `unknown` | 84 | 38,0 % |
| `fr_grande_ecole_ing` | 41 | 18,6 % | `FR` | 81 | 36,7 % |
| `ma_grande_ecole_ing` | 23 | 10,4 % | `MA` | 38 | 17,2 % |
| `fr_grande_ecole_com` | 23 | 10,4 % | `CH` | 4 | 1,8 % |
| `fr_university` | 17 | 7,7 % | `CA` | 3 | 1,4 % |
| `intl_europe_other` | 14 | 6,3 % | `ES` | 3 | 1,4 % |
| `ma_grande_ecole_com` | 7 | 3,2 % | `BE` | 3 | 1,4 % |
| `ma_university` | 6 | 2,7 % | `US` | 2 | 0,9 % |
| `intl_north_america` | 5 | 2,3 % | `TR`, `TN`, `RU` | 1 chacun | 0,5 % |
| `other_or_self_taught` | 3 | 1,4 % | — | — | — |

*Parmi les 139 dirigeants à formation documentée :* **58,3 %** ont suivi leur formation principale en France (dont **81/137** pays connus = **59,1 %**), contre **27,7 %** au Maroc.

### 3.3 Mode d'accession (`n = 229` mandats) et fonction dominante pré-CEO (`n = 221`)

| `accession_mode` (mandats) | `n` | Part | `dominant_function_pre_ceo` (individus) | `n` | Part |
|---|---:|---:|---|---:|---:|
| `internal_promotion` | 58 | 25,3 % | `general_management` | 69 | 31,2 % |
| `state_appointment` | 38 | 16,6 % | `operations_engineering` | 47 | 21,3 % |
| `family_heir` | 34 | 14,8 % | `finance_audit` | 32 | 14,5 % |
| `founder` | 29 | 12,7 % | `entrepreneur_founder` | 24 | 10,9 % |
| `external_private_hire` | 27 | 11,8 % | `commercial_marketing` | 17 | 7,7 % |
| `unknown` | 23 | 10,0 % | `unknown` | 15 | 6,8 % |
| `foreign_parent_transfer` | 20 | 8,7 % | `public_administration` | 12 | 5,4 % |
| — | — | — | `strategy_consulting` | 4 | 1,8 % |
| — | — | — | `legal_hr` | 1 | 0,5 % |

### 3.4 Passages de carrière (`n = 221`)

- **`public_sector_stint`** : `true` = **60 (27,1 %)** | `false` = **86 (38,9 %)** | `unknown` = **75 (33,9 %)**.
- **`consulting_or_ib_stint`** : `true` = **20 (9,0 %)** | `false` = **115 (52,0 %)** | `unknown` = **86 (39,0 %)**.
- **`international_career`** : `true` = **87 (39,4 %)** | `false` = **44 (19,9 %)** | `unknown` = **90 (40,7 %)**.

### 3.5 Top 10 des écoles et Top 10 des employeurs antérieurs (incubateurs)

| Rang | École (`primary_school_name`) | `n` | Employeur antérieur (`prior_key_employers`) | `n` |
|---:|---|---:|---|---:|
| 1 | **EMI Rabat** | 12 | **Attijariwafa Bank** | 7 |
| 2 | **CentraleSupélec (ex-ECP)** | 6 | **Procter & Gamble** | 6 |
| 3 | **HEC Paris** | 5 | **CDG** | 6 |
| 4 | **ISCAE** | 4 | **Ministère des Finances** | 5 |
| 5 | **ESSEC** | 3 | **OCP** | 4 |
| 6 | **ESTP Paris** | 3 | **Diana Holding** | 3 |
| 7 | **ESCP Business School** | 3 | **BCP** | 3 |
| 8 | **École Polytechnique** | 3 | **Akwa Group** | 3 |
| 9 | **EPFL** | 3 | **ANRT** | 3 |
| 10 | **EHTP Casablanca** | 3 | **Redal** | 3 |

---

## 4. Cas limites rencontrés et documentés

### 4.1 Cumuls de mandats de direction générale (**7 dirigeants**, 15 mandats)
- **Mohamed Hassan Bensalah** (3 mandats) : `holmarcom`, `atlantasanad`, `les_eaux_minerales_d_oulmes`.
- **Othman Benjelloun** (2) : `o_capital_group`, `bank_of_africa`.
- **Imad Toumi** (2) : `managem`, `smi`.
- **Yahia Chraïbi** (2) : `sanlam_maroc`, `allianz_maroc` *(DG par intérim depuis le 07/04/2026 pour le rapprochement SanlamAllianz)*.
- **Ismaïl Akalay** (2) : `sonasid`, `longometal_afrique`.
- **Saïda Karim Lamrani** (2) : `safari_group`, `smeia`.
- **Yves Peyrot des Gachons** (2) : `stellantis_maroc`, `sopriam` *(jusqu'au 31/12/2026)*.

### 4.2 Vacance, intérims et entités sans CEO autonome
- **`agence_bouregreg`** (`[VACANCE_DOCUMENTEE]`) : aucune nomination permanente publiée depuis le départ de Saïd Zarrou (juillet 2021) et l'intérim d'Housni El Ghazaoui (nommé à Al Omrane en mai 2023).
- **`fujikura_kenitra`** (`has_autonomous_ceo = false`, `[DIRIGEANT_NON_PUBLIC]`) : aucun DG pays vérifiable publiquement pour la S.A.S. de Kénitra.
- **`nexteer_automotive_morocco`** (`has_autonomous_ceo = false`) : gérant légal régional (VP EMEASA Albert Aurelio Rodriguez) ; directeur d'usine/site local mentionné dans les annuaires sans mandat exécutif autonome consolidé.
- **`maghreb_steel`** : Hatim Senhaji (intérim juillet 2019 puis confirmé DG).

### 4.3 Transitions annoncées au 1er janvier 2027 ou réorganisations en cours
- **`saham_bank`** : Ahmed El Yacoubi maintenu au 30/12/2026 ; **Moulay Mhamed Elalamy** nommé Président du Directoire à effet au **01/01/2027**.
- **`eqdom`** : Amine Lahrichi maintenu au 30/12/2026 ; **Rkia Bensaid** annoncée DG au **01/01/2027** (A. Lahrichi passant PCA).
- **`stellantis_maroc` & `sopriam`** : Yves Peyrot des Gachons maintenu jusqu'au 31/12/2026 ; **Matthieu Tenenbaum** nommé successeur au **01/01/2027**.
- **`bmci` / `credit_du_maroc`** : post-acquisition de 66,74 % de BMCI par Holmarcom (30/11/2026), Hicham Seffa et Ali Benkirane demeurent en poste au 30/12/2026 ; réorganisation annoncée du pôle bancaire.
- **`soread_2m`** : Salim Cheikh maintenu au 30/12/2026 ; suite à la prise de contrôle majoritaire par la SNRT (avril 2026), aucune nomination officielle de successeur n'a encore été publiée.

### 4.4 Dirigeants à très faible traçabilité biographique (`data_completeness_score ≤ 0,20` : 22 individus)
Principalement des **dirigeants d'entreprises familiales/industrielles non cotées et de sous-traitants auto** dont les noms figurent dans les registres publics (OMPIC/Kerix) mais sans CV, diplôme ni date de nomination publiés : `casa_grains`, `belhassan_group`, `madec`, `okay_energy`, `gazafric` (`0,10`) ; `sefamar`, `petromin_oils`, `ziz_carburants`, `lear_automotive_morocco`, `rebab_company`, `somasteel`, `bb_energy_morocco`, `riva_industrie`, `snce`, `copag`, `coficab_maroc`, `safi_energy_company`, `sofa`, `imacab`, `tractafric_motors`, `ficosa_international_maroc`, `yazaki_morocco` (`0,20`).

---

## 5. Nouveaux signaux faibles (`data/signals.jsonl` : 68 signaux au total, +54 ajoutés)

1. **Vague de nominations Art. 49 et rajeunissement/féminisation des EEP** : nominations du Conseil des ministres jusqu'au **14 décembre 2026** (`credit_agricole_du_maroc` / Omar Lahlou, `amee` / Jauad El Kharraz), mai 2025 (`fonds_mohammed_vi` / Nezha Hayat, `tamwilcom` / Said Jabrani), juin 2024 (`onee`, `masen`, `onda`, `adm`, `anp`), et déploiement des **7 SRM** (2 femmes DG).
2. **Turnover soutenu 2025–2026 sur le MASI et les holdings** : succession à **Al Mada** (Noufissa Kessar, janv. 2026, 1re femme PDG du holding), `cosumar`, `lesieur_cristal`, `totalenergies_marketing_maroc`, `holcim_maroc`, `aradei_capital`, `vicenne`, `auto_hall`, `sbm`, `cash_plus`, `snep`, `stokvis_nord_afrique`, `fenie_brossette`, `s2m`, `cartier_saada`, `marjane_holding`, `azura_group`, `nexans_maroc`, `centrale_danone`.
3. **Marocanisation des filiales étrangères et M&A** : très forte présence de dirigeants marocains à la tête de filiales industrielles, d'ingénierie et de services étrangères (Renault Maroc, Veolia Maroc, Centrale Danone, Nexans, Cegelec, Sogea, Bymaro, Safran, Toyota, Dika, Varun Beverages, Air Arabia Maroc), MBO d'Intelcia, acquisition de STAM par TGCC, rachat de Sopriam par Stellantis, transition Amendis → SRM TTA (fin de concession 2026) vs Redal (échéance 2028).
4. **Anomalies de référentiels et détresse financière** : divergence publique sur `salam_gaz`, co-listage à `belhassan_group`, confusion historique `mutuelle_taamine_chaabi` / MAMDA, difficultés financières signalées à `koutoubia_holding` et `ib_maroc`.

---

## 6. Validation finale

`python scripts/validate_data.py` → **Code retour `0` — OK (0 erreur, 1 avertissement attendu : `agence_bouregreg` `[VACANCE_DOCUMENTEE]`)**.  
`git ls-files data/raw/` → **vide**.
