# Rapport d'enrichissement et de nettoyage — Task Packet 4B (`morocco-ceo-study`)

**Date de référence :** 30 décembre 2026  
**Référence Avant → Après :** commit `20d3c96` → Packet 4B (`origin/main`)  
**Base cumulée après Packet 4B :** **252 entreprises** | **588 dirigeants uniques** (+1 net après 1 scission, 1 fusion de coquille, 1 remplacement historique) | **644 mandats** (`229` CEO courants + `256` CEO historiques + `159` `COMEX_N1` courants) | **150 signaux faibles** (+10).

---

## 1. Nettoyage global de `prior_key_employers` (règle D-25)

- **Individus nettoyés :** **359** | **Jetons auto-employeur retirés :** **362**
  - `COMEX_N1` uniquement : **138**
  - `CEO` courants 2026 (incluant passerelles) : **85**
  - `CEO` historiques 2000–2025 uniquement : **136**
- **Fiches conservant au moins un véritable employeur antérieur documenté :** **431 / 588** (avant : `566 / 587`, enrichies sur `79` fiches).
- **Règle de verrouillage :** nouveau contrôle bloquant #14 `[EMPLOYEUR_COURANT_DANS_PRIOR]` dans `scripts/validate_data.py` (0 erreur).
- **Exceptions légitimes préservées :** prédécesseurs juridiquement distincts pré-fusion (`BCM`, `Wafabank`, `ONE`, `ONEP`), filiales étrangères distinctes (`Total Tunisie`, `LafargeHolcim Grèce`, `Attijariwafa bank Egypt`, `Danone France`, etc.), groupes parents distincts (`Vinci Energies`, `Bouygues Bâtiment International`, `CITIC Dicastal`), et mandats antérieurs d'un dirigeant multi-mandats.

**Détail du nettoyage `COMEX_N1` par société du Top 25 :**

| `company_id` | Membres `COMEX_N1` nettoyés |
|---|---:|
| `cosumar` | 11 |
| `cih_bank` | 11 |
| `cfg_bank` | 11 |
| `wafa_assurance` | 9 |
| `totalenergies_marketing_maroc` | 8 |
| `auto_nejma` | 8 |
| `marsa_maroc` | 7 |
| `lesieur_cristal` | 7 |
| `sonasid` | 7 |
| `attijariwafa_bank` | 7 |
| `managem` | 7 |
| `holcim_maroc` | 6 |
| `alliances` | 5 |
| `sothema` | 4 |
| `akdital` | 4 |
| `tgcc` | 4 |
| `maroc_telecom` | 3 |
| `credit_du_maroc` | 3 |
| `sgtm` | 3 |
| `taqa_morocco` | 3 |
| `bcp` | 2 |
| `bank_of_africa` | 2 |
| `ciments_du_maroc` | 2 |
| `addoha` | 2 |
| `bmci` | 2 |

**Top 15 des véritables employeurs incubateurs (après nettoyage D-25 vs Avant `20d3c96`) :**

| Rang | Employeur antérieur | Occurrences après nettoyage | Occurrences avant (incluant auto-refs) |
|---:|---|---:|---:|
| 1 | `CDG` | **20** | 20 |
| 2 | `OCP` | **16** | 15 |
| 3 | `Ministère des Finances` | **13** | 13 |
| 4 | `BMCI` | **13** | 15 |
| 5 | `ONA` | **12** | 14 |
| 6 | `Attijariwafa Bank` | **11** | 19 |
| 7 | `Procter & Gamble` | **10** | 10 |
| 8 | `BNP Paribas` | **10** | 10 |
| 9 | `Crédit du Maroc` | **9** | 9 |
| 10 | `Ministère de l'Intérieur` | **8** | — |
| 11 | `Société Générale` | **7** | — |
| 12 | `BCP` | **7** | 10 |
| 13 | `Royal Air Maroc` | **7** | — |
| 14 | `LafargeHolcim` | **7** | 20 |
| 15 | `ODEP` | **6** | — |

---

## 2. Bilan de couverture `primary_school_category` et complétude (Avant `20d3c96` → Après)

