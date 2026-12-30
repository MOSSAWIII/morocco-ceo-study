# Rapport de calibration — Task Packet 4 (`morocco-ceo-study`)

**Date de référence :** 30 décembre 2026  
**Périmètre :** groupe de contrôle des dirigeants exécutifs **N-1** (`role_type = COMEX_N1`, `is_current_2026 = true`) au sein des **25 grandes sociétés cotées du MASI** où `in_n1_control_sample = true` (**159 mandats `COMEX_N1`**, **155 nouveaux individus**, **4 passerelles CEO ↔ COMEX_N1**).  
**Base cumulée après Packet 4 :** **252 entreprises** | **587 dirigeants uniques** | **644 mandats** (`229` CEO courants + `256` CEO historiques + `159` `COMEX_N1` courants) | **140 signaux faibles**.

---

## 1. Couverture par entreprise et diagnostic d'asymétrie (`n = 25` sociétés)

- **Taille du COMEX N-1 (hors #1 CEO)** : total = **159** | min = **2** (`bmci`) | médiane = **6,0** | moyenne = **6,36** | max = **15** (`cfg_bank`).
- **Complétude comparée** (score 10 critères / sous-score 8 champs biographiques hors `start_date` et `accession_mode`) :
  - **CEO des 25 sociétés (`n = 25`)** : score 10 = **0,97** | bio 8 = **0,96**
  - **COMEX N-1 des 25 sociétés (`n = 159`)** : score 10 = **0,75** | bio 8 = **0,77**
  - **Tous CEO MASI 2026 (`n = 81` mandats / `79` uniques)** : score 10 = **0,90** | bio 8 = **0,88**

*Diagnostic :* l'écart moyen de **0,22** sur le score 10 (**0,19** sur les 8 champs biographiques) provient majoritairement de **3 émetteurs** dont les directeurs N-1 disposent de peu de CV publics (`sonasid` `0,30`, `cosumar` `0,35`, `alliances` `0,43`). Toutes les comparaisons ci-dessous sont calculées **sur profils renseignés** avec affichage explicite de la couverture `n_renseigne / n_total`.

| `company_id` | Membres `COMEX_N1` | Dont femmes (`F`) | Complétude N-1 (10 / 8) | Complétude CEO (10 / 8) |
|---|---:|---:|---:|---:|
| `addoha` | 5 | 2 | 0,82 / 0,85 | 0,90 / 0,88 |
| `akdital` | 4 | 0 | 0,90 / 0,91 | 1,00 / 1,00 |
| `alliances` | 7 | 1 | 0,43 / 0,41 | 1,00 / 1,00 |
| `attijariwafa_bank` | 7 | 0 | 0,89 / 0,86 | 1,00 / 1,00 |
| `auto_nejma` | 8 | 1 | 0,62 / 0,67 | 1,00 / 1,00 |
| `bank_of_africa` | 3 | 0 | 1,00 / 1,00 | 1,00 / 1,00 |
| `bcp` | 4 | 0 | 0,85 / 0,81 | 1,00 / 1,00 |
| `bmci` | 2 | 0 | 1,00 / 1,00 | 1,00 / 1,00 |
| `cfg_bank` | 15 | 4 | 0,80 / 0,82 | 1,00 / 1,00 |
| `cih_bank` | 11 | 4 | 0,67 / 0,67 | 1,00 / 1,00 |
| `ciments_du_maroc` | 6 | 2 | 0,95 / 0,94 | 0,70 / 0,62 |
| `cosumar` | 11 | 3 | 0,35 / 0,35 | 1,00 / 1,00 |
| `credit_du_maroc` | 3 | 0 | 0,97 / 0,96 | 1,00 / 1,00 |
| `holcim_maroc` | 6 | 1 | 0,67 / 0,67 | 1,00 / 1,00 |
| `lesieur_cristal` | 7 | 2 | 0,80 / 0,79 | 1,00 / 1,00 |
| `managem` | 7 | 2 | 0,93 / 1,00 | 1,00 / 1,00 |
| `maroc_telecom` | 5 | 0 | 0,80 / 0,85 | 1,00 / 1,00 |
| `marsa_maroc` | 7 | 0 | 0,81 / 0,89 | 1,00 / 1,00 |
| `sgtm` | 3 | 0 | 0,73 / 0,75 | 0,70 / 0,62 |
| `sonasid` | 7 | 4 | 0,30 / 0,36 | 1,00 / 1,00 |
| `sothema` | 4 | 1 | 1,00 / 1,00 | 1,00 / 1,00 |
| `taqa_morocco` | 4 | 1 | 0,90 / 0,88 | 1,00 / 1,00 |
| `tgcc` | 6 | 3 | 0,98 / 1,00 | 1,00 / 1,00 |
| `totalenergies_marketing_maroc` | 8 | 3 | 0,75 / 0,75 | 1,00 / 1,00 |
| `wafa_assurance` | 9 | 3 | 0,86 / 0,90 | 1,00 / 1,00 |
| **Total / Moyenne** | **159** | **37 (23,3 %)** | **0,75 / 0,77** | **0,97 / 0,96** |

---

## 2. Comparaison brute : `COMEX_N1` vs `CEO` (Top 25 MASI et ensemble MASI 2026)

### 2.1 Genre et « plafond de verre fonctionnel »

| Indicateur | `COMEX_N1` (Top 25, `n = 159`) | `CEO` (Top 25, `n = 25`) | `CEO` (MASI complet, `n = 79` uniques) |
|---|---:|---:|---:|
| **Part de femmes (`F`)** | **23,3 %** (`37 / 159`) | **8,0 %** (`2 / 25`) | **5,1 %** (`4 / 79`) |

**Ventilation des 37 femmes `COMEX_N1` par fonction exécutive :**

| Fonction COMEX | Total N-1 (`n`) | Dont femmes (`F`) | Part de femmes dans la fonction | Part des 37 femmes N-1 |
|---|---:|---:|---:|---:|
| `legal_hr` *(DRH, SG, Juridique, Conformité, Comm/RSE)* | 23 | **12** | **52,2 %** | **32,4 %** |
| `strategy_consulting` *(Stratégie, M&A, Dév.)* | 12 | **4** | **33,3 %** | 10,8 % |
| `commercial_marketing` | 32 | **8** | **25,0 %** | 21,6 % |
| `operations_engineering` | 46 | **8** | **17,4 %** | 21,6 % |
| `finance_audit` | 32 | **4** | **12,5 %** | 10,8 % |
| `general_management` *(DGD multi-pôles)* | 14 | **1** | **7,1 %** | **2,7 %** |

*Fait stylisé majeur :* les femmes sont près de **3× plus représentées au COMEX N-1 (23,3 %)** qu'au poste de **CEO du Top 25 (8,0 %)**, et **4,5× plus** que sur l'ensemble du MASI (5,1 %). Surtout, elles occupent **52,2 %** des postes `legal_hr` mais seulement **7,1 % (1/14)** des postes `general_management` (vivier immédiat de succession CEO).

### 2.2 Formation initiale : le « filtre Grande École française » entre N-1 et #1

| Catégorie d'école *(sur profils renseignés)* | `COMEX_N1` (`103 / 159`) | `CEO Top 25` (`23 / 25`) | `CEO MASI` (`65 / 79`) |
|---|---:|---:|---:|
| **`fr_grande_ecole_*`** *(Ing. + Com.)* | **32,0 %** (`33`) | **52,2 %** (`12`) | **43,1 %** (`28`) |
| **`ma_grande_ecole_*`** *(Ing. + Com.)* | **29,1 %** (`30`) | **4,3 %** (`1`) | **15,4 %** (`10`) |
| `fr_university` | 17,5 % (`18`) | 8,7 % (`2`) | 18,5 % (`12`) |
| `intl_*` *(Amérique du Nord + Europe/autre)* | 11,7 % (`12`) | 21,7 % (`5`) | 15,4 % (`10`) |
| `ma_university` | 8,7 % (`9`) | 8,7 % (`2`) | 6,2 % (`4`) |
| `other_or_self_taught` | 1,0 % (`1`) | 4,3 % (`1`) | 1,5 % (`1`) |

*Fait stylisé majeur :* à l'intérieur des **mêmes 25 grandes sociétés cotées**, la parité entre Grandes Écoles françaises (**32,0 %**) et Grandes Écoles marocaines (**29,1 %**) est quasiment atteinte au **COMEX N-1**, alors qu'au sommet (**CEO Top 25**) les Grandes Écoles françaises représentent **52,2 %** contre **4,3 % (1/23)** pour les Grandes Écoles marocaines !

**Top 10 écoles `COMEX_N1` (`n = 103` connus, après normalisation `ISCAE Casablanca` → `ISCAE`)** : `EMI Rabat` (**9**), `ISCAE` (**5**), `EHTP Casablanca` (**5**), `INSEA Rabat` (**4**), `Université Hassan II de Casablanca` (**4**), `CentraleSupélec (ex-ECP)` (**3**), `Université Paris-Dauphine` (**3**), `ESG Paris (PSB)` (**3**), `ESTP Paris` (**3**), `Sciences Po Paris` (**2**).  
**Top écoles `CEO Top 25` (`n = 23` connus)** : `CentraleSupélec (ex-ECP)` (**5**), puis 1 chacun (`École Polytechnique`, `Télécom Paris`, `ENSEIRB-MATMECA`, `Paris School of Business`, `Université Pierre-et-Marie-Curie`, `Université de Liège`, etc.).

### 2.3 Fonctions dominantes et passages clés de carrière

| Dimension *(sur profils renseignés)* | `COMEX_N1` (`n = 159`) | `CEO Top 25` (`n = 25`) | `CEO MASI` (`n = 79`) |
|---|---:|---:|---:|
| **`operations_engineering`** | **28,9 %** (`46/159`) | 20,0 % (`5/25`) | 17,7 % (`14/79`) |
| **`commercial_marketing`** | **20,1 %** (`32/159`) | 4,0 % (`1/25`) | 5,1 % (`4/79`) |
| **`finance_audit`** | **20,1 %** (`32/159`) | **32,0 %** (`8/25`) | 19,0 % (`15/79`) |
| **`legal_hr`** | **14,5 %** (`23/159`) | **0,0 %** (`0/25`) | **0,0 %** (`0/79`) |
| **`general_management`** | 8,8 % (`14/159`) | 16,0 % (`4/25`) | **30,4 %** (`24/79`) |
| **`strategy_consulting`** | 7,5 % (`12/159`) | 4,0 % (`1/25`) | 3,8 % (`3/79`) |
| **`entrepreneur_founder` / `public_admin.`** | 0,0 % (`0/159`) | 24,0 % (`6/25`) | 24,1 % (`19/79`) |
| | | | |
| **`public_sector_stint = true`** | **15,9 %** (`18/113`) | **16,0 %** (`4/25`) | 19,4 % (`14/72`) |
| **`consulting_or_ib_stint = true`** | **30,8 %** (`36/117`) | **12,0 %** (`3/25`) | 12,7 % (`9/71`) |
| **`international_career = true`** | **51,7 %** (`60/116`) | **56,0 %** (`14/25`) | 62,7 % (`37/59`) |

*Enseignement remarquable :* **zéro** CEO sur les 81 sociétés MASI n'est issu de la filière `legal_hr`, contre **14,5 %** du COMEX N-1 ; à l'inverse, le passage en **conseil / banque d'affaires (`consulting_or_ib_stint`)** est **2,5× plus fréquent au COMEX N-1 (30,8 %)** que chez les CEO en poste (**12,0 %**), signalant une professionnalisation récente de la couche N-1.

### 2.4 Passerelles détectées (`COMEX_N1` ∩ `CEO`) — **4 dirigeants**

| Dirigeant | Rôle `COMEX_N1` (2026) | Rôle `CEO` (courant ou historique) |
|---|---|---|
| **Adil Rzal** | `bcp` — DG Risques Groupe (`2025-12-17`..) | `maroc_leasing` — DG (`2020-07`..`2024-05`, historique) |
| **Ahmed Ammor** | `alliances` — Conseiller du Président (`2019-12`..) | `tanger_med_group` — Président du Directoire (`2012-11`..`2015`, historique) |
| **Amine Bouabid** | `bank_of_africa` — DGE Pôle Afrique (`2021-11`..) | `salafin` — Président du Directoire (`2000-06`..`2014-12-31`, historique) |
| **Khalil Mengad** | `cfg_bank` — DE Gestion d'actifs alternatifs (`2018`..) | `immorente_invest` — DG (`2021-12`.., **courant**) |

---

## 3. Nouveaux signaux faibles (`data/signals.jsonl` : 140 signaux au total, +30 ajoutés)

- **Mouvements exécutifs N-1 fin 2025–2026** : départ de Yasmine Aboudrar d'Attijariwafa bank (`2026-12-14`, nommée DG de Casablanca Finance City) ; démission de Sébastien Rollet du Directoire de BMCI (`2026-11-30`, closing Holmarcom) ; retraite de Mounir Chraïbi de Bank of Africa (`2026-03-31`) ; départ exécutif de Souad Benbachir Hassani à CFG Bank (`2026-04-30`) ; départ de Younes Chetabi de Holcim Maroc vers Lafarge France (`2025-05-01`) ; promotions DGA à CFG Bank (`2026-05` / `2026-06`), CIH Bank (`2025-06` / `2026-09`) et Lesieur Cristal (`2026-06-10`).
- **Point de suivi 2027** : vérifier dans le RFA 2026 de `lesieur_cristal` le maintien de Yasmine Tabet Derraz (Secrétaire Générale) après la consolidation Finance/Juridique/IT confiée à Badreddine Idrissi Sbaï en juin 2026.

---

## 4. Validation finale

`python scripts/validate_data.py` → **Code retour `0` — OK (0 erreur)** :
- Aucun doublon `(company_id, individual_id)` en `CEO` + `COMEX_N1` sur la même entreprise.
- 25 / 25 entreprises `in_n1_control_sample = true` couvertes par `COMEX_N1`.
- 9 avertissements documentés (1 vacance `agence_bouregreg`, 8 paires de proximité Levenshtein ≤ 2 vérifiées comme individus distincts).
- `git ls-files data/raw/` et `git log --all --stat -- data/raw` → **vides**.
