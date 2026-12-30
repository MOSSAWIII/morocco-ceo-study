# Rapport de calibration — Task Packet 3 (`morocco-ceo-study`)

**Date de référence :** 30 décembre 2026  
**Périmètre :** purge définitive de `data/raw/` dans l'historique Git public, rattrapage ciblé des fiches 2026 incomplètes (MASI & `mixed_state_private`), et reconstitution du panel longitudinal des dirigeants exécutifs numéro 1 (**1er janvier 2000 – 30 décembre 2026**) sur les **146 entités** avec `in_longitudinal_panel_2000_2026 = true` (81 MASI actives, 39 EEP non-MASI, 6 autres actives du panel, et 20 entités historiques `merged`/`delisted`).  
**Hors périmètre :** groupe de contrôle COMEX/DGD N-1 (Packet 4).

---

## 1. Purge Git, volumes et couverture

### 1.1 Hygiène de l'historique Git public
- `data/raw/` a été sauvegardé localement hors dépôt, purgé intégralement de l'historique Git (`git filter-branch` + suppression `refs/original/` + `git reflog expire` + `git gc --prune=now --aggressive`), poussé avec `git push --force origin main` (`4571fd2`), puis restauré localement (ignoré par `.gitignore`).
- Contrôles automatisés dans `scripts/validate_data.py` : **`git ls-files data/raw/` vide** ET **`git log --all --stat -- data/raw` vide**.

### 1.2 Rattrapage ciblé 2026 (MASI + `mixed_state_private`)
- Sur les **19 fiches** 2026 identifiées sous `0,70` : **16 profils enrichis**, **39 / 101 champs manquants vérifiés et comblés** (les autres restant `unknown`/`""` faute de source publique vérifiable ; des CV homonymes non corroborés sur Rekrute ont été explicitement écartés).
- La complétude moyenne de la coupe 2026 sur **MASI + `mixed_state_private` (`n = 83`)** atteint désormais **0,89** (médiane **1,00**), et le nombre de profils `< 0,70` est tombé de **19 à 10**.

### 1.3 Volumes cumulés de la base (`2000–2026`)

| Indicateur | Packet 2 | **Packet 3 (cumulé)** | Évolution |
|---|---:|---:|---:|
| Entités (`data/companies.csv`) | 252 | **252** | = (`146` panel longitudinal) |
| Dirigeants uniques (`data/individuals.csv`) | 221 | **432** | **+211** nouveaux (`45` réutilisations inter-lots incl. fusion `mohammed_abdeljalil`) |
| Mandats CEO (`data/mandates.csv`) | 229 | **485** | **+256** historiques 2000–2025 |
| Dont mandats sur le panel 2000–2026 (`n = 146` entités) | — | **381** | Coupe longitudinale homogène |
| Signaux faibles (`data/signals.jsonl`) | 68 | **110** | **+42** signaux |
| Erreurs de validation (`scripts/validate_data.py`) | 0 | **0** | 6 avertissements vérifiés (1 vacance + 5 proximités homonymes distincts) |

### 1.4 Trous chronologiques résiduels (`2000–2010` principalement)