| Groupe | Avant (`20d3c96`) | Après (Packet 4B) | Gain (n / pp) | Complétude 10 / 8 (Avant → Après) |
|---|---:|---:|---:|---:|
| `COMEX_N1` (Top 25 MASI) | 103/159 (64,8 %) | **112/159 (70,4 %)** | +9 (+5,6 pp) | 0,75 / 0,77 → **0,78 / 0,79** |
| `CEO Top 25 MASI` | 23/25 (92,0 %) | **24/25 (96,0 %)** | +1 (+4,0 pp) | 0,97 / 0,96 → **0,98 / 0,98** |
| `CEO MASI 2026` (complet) | 65/79 (82,3 %) | **68/79 (86,1 %)** | +3 (+3,8 pp) | 0,89 / 0,88 → **0,92 / 0,90** |
| `CEO 2026` (tous régimes) | 147/221 (66,5 %) | **159/221 (71,9 %)** | +12 (+5,4 pp) | 0,74 / 0,73 → **0,78 / 0,76** |
| `CEO historiques 2000–2025` | 112/222 (50,5 %) | **171/222 (77,0 %)** | +59 (+26,5 pp) | 0,78 / 0,72 → **0,89 / 0,87** |
| **Ensemble base (unique)** | 348/587 (59,3 %) | **428/588 (72,8 %)** | +80 (+13,5 pp) | 0,75 / 0,73 → **0,82 / 0,80** |

**Ventilation `CEO 2026` par `ownership_regime` (Avant → Après) :**

| Régime | Avant (`20d3c96`) | Après (Packet 4B) | Gain (n / pp) | `[NEGATIVE_CONFIRMATION]` |
|---|---:|---:|---:|---:|
| `eep_public` | 33/40 (82,5 %) | **34/40 (85,0 %)** | +1 (+2,5 pp) | 6 |
| `foreign_subsidiary` | 31/54 (57,4 %) | **36/54 (66,7 %)** | +5 (+9,3 pp) | 18 |
| `listed_private` | 53/64 (82,8 %) | **55/64 (85,9 %)** | +2 (+3,1 pp) | 9 |
| `mixed_state_private` | 1/3 (33,3 %) | **1/3 (33,3 %)** | +0 (+0,0 pp) | 2 |
| `mutual_or_cooperative` | 2/4 (50,0 %) | **2/4 (50,0 %)** | +0 (+0,0 pp) | 2 |
| `unlisted_family` | 30/59 (50,8 %) | **34/59 (57,6 %)** | +4 (+6,8 pp) | 24 |

**Gains bonus et précision chronologique :**

| Indicateur | Avant (`20d3c96`) | Après (Packet 4B) | Delta |
|---|---:|---:|---:|
| `primary_school_category` renseigné | 348 | **428** | +80 |
| `birth_year` renseigné | 111 | **141** | +30 |
| `secondary_degree_or_mba` ajoutés | — | — | +53 |
| `public_sector_stint` ajoutés | — | — | +35 |
| `consulting_or_ib_stint` ajoutés | — | — | +37 |
| `international_career` ajoutés | — | — | +30 |
| `nationality` ajoutées | — | — | +19 |
| `high_school_type` ajoutés | — | — | +8 |
| `CEO courants` sans `start_date` | 65 | **45** | -20 |
| `Mandats historiques` `start_date` YYYY-only | 71 | **67** | -4 |
| `Mandats historiques` `end_date` YYYY-only | 16 | **15** | -1 |
| `accession_mode` affinés | — | — | +8 |

**3 corrections structurelles majeures issues de l'audit Track F (décision D-27) :**

- `SPLIT mohamed_al_alami -> sidi_mohamed_el_alami (aluminium_du_maroc) + mohamed_al_alami (promopharm)`
- `MERGE claude_damnon -> pierre_damnon (holcim_maroc)`
- `REPLACE onda_dalil_guendouz_1999_ceo -> onda_ahmed_el_biaz_1990_ceo (ahmed_el_biaz)`

---

## 3. Cartographie de l'opacité réelle (`[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`)

Total des fiches marquées `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` après recherche publique structurée (`/allint` Tracks A/B/D/F) sans établissement initial fiable : **157** sur **588** dirigeants uniques (soit **26,7 %**).

| Groupe | Fiches `[NEGATIVE_CONFIRMATION]` | Part du groupe |
|---|---:|---:|
| `COMEX_N1` (Top 25 MASI) | 47 / 159 | 29,6 % |
| `CEO Top 25 MASI` | 1 / 25 | 4,0 % |
| `CEO MASI 2026` (complet) | 11 / 79 | 13,9 % |
| `CEO 2026` (tous régimes) | 61 / 221 | 27,6 % |
| `CEO historiques 2000–2025` | 49 / 222 | 22,1 % |

**Cas `primary_school_category = unknown` non marqués (partiellement documentés) — `3` :**

- `abdesslam_rhnimi` — école : `non précisée` | pays : `unknown` | niveau : `ingenieur`
- `hadj_fahim` — école : `École Nationale du Génie Rural` | pays : `unknown` | niveau : `ingenieur`
- `younes_el_aouad` — école : `ISG` | pays : `MA` | niveau : `master`

---

## 4. Stabilité des grands ordres de grandeur (Avant `20d3c96` → Après Packet 4B)

### 4.1 `COMEX_N1` vs `CEO Top 25 MASI` vs `CEO MASI 2026`

