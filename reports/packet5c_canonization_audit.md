# Rapport de canonisation, finition traçabilité et audit structurel — Task Packet 5C (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Référence Avant → Après :** commit `6f72179` → Packet 5C (`origin/main`)  
**Dimensions finales :** **252 entreprises** | **592 dirigeants uniques** (-1) | **652 mandats** (-1) | **187 signaux faibles** (+11).

---

## 1. Bilan Avant (`6f72179`) → Après (Packet 5C)

| Indicateur qualité | Avant (`6f72179`) | Après (Packet 5C) | Delta |
|---|---:|---:|---:|
| **1a. Chaînes distinctes `primary_school_name`** | 205 | **172** | -33 |
| **1b. Chaînes multi-écoles (`;`, `/`, `+`)** | 17 | **0** | -17 |
| **2a. Jetons distincts `prior_key_employers`** | 793 | **713** | -80 |
| **2b. Occurrences totales `prior_key_employers`** | 1132 | **1119** | -13 |
| **3a. Liens profonds `companies.csv`** | 238/252 (94,4 %) | **252/252 (100,0 %)** | +14 |
| **3b. Liens profonds `individuals.csv`** | 592/593 (99,8 %) | **592/592 (100,0 %)** | +0 |
| **3c. Liens profonds `mandates.csv`** | 550/653 (84,2 %) | **652/652 (100,0 %)** | +102 |
| **3d. Liens morts connus (`404`/`410`/DNS)** | 16 / 1029 | **0** (sur 103 nouveaux liens vérifiés) | -16 |
| **4a. Chevauchements stricts CEO (`end_date > next_start_date`)** | 17 | **0** | -17 |
| **4b. `start_date` manquantes (CEO courants)** | 40 | **36** | -4 |
| **4c. `accession_mode` manquants/`unknown` (CEO courants)** | 18 | **17** | -1 |
| **4d. Entreprises actives à `revenue_year <= 2023`** | 76 | **64** | -12 |
| **4e. Contrôles bloquants `validate_data.py`** | 19 | **23** | +4 |

**Audit HTTP global pré-5C (`1029` URLs uniques) :** `{"ok_2xx_3xx": 749, "waf_or_auth": 254, "broken_404_410": 14, "conn_error": 5, "timeout": 4, "dns_error": 2, "http_503": 1}` → les **16 liens morts** (`14` `404`/`410` + `2` DNS) ont été remplacés sur **`34` références**.  
**Vérification HTTP des `103` nouvelles URLs 5C :** `{"ok_2xx_3xx": 98, "waf_or_auth": 5}` (**0 `404`/`410`, 0 erreur DNS, 0 timeout**).

---

## 2. Règles de canonisation appliquées (`D-35` et `D-36`)

- **Écoles (`primary_school_name`, `D-35`)** : **17** chaînes multi-écoles éclatées (diplômes secondaires migrés vers `secondary_degree_or_mba` sans doublon) et **46** fiches renommées via `SCHOOL_CANON_MAP` (`23` alias unifiés). Résultat : `172` noms canoniques, **0** séparateur `;`/`/`/`+`, verrouillé par **#20 `[ECOLE_CANON]`**.
- **Employeurs (`prior_key_employers`, `D-36`)** : **109** jetons normalisés/scindés (mêmes personnes morales, sigles, préfixes `Groupe`, suffixes de dates/rôles redondants) et **3** descriptions génériques non-employeurs supprimées (+ fragment corrompu `depuis 2018)` chez `taoufik_lachker_hidara`). Les **filiales opérationnelles marocaines distinctes** (`CDG Capital`, `CDG Développement`, `Wafasalaf`, `BMCE Capital`, `BMCI`, `Société Générale Maroc`), les filiales étrangères et les entités historiques pré-fusion (`BCM`, `Wafabank`, `ONE`, `ONEP`, `ODEP`, `ONA`) restent séparées dans `individuals.csv`.
- **`module4_networks.py`** lit désormais directement les jetons canonisés de `individuals.csv` (ancien dictionnaire ad-hoc `EMP_CANON` et strip agressif de parenthèses supprimés).

### Sensibilité entité juridique vs groupe consolidé (grands incubateurs)