Sur les **76 entrées** de couverture documentées en collecte (incluant les créations post-2000 légitimes comme les 7 SRM 2024–2025, FM6I, MASEN, Ithmar Capital, Al Barid Bank, AMEE, Marchica Med, AMDL, ainsi que les renvois `ONE`/`ONEP`/`ODEP` traités en H4), les principaux **vrais trous chronologiques résiduels** où un prédécesseur n'a pu être confirmé avec certitude sont :
- **MASI (`H1`–`H2`)** : `bcp` (`2000-01`..`2001-01`), `marsa_maroc` (`2021-10`..`2023-05`), `taqa_morocco` (`2000-01`..`2007-02`, ère ABB/CMS), `sanlam_maroc` (`2000-01`..`2005-01`, ère ARIG), `cosumar` (`2000-01`..`2002-12`), `cih_bank` (`2003-09`..`2004-07`), `credit_du_maroc` (`2000-01`..`2001-09`), `totalenergies_marketing_maroc` (`2000-01`..`2005`), `bmci` (`2000-01`..`2003-11`), `sonasid` (`2000-01`..`2005-12`), `cmt` (`2000-01`..`2008-05` pré-IPO), `cfg_bank` (`2000-01`..`2015-05` pré-licence bancaire), `auto_nejma` (`2000-01`..`2006`), `sbm` (`2000`..`2003`), `risma` (`2000`..`2010-04`), `residences_dar_saada` (`2001`..`2011-09`), `jet_energy` (`2012`..`2015`), `eqdom` (`2000`..`2006-04`), `s2m` (`2000`..`2001`), `maghreb_oxygene` (`2000`..`2005-03`), `zellidja` (`2000`..`2008`), `med_paper` (`2000`..`2010`), `rebab_company` (`2000`..`2026`).
- **EEP & Agences (`H3`)** : `tanger_med_group` (`2010–2012`, `2015–2017`), `al_omrane` (`2004–2007`), `cdg_capital` (`2006–2007`), `madaef` (`2007–2014`), `loterie_nationale` (pré-`2012`), `sonarges` (`2008–2010`, `2013–2016`), `agence_bouregreg` (`2017–2018`, `2023–2026`), `snrt` (`2002-12`..`2005-04`), `tamwilcom` (pré-`2006`), `mdjs` (`2000–2009`), `amdl` (`2011–2012`).
- **Entités historiques & 6 actives hors MASI (`H4`)** : `sni` (`2000–2004`), `samir` (`2000`), `delattre_levivier_maroc` (`2000–2001`), `cgi` (`2000`..`2006-03`), `branoma` (`2000–2002`), `sofac` (`2000`..`2003-06`), `nexans_maroc` (`2000–2005`), `jesa` (dates exactes `2010–2025`), `salam_gaz` (`2000`..`2002-05`).

---

## 2. Circulation inter-entreprises (`revolving door`, 2000–2026)

**40 dirigeants uniques** ont occupé le poste de numéro 1 dans **au moins 2 entreprises distinctes** de la base entre 2000 et 2026 (plus **4 retours non consécutifs** à la tête de la même entreprise : Mohammed Koutit / `afric_industries`, Younes Benjelloun / `cfg_bank`, Dalil Guendouz / `onda`, Mohamed Ramsès Arroub / `wafa_assurance`).