| Indicateur *(sur profils renseignés)* | `COMEX_N1` (Avant → Après) | `CEO Top 25` (Avant → Après) | `CEO MASI` (Avant → Après) |
|---|---:|---:|---:|
| `fr_grande_ecole_*` | 32,0 % (`33/103`) → **30,4 % (`34/112`)** | 52,2 % (`12/23`) → **50,0 % (`12/24`)** | 43,1 % (`28/65`) → **42,6 % (`29/68`)** |
| `ma_grande_ecole_*` | 29,1 % (`30/103`) → **30,4 % (`34/112`)** | 4,3 % (`1/23`) → **4,2 % (`1/24`)** | 15,4 % (`10/65`) → **14,7 % (`10/68`)** |
| `intl_*` | 11,7 % (`12/103`) → **11,6 % (`13/112`)** | 21,7 % (`5/23`) → **25,0 % (`6/24`)** | 15,4 % (`10/65`) → **16,2 % (`11/68`)** |
| `consulting_or_ib_stint = true` | 30,8 % (`36/117`) → **31,9 % (`38/119`)** | 12,0 % (`3/25`) → **12,0 % (`3/25`)** | 12,7 % (`9/71`) → **12,5 % (`9/72`)** |
| `public_sector_stint = true` | 15,9 % (`18/113`) → **16,5 % (`19/115`)** | 16,0 % (`4/25`) → **16,0 % (`4/25`)** | 19,4 % (`14/72`) → **18,9 % (`14/74`)** |
| `international_career = true` | 51,7 % (`60/116`) → **51,3 % (`61/119`)** | 56,0 % (`14/25`) → **56,0 % (`14/25`)** | 62,7 % (`37/59`) → **62,3 % (`38/61`)** |

**Évolution des 3 émetteurs `COMEX_N1` les moins documentés :**

| Société | Écoles connues (Avant → Après) | Score 10 / 8 (Avant → Après) |
|---|---:|---:|
| `sonasid` | 1/7 → **1/7** | 0,30 / 0,36 → **0,30 / 0,36** |
| `cosumar` | 1/11 → **1/11** | 0,35 / 0,35 → **0,35 / 0,35** |
| `alliances` | 1/7 → **3/7** | 0,43 / 0,41 → **0,54 / 0,55** |
| `auto_nejma` | 4/8 → **5/8** | 0,62 / 0,67 → **0,72 / 0,77** |
| `cfg_bank` | 10/15 → **10/15** | 0,80 / 0,82 → **0,81 / 0,82** |
| `cih_bank` | 6/11 → **7/11** | 0,67 / 0,67 → **0,70 / 0,70** |

**Top 10 écoles `COMEX_N1` (après enrichissement) :** `EMI Rabat` (**11**), `ISCAE` (**7**), `EHTP Casablanca` (**5**), `INSEA Rabat` (**4**), `Université Hassan II de Casablanca` (**4**), `Université Paris-Dauphine` (**3**), `CentraleSupélec (ex-ECP)` (**3**), `ESTP Paris` (**3**), `ESG Paris (PSB)` (**3**), `Faculté de Médecine et de Pharmacie de Casablanca` (**2**).

### 4.2 Tendance longitudinale 2000–2026 par cohorte de nomination (panel `n = 146` entités)

| Cohorte | Couverture écoles (Avant → Après) | `fr_grande_ecole_*` (Avant → Après) | `ma_grande_ecole_*` (Avant → Après) | Femmes `F` (Après) |
|---|---:|---:|---:|---:|
| `<2000` | 36/59 (61,0 %) → **49/63 (77,8 %)** | 66,7 % → **57,1 %** | 5,6 % → **8,2 %** | 1,6 % (`1/63`) |
| `2000-2007` | 50/88 (56,8 %) → **75/87 (86,2 %)** | 70,0 % → **68,0 %** | 8,0 % → **9,3 %** | 1,1 % (`1/87`) |
| `2008-2015` | 55/84 (65,5 %) → **73/85 (85,9 %)** | 54,5 % → **56,2 %** | 12,7 % → **15,1 %** | 2,4 % (`2/85`) |
| `2016-2020` | 35/55 (63,6 %) → **47/58 (81,0 %)** | 45,7 % → **42,6 %** | 22,9 % → **23,4 %** | 8,6 % (`5/58`) |
| `2021-2026` | 58/85 (68,2 %) → **64/85 (75,3 %)** | 44,8 % → **45,3 %** | 31,0 % → **29,7 %** | 10,6 % (`9/85`) |

---

## 5. Nouveaux signaux faibles ajoutés (`data/signals.jsonl` : 150 signaux au total)