| Groupe consolidé (vue analytique) | Dirigeants uniques passés par le groupe | Entités distinctes présentes dans `individuals.csv` |
|---|---:|---|
| CDG (groupe consolidé) | **28** | `AUDA`, `CDG`, `CDG Capital`, `CDG Capital Gestion`, `CDG Développement`, `Fondation CDG`, `MEDZ` |
| Attijariwafa / Wafa (entités) | **21** | `Attijari Bank Tunisie`, `Attijariwafa Bank`, `Attijariwafa Bank Egypt`, `Attijariwafa bank Europe (Paris)`, `CBAO (Attijariwafa bank Sénégal)`, `Wafa Assurance`, `Wafa Bourse`, `Wafa Foncière`, `Wafa IMA Assistance`, `Wafa Immobilier`, `Wafasalaf` |
| Bank of Africa / BMCE (entités) | **15** | `BMCE Capital`, `Bank of Africa` |
| Société Générale (groupe) | **16** | `Société Générale`, `Société Générale Assurances`, `Société Générale CIB`, `Société Générale Maroc` |
| BNP Paribas / BMCI | **24** | `BMCI`, `BMCI Salaf`, `BNP Paribas`, `BNP Paribas CIB`, `BNP Paribas El Djazaïr`, `BNP Paribas Personal Finance`, `BNP Paribas Suisse`, `Exane BNP Paribas` |
| BCP (groupe) | **10** | `BCP`, `BP Shore (Groupe BCP)`, `Upline Courtage (groupe BCP)` |
| Saham (groupe) | **9** | `Saham Assistance`, `Saham Assurance`, `Saham Finances`, `Saham Group` |

---

## 3. Problèmes structurels cachés découverts et corrigés (`D-37`)