| Dirigeant | Entités | Trajectoire chronologique (`company_id` : début..fin) |
|---|---:|---|
| **Mourad Chérif** | **5** | `lesieur_cristal` (1999..2002), `smi` (1999..2002), `managem` (1999-04..2002-04), `ona` (1999-04..2002) → `ocp_group` (2002-04-09..2006-02-15) |
| **Abdelaziz Abarro** | **3** | `cosumar` (2002-12-23..2004-10-29) → `managem` (2004-05..2016-01-28), `smi` (2004-05..2016-01-28) |
| **Ali Fassi-Fihri** | **3** | `onep` (2001-02-07..2012-04), `one` (2008-11-14..2012-04) → `onee` (2012-10-04..2017-10-24) |
| **Driss Bencheikh** | **3** | `centrale_danone` (2004..2013-03-18), `lesieur_cristal` (2010-01-25..2012-01) → `wafa_assurance` (2014-06-03..2015-02) |
| **Mohamed Benchaâboun** | **3** | `bcp` (2008-02..2018-08-20) → `fonds_mohammed_vi` (2022-10-18..2025-05-12) → `maroc_telecom` (2025-02..2026) |
| **Mohamed Hassan Bensalah** | **3** | `holmarcom` (1993..2026), `les_eaux_minerales_d_oulmes` (..2026), `atlantasanad` (2020-09..2026) |
| **Moulay Hafid Elalamy** | **3** | `saham_group` (1995..2026), `cnia_saada` (2005..2013-10), `sanlam_maroc` (2005-02..2013-12) |
| **Abdelaziz El Alami Hassani** | 2 | `attijariwafa_bank` (1968..2003-01-01), `bcm` (1972..2003-01-08) |
| **Abdelmjid Tazlaoui** | 2 | `zellidja` (2019-01..2026), `fenie_brossette` (2019-01-28..2019-08-27) |
| **Adil Bennani** | 2 | `vicenne` (2005-01..2025-03), `auto_nejma` (..2026) |
| **Ahmed Mehdi Tazi** | 2 | `cnia_saada` (2011-01-01..2014-03) → `sanlam_maroc` (2014-04..2017-01) |
| **Ahmed Rahhou** | 2 | `lesieur_cristal` (2003-03..2010-01-25) → `cih_bank` (2009-10-06..2019-06-04) |
| **Anas Houir Alami** | 2 | `barid_al_maghrib` (2006-02-15..2009-06-13) → `cdg_group` (2009-06-13..2015-01-29) |
| **Azeddine Guessous** | 2 | `maghrebail` (2004..2026), `risma` (2010-04..2012-05) |
| **Brahim Laroui** | 2 | `sbm` (2016-12..2021-06) → `lesieur_cristal` (2021-08-01..2024-12-31) |
| **Driss Benhima** | 2 | `one` (1994-03..2001) → `royal_air_maroc` (2006-02-15..2016-02-06) |
| **Housni El Ghazaoui** | 2 | `agence_bouregreg` (2021-07-15..2023-05-19) → `al_omrane` (2023-05..2026) |
| **Imad Toumi** | 2 | `managem` (2016-01-28..2026), `smi` (2016-01..2026) |
| **Ismaïl Akalay** | 2 | `longometal_afrique` (2018-11..2026), `sonasid` (2019-03..2026) |
| **Jean-Marie Grosbois** | 2 | `branoma` (2003..2014-06-20), `sbm` (2003..2014-09) |
| **Jean-Marie Schmitz** | 2 | `lafarge_ciments` (1998-12..2010-02), `holcim_maroc` (1998-12..2010-02) |
| **Khalid Oudghiri** | 2 | `attijariwafa_bank` (2003-01-01..2007-05-24), `bcm` (2003-01-08..2004-10) |
| **Marcel Cobuz** | 2 | `lafarge_ciments` (2015-07..2016-07-13) → `holcim_maroc` (2015-07-01..2018-02) |
| **Marouane Tarafa** | 2 | `fenie_brossette` (2008..2019-01-28), `zellidja` (2008..2019-01) |
| **Mohamed Al Alami** | 2 | `aluminium_du_maroc` (2020-06..2024-06-30) → `promopharm` (2024-07-11..2026) |
| **Mohamed Berrada** | 2 | `ocp_group` (1999-11..2001-08-02) → `royal_air_maroc` (2001-08..2006-02-15) |
| **Mohammed Abdeljalil** | 2 | `odep` (2005-05..2006-12) → `marsa_maroc` (2005..2021-10-07) |
| **Mohammed Fikrat** | 2 | `cosumar` (2004-10-29..2021-10-15) → `credit_agricole_du_maroc` (2023-05-19..2026-12-14) |
| **Mustapha Bakkoury** | 2 | `cdg_group` (2001-08-02..2009-06-13) → `masen` (2009-12-30..2024-05-31) |
| **Othman Benjelloun** | 2 | `o_capital_group` (..2026), `bank_of_africa` (1995..2026) |
| **Rachid Benyakhlef** | 2 | `managem` (2002-12..2004-05), `smi` (2002-12..2004-05) |
| **Saâd Sebbar** | 2 | `lafarge_ciments` (2012-03-06..2015-06), `holcim_maroc` (2012-04..2015-06-30) |
| **Saïd Ahmidouch** | 2 | `cnia_saada` (2000..2005) → `cnss` (2005-03..2019-02) |
| **Saïd Alj** | 2 | `sanam_holding` (1986..2026), `unimer` (1995..2021-09) |
| **Saïd Zarrou** | 2 | `marchica_med` (2008-04..2023-11), `agence_bouregreg` (2018-04..2021-07-15) |
| **Saïda Karim Lamrani** | 2 | `safari_group` (..2026), `smeia` (..2026) |
| **Tarik Ameziane Moufaddal** | 2 | `totalenergies_marketing_maroc` (2019-09-01..2022-03) → `masen` (2024-06-01..2026) |
| **Yahia Chraïbi** | 2 | `sanlam_maroc` (2021-07..2026), `allianz_maroc` (2026-04-07..2026) |
| **Yves Peyrot des Gachons** | 2 | `stellantis_maroc` (2021..2026), `sopriam` (2025..2026) |
| **Zouhaïr Bennani** | 2 | `best_financiere` (1985..2026), `label_vie` (1986..2022-03) |