- `2026-12-30` | `promopharm` | `data_quality_collision_fix` : Scission de l'ancien enregistrement fusionné mohamed_al_alami en deux personnes distinctes : feu Sidi Mohamed El Alami (PDG Aluminium du Maroc 2020-2024, décédé le 30/06/2024) et Mohamed Al Alami (DG Promopharm/Hikma depuis juillet 2024). ([source](https://boursenews.ma/))
- `2026-12-30` | `holcim_maroc` | `data_quality_collision_fix` : Correction de l'erreur de prénom 'Claude Damnon' (aujourdhui.ma, mars 2012) : fusion dans pierre_damnon (ADG de Lafarge Ciments, fév. 2010 - 06/03/2012). ([source](https://www.ammc.ma/))
- `2026-12-30` | `onda` | `data_quality_collision_fix` : Correction de l'historique ONDA : suppression du faux 1er mandat de Dalil Guendouz (1999-2003) et insertion d'Ahmed El Biaz (ENAC, DG ONDA jusqu'en sept. 2003). ([source](https://www.mapnews.ma/))
- `2026-12-30` | `bgn_energy_maroc` | `data_quality_watch` : Alerte anti-collision RC/OMPIC : Olla Saleh Mohammad Alrefai apparaît comme DG de Novo Nordisk Pharma SAS (fin 2023) tandis que Saleh Mohammad Alrefai est administrateur de BGN Energy Maroc. Vérification manuelle OMPIC recommandée. ([source](https://lejournaldesannonces.ma))
- `2026-12-30` | `salam_gaz` | `governance_divergence` : Divergence documentaire persistante sur Abdelkader Benbekhaled : certaines notices situent son départ de la DG fin 2020 (passage administrateur), mais Charika/Kerix/Librentreprise le maintiennent DG sans successeur confirmé. ([source](https://www.leconomiste.com))
- `2026-12-30` | `sonarges` | `data_quality_watch` : Écart chronologique sur Khalil Amine Benabdellah : fin de mandat référencée 2013 (ledesk.ma) vs fin 2011 avec intérim Karim Aqary (le360.ma). ([source](https://ledesk.ma/))
- `2025-11-17` | `sgtm` | `ipo_disclosure` : Le Document de Référence IPO SGTM (17/11/2025, pp.69-70) publie la biographie complète d'Anouar Hajji (45 ans, ISCAE 2001, CEC/DNEC 2019, ex-Deloitte, PwC, HIST, Mutandis, entré chez SGTM le 01/06/2012). ([source](https://www.sgtm.ma/wp-content/uploads/2025/11/Horizon-II-Document-de-Reference-17112025-vVisa.pdf))
- `2024-11-29` | `taqa_morocco` | `dual_board_appointment` : Zakaria Fafouri nommé simultanément Membre du Directoire de TAQA Morocco et de sa filiale Jorf Lasfar Energy Company 5&6. ([source](https://boursenews.ma/article/marches/nouvelles-nominations-au-sein-de-taqa-morocco))
- `2026-12-30` | `cfg_bank` | `anti_collision_alert` : Rejet formel de l'homonyme Karim Gharbi (ingénieur tunisien, École Nationale des Ponts et Chaussées 1994, ex-PDG OTC Tunisie / DGA SCET-Tunisie) distinct du Directeur Exécutif CFG Bank. ([source](https://www.cfgbank.com/wp-content/uploads/2024/09/CFG-Bank-Document-de-reference-Exercice-2023.pdf))
- `2026-12-30` | `lesieur_cristal` | `anti_collision_alert` : Rejet formel de l'homonyme Oussama Sabri (post-doctorant INRIA / CRNL Lyon en neurosciences computationnelles) distinct du DRH de Lesieur Cristal. ([source](https://www.lesieur-cristal.com/))

---

## 6. Validation finale (`scripts/validate_data.py`)

```text
=== VALIDATION MOROCCO-CEO-STUDY ===
companies.csv   : 252 lignes (panel 2000-2026 : 146, échantillon N-1 : 25)
individuals.csv : 588 dirigeants uniques
mandates.csv    : 644 mandats (229 CEO courants 2026 + 256 CEO historiques 2000-2025 + 159 COMEX_N1 courants)
signals.jsonl   : 150 signaux

AVERTISSEMENTS (9) :
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'adil_boutaleb' vs 'aziz_boutaleb'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'amine_lahbichi' vs 'amine_lahrichi'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_amimi' vs 'mohamed_amine'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chafiq' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chami' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'noureddine_rais' vs 'noureddine_sail'
  [WARN] [COUVERTURE CEO] (agence_bouregreg) sans mandat courant — documenté dans notes

STATUT : OK (0 erreur)
```

- `git ls-files data/raw/` et `git log --all --stat -- data/raw` : **vides** (aucune donnée brute dans Git).