1. **Erreur d'attribution inter-lignes confirmée (`bgn_energy_maroc` / `olla_saleh_mohammad`)** : preuve primaire *Al Bayane* (`DU 14-12-2023FR.pdf`, RC Casablanca `29/11/2023`) confirmant que **Dr. Olla Saleh Mohammad Alrefai** et **Andrzej Pawel Popkowski** appartiennent à **Novo Nordisk Pharma SAS** (hors univers), et non à `bgn_energy_maroc`. Mandat et fiche orpheline retirés ; `bgn_energy_maroc` marquée `[DIRIGEANT_NON_PUBLIC]`.
2. **Date d'ancienneté `o_capital_group` (`othman_benjelloun`)** : `start_date` corrigée de `2021-05` (simple absorption/renommage de FinanceCom) à **`1988`** (création de la Holding Benjelloun Mezian).
3. **Bug de clustering 2-hop dans `scripts/analysis/common.py`** : `companies['cluster_id']` ne résolvait qu'un seul saut `parent_group_id` (`smi -> managem` et `wafa_assurance -> attijariwafa_bank` ne remontaient pas jusqu'à `al_mada`). Corrigé par résolution itérative jusqu'à la racine (garde-fou anti-cycle).
4. **Chevauchements chronologiques CEO (`17/17` résolus)** : dates exactes vérifiées sur `cnia_saada` (`said_ahmidouch` → `2005-02`, `moulay_hafid_elalamy` cession DG opérationnelle → `2010-12-31`, `mehdi_tazi` → `2011-01-01`), `cfg_bank` (`younes_benjelloun` → `2021-12`), `marchica_med` (alignement Conseil des ministres `2023-10-19`), `maroc_telecom` (`mohamed_benchaaboun` → `2025-03-01`) et 13 autres passations.
5. **Anomalies `prior_key_employers` repérées par scan lexical** : fragment corrompu `depuis 2018)` (`taoufik_lachker_hidara` → `Société Générale Assurances` seule, carrière interne La Marocaine Vie déplacée en `notes` règle `D-25`), doublon `JESA` auto-référentiel (`abdelilah_bouzian` → `OCP;TEAM-Maroc`, détecté par #14), `BMCE Bank / BMCE Capital` scindé, `ADII` unifié dans `Administration des Douanes`, 3 descriptions génériques supprimées. Vérification positive : **`ACAS`** (`mohamed_chafiq` = *Ateliers et Chantiers d'Agadir et du Souss*) et **`HIST`** (`anouar_hajji` = *Hercules International Sports Tanger*) sont de vrais employeurs.
6. **Tri ISO-2 des doubles nationalités** : `jacqueline_mathias` normalisée `MA;FR` → `FR;MA` (verrouillé par #22).
7. **Faux positif `TODO` dans `scripts/validate_data.py`** : `check_source()` utilise désormais une recherche par mot entier (`\bTODO\b`) pour ne pas bloquer l'URL valide `leseco.ma/...mastodontes...`.
8. **Audit millésime CA `maroc1000.net`** : sur les `25` plus grandes entreprises actives à `<= 2023`, **`12`** mises à jour vérifiées (`10` FY2025 + `2` FY2024 : `afriquia_smdc`, `marjane_holding`, `cac_centrale_automobile`, `jesa`, `winxo`, `ziz_carburants`, `ola_energy_maroc`, `riva_industrie`, `maghreb_steel`, `alf_sahel`, `vivo_energy_maroc`, `petrom`). Les `13` autres fiches `maroc1000.net` sans corroboration externe indépendante sont conservées prudemment à `2023` (signal `maroc1000_dataset`).
9. **Complétions `start_date` et `accession_mode`** : +3 `start_date` vérifiées (`copag` `2016`, `safi_energy_company` `2014`, `snce` `2000`) et +1 `accession_mode` (`risma_mohammed_amine_echcherki_ceo` → `external_private_hire`).

---

## 4. Impact exact sur les résultats du Packet 5 (`6f72179` → Packet 5C)

### 4.1 Concentration scolaire (HHI 0–10 000 et Top 5 écoles)

| Segment | HHI Avant (`6f72179`) | HHI Après (5C) | Delta HHI | Écoles distinctes (Av → Ap) | Top 3 écoles (Après 5C) |
|---|---:|---:|---:|---:|---|
| `CEO_Top25_2026` | 720 | **720** | +0 | 21 → **21** | CentraleSupélec:5; Autodidacte:1; Faculté de Médecine et de Pharmacie de Casablanca:1 |
| `CEO_MASI_2026` | 268 | **272** | +4 | 53 → **52** | CentraleSupélec:5; EMI Rabat:5; ESCP Business School:3 |
| `CEO_EEP_2026` | 744 | **761** | +17 | 24 → **23** | EMI Rabat:7; EHTP Casablanca:3; École Polytechnique:2 |
| `CEO_Foreign_2026` | 322 | **414** | +92 | 34 → **30** | ESCP Business School:4; ESTP Paris:2; INSA Lyon:2 |
| `CEO_Family_2026` | 433 | **433** | +0 | 29 → **29** | Autodidacte:4; EPFL:2; Université Paris-Sorbonne:2 |
| `COMEX_N1_2026` | 276 | **278** | +2 | 75 → **74** | EMI Rabat:12; ISCAE:8; EHTP Casablanca:5 |
| `Panel_2000_2007` | 530 | **598** | +68 | 41 → **39** | École Polytechnique:12; École des Ponts ParisTech:8; Mines Paris:7 |
| `Panel_2021_2026` | 679 | **737** | +58 | 35 → **32** | EMI Rabat:11; CentraleSupélec:10; EHTP Casablanca:4 |

### 4.2 Réseau d'incubateurs (`module4_networks.py`, lecture directe des jetons canonisés)

- **Graphe de circulation inter-entreprises (2000–2026)** : `43` dirigeants multi-mandats | `61` entreprises, `55` arêtes | `18` composantes connexes (composante géante : **`18`** entreprises) | assortativité par régime : **`0,275`** | modularité : **`0,817`** | transitions intra-régime : **`59,6 %`** (`n = 52`).
- **Graphe biparti des incubateurs (`prior_key_employers` nettoyés)** : `443` individus, `713` employeurs distincts | projection (degré ≥ 3) : `68` incubateurs, `146` liens, modularité : **`0,455`**.

| Rang | Incubateur (Après 5C) | `n_alumni` (Ap) | `n_alumni` (Av `6f72179`) | Régimes atteints | `proj_betweenness` | Communauté |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **CDG** | 23 | 23 | 2 | 0,140 | 1 |
| 2 | **OCP** | 18 | 18 | 5 | 0,077 | 5 |
| 3 | **ONA** | 14 | 12 | 4 | 0,139 | 1 |
| 4 | **BMCI** | 14 | 14 | 4 | 0,099 | 2 |
| 5 | **Ministère des Finances** | 13 | 13 | 4 | 0,113 | 1 |
| 6 | **Procter & Gamble** | 11 | 10 | 4 | 0,115 | 3 |
| 7 | **Attijariwafa Bank** | 11 | 11 | 5 | 0,037 | 2 |
| 8 | **BNP Paribas** | 11 | 11 | 4 | 0,025 | 2 |
| 9 | **Crédit du Maroc** | 10 | 10 | 3 | 0,047 | 2 |
| 10 | **Société Générale** | 10 | 9 | 3 | 0,027 | 2 |
| 11 | **Bank of Africa** | 10 | 9 | 5 | 0,058 | 2 |
| 12 | **BCP** | 8 | 8 | 4 | 0,000 | 1 |
| 13 | **Ministère de l'Intérieur** | 8 | 8 | 1 | 0,015 | 6 |
| 14 | **Royal Air Maroc** | 7 | 7 | 3 | 0,026 | 1 |
| 15 | **Ministère du Commerce et de l'Industrie** | 7 | — | 2 | 0,021 | 1 |

### 4.3 Stabilité des tests économétriques (Modules 1, 2 et 3)

| Indicateur clé | Avant (`6f72179`) | Après (Packet 5C) | Verdict |
|---|---:|---:|---|
| Actionnariat domine (nb / 9 variables) | 5/9 | **5/9** | Stable |
| `ma_ge` trend plein (OR/déc., `p cluster` racine `al_mada`) | 1,71 (`0,0017`) | **1,71 (`0,0018`)** | Robuste |
| `ma_ge` trend périm. const. (OR/déc., `p cluster`) | 1,50 (`0,0214`) | **1,50 (`0,0214`)** | Robuste |
| `cons_ib` trend plein (OR/déc., `p cluster`) | 1,48 (`0,0024`) | **1,48 (`0,0024`)** | Robuste |
| `fr_ge` trend plein (CA `p`, `p cluster`) | `0,0061` / `0,0609` | **`0,0061` / `0,0633`** | Fragile confirmé |
| KM médiane `ALL` datés (ans) | 7,07 | **7,07** | Stable |
| KM entrants ≥ 2000 : `listed_private` / `eep_public` / `foreign_subsidiary` | 7,09 / 6,61 / 3,96 | **6,69 / 6,61 / 3,96** | Stable |
| Log-rank 4 modes accession (≥ 2000, `chi2` / `p`) | 41,82 / `0,00000` | **41,73 / `0,00000`** | Robuste |
| Firth `Spec A` `ma_ge` (OR, `p PLRT`) | 0,14 (`0,00763`) | **0,14 (`0,00763`)** | Identique |
| Firth `Spec A` `cons_stint` (OR, `p PLRT`) | 0,22 (`0,00371`) | **0,22 (`0,00371`)** | Identique |
| Firth `Spec A` `fn_legal_hr` (OR, `p PLRT`) | 0,11 (`0,03088`) | **0,11 (`0,03088`)** | Identique |
| Contrefactuel genre MASI (part attendue %) | 13,7 % | **13,7 %** | Identique |

---

## 5. Validation finale (`scripts/validate_data.py` — 23 contrôles)

```text
=== VALIDATION MOROCCO-CEO-STUDY ===
companies.csv   : 252 lignes (panel 2000-2026 : 146, échantillon N-1 : 25)
individuals.csv : 592 dirigeants uniques
mandates.csv    : 652 mandats (227 CEO courants 2026 + 266 CEO historiques 2000-2025 + 158 COMEX_N1 courants)
signals.jsonl   : 187 signaux
Liens profonds  : companies=252/252 (100.0%) | individuals=592/592 (100.0%) | mandates=652/652 (100.0%)

AVERTISSEMENTS (12) :
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'adil_boutaleb' vs 'aziz_boutaleb'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'amine_lahbichi' vs 'amine_lahrichi'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_amimi' vs 'mohamed_amine'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chafiq' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chami' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'noureddine_rais' vs 'noureddine_sail'
  [WARN] [COUVERTURE CEO] (agence_bouregreg) sans mandat courant — documenté dans notes
  [WARN] [COUVERTURE CEO] (bgn_energy_maroc) sans mandat courant — documenté dans notes
  [WARN] [COUVERTURE CEO] (ficosa_international_maroc) sans mandat courant — documenté dans notes
  [WARN] [signals.jsonl L187] entity_id='maroc1000_dataset' hors company_id (signal transversal)

STATUT : OK (0 erreur)
```

- `git ls-files data/raw/` et `git log --all --stat -- data/raw` : **vides**.