---

## 3. Complétude et tendances longitudinales par cohorte de nomination (panel 2000–2026, `n = 381` mandats)

Tous les pourcentages sont calculés **sur les profils renseignés**, avec affichage explicite du ratio `n_renseigne / n_total`.

| Cohorte (`start_date`) | Mandats (`n`) | Complétude moy. (méd.) | Femmes (`F`) (`n_renseigne / n`) | `fr_grande_ecole_*` | `ma_grande_ecole_*` | Autres écoles | Couverture école (`n_renseigne / n`) | Passage public (`n_renseigne / n`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`< 2000`** *(en poste en 2000)* | 59 | 0,82 (1,00) | **1,7 %** (1/59) | **66,7 %** | **5,6 %** | 27,8 % | 36 / 59 | 56,0 % (28/50) |
| **`2000–2007`** | 88 | 0,81 (1,00) | **1,1 %** (1/88) | **71,4 %** | **6,1 %** | 22,4 % | 49 / 88 | 56,8 % (42/74) |
| **`2008–2015`** | 84 | 0,84 (1,00) | **2,4 %** (2/84) | **55,6 %** | **13,0 %** | 31,5 % | 54 / 84 | 55,7 % (39/70) |
| **`2016–2020`** | 55 | 0,79 (1,00) | **9,1 %** (5/55) | **44,1 %** | **23,5 %** | 32,4 % | 34 / 55 | 42,1 % (16/38) |
| **`2021–2026`** | 85 | 0,84 (1,00) | **10,6 %** (9/85) | **44,8 %** | **31,0 %** | 24,1 % | 58 / 85 | 47,9 % (34/71) |
| `Date inconnue` | 10 | 0,73 (0,85) | 0,0 % (0/10) | 42,9 % | 0,0 % | 57,1 % | 7 / 10 | 50,0 % (4/8) |

### Deux faits stylisés majeurs sur 2000–2026 :
1. **Rééquilibrage spectaculaire France → Maroc dans la formation des élites** : parmi les profils à formation connue, la part des **Grandes Écoles marocaines** (`EMI`, `EHTP`, `ISCAE`, `INSEA`, `ENSMR`, etc.) est passée de **5,6 % (`< 2000`) et 6,1 % (`2000–2007`) à 31,0 % (`2021–2026`)**, tandis que les **Grandes Écoles françaises** reculaient de **71,4 % à 44,8 %**.
2. **Féminisation progressive mais nette** : la part des femmes parmi les nouveaux numéros 1 nommés sur le panel est passée de **1,1 % (`2000–2007`) à 9,1 % (`2016–2020`) et 10,6 % (`2021–2026`)**.

### Évolution de `accession_mode` par cohorte (`n_renseigne / n`)

| Cohorte | `n_renseigne / n` | `state_appointment` | `internal_promotion` | `external_private_hire` | `foreign_parent_transfer` | `family_heir` | `founder` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`< 2000`** | 57 / 59 | 19 (33,3 %) | 7 (12,3 %) | 1 (1,8 %) | 5 (8,8 %) | 4 (7,0 %) | 21 (36,8 %) |
| **`2000–2007`** | 84 / 88 | 29 (34,5 %) | 23 (27,4 %) | 19 (22,6 %) | 10 (11,9 %) | 2 (2,4 %) | 1 (1,2 %) |
| **`2008–2015`** | 83 / 84 | 25 (30,1 %) | 23 (27,7 %) | 11 (13,3 %) | 17 (20,5 %) | 5 (6,0 %) | 2 (2,4 %) |
| **`2016–2020`** | 55 / 55 | 8 (14,5 %) | 16 (29,1 %) | 12 (21,8 %) | 13 (23,6 %) | 5 (9,1 %) | 1 (1,8 %) |
| **`2021–2026`** | 84 / 85 | 31 (36,9 %) | 28 (33,3 %) | 11 (13,1 %) | 11 (13,1 %) | 3 (3,6 %) | 0 (0,0 %) |

### Durée des mandats achevés par `ownership_regime` (panel 2000–2026, `is_current_2026 = false`)

| Régime de propriété | Mandats achevés (`n`) | Durée moyenne (ans) | Durée médiane (ans) | Min (ans) | Max (ans) |
|---|---:|---:|---:|---:|---:|
| `listed_private` | 105 | **10,23** | **5,92** | 0,58 | 61,87 |
| `eep_public` | 84 | **6,79** | **5,91** | 0,68 | 18,83 |
| `mixed_state_private` | 7 | **6,07** | **6,01** | 3,83 | 10,51 |
| `foreign_subsidiary` | 60 | **6,15** | **3,75** | 0,83 | 36,46 |

*Observation clé :* la médiane de longévité converge étroitement autour de **~5,9–6,0 ans** dans les entreprises marocaines (cotées privées, EEP, mixtes), alors que les **filiales étrangères** présentent une rotation nettement plus rapide (**médiane 3,75 ans**).

### Top 10 écoles et Top 10 employeurs incubateurs sur toute la base (`n = 432` dirigeants uniques)

| Rang | École (`primary_school_name`) | `n` | Employeur antérieur (`prior_key_employers`) | `n` |
|---:|---|---:|---|---:|
| 1 | **EMI Rabat** | 18 | **CDG** | 19 |
| 2 | **CentraleSupélec (ex-ECP)** | 15 | **ONA** | 14 |
| 3 | **École Polytechnique** | 13 | **Ministère des Finances** | 13 |
| 4 | **École des Ponts ParisTech** | 11 | **OCP** | 13 |
| 5 | **HEC Paris** | 9 | **LafargeHolcim** | 13 |
| 6 | **ISCAE** | 6 | **BCP** | 8 |
| 7 | **Mines Paris** | 5 | **Attijariwafa Bank** | 8 |
| 8 | **ESSEC** | 5 | **Ministère de l'Intérieur** | 8 |
| 9 | **ESCP Business School** | 4 | **BNP Paribas** | 8 |
| 10 | **Université Paris-Dauphine** | 4 | **Procter & Gamble** | 7 |

---

## 4. Nouveaux signaux faibles (`data/signals.jsonl` : 110 signaux au total, +42 ajoutés)

- **Corrections historiques vérifiées (AMMC/BO)** : fusion-absorption de `branoma` dans SBM effective le **20/06/2014** (visa AMMC `VI/EM/013/2014`, corrigeant 2011) ; lignée exacte `laprophan` (`Abderrahim Bennis` → `Ali Bennis` → `Farid Bennis`) ; séquence `ocp_group` 2000–2006 (`Mohamed Berrada` → `Driss Jettou` → `Mourad Chérif` → `Mostafa Terrab`) ; dissociation `auto_hall` en mars 2019.
- **Vigilance homonymies et CV non vérifiés** : rejet explicite de CV Rekrute homonymes (`maghreb_oxygene`, `residences_dar_saada`) ; ambiguïté prénom signalée à `maroc_leasing` (`Adil Boutaleb` AMMC 2024 vs `Aziz Boutaleb` DG 2009–2016).
- **Dynamiques de gouvernance sur 25 ans** : intérims courts (< 6 mois) écartés des mandats mais tracés ; passage de `soread_2m` sous majorité `snrt` en avril 2026 ; succession `aluminium_du_maroc` (juil. 2024).

---

## 5. Validation finale

`python scripts/validate_data.py` → **Code retour `0` — OK (0 erreur, 6 avertissements vérifiés)** :
- 1 vacance documentée (`agence_bouregreg` `[VACANCE_DOCUMENTEE]`).
- 5 paires de proximité Levenshtein ≤ 2 vérifiées comme **individus distincts** (`adil_boutaleb`/`aziz_boutaleb`, `mohamed_amimi`/`mohamed_amine`, `mohamed_chaibi`/`mohamed_chami`/`mohamed_chaoui`).
- `git ls-files data/raw/` → **vide** ; `git log --all --stat -- data/raw` → **vide**.
