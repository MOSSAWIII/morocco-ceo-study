# Rapport d'audit contradictoire Ground Truth et variable générationnelle — Task Packet 5D (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Référence Avant → Après :** commit `cfa8f29` → Packet 5D (`origin/main`) | **Graine d'échantillonnage :** `20261231`  
**Dimensions finales :** **252 entreprises** | **592 dirigeants uniques** | **652 mandats** | **190 signaux faibles** (+3).  
**Nouvelles URLs 5D vérifiées en HTTP :** `122` → `{"ok_2xx_3xx": 109, "waf_or_auth": 13}` (**0 `404`/`410`, 0 DNS, 0 timeout**).

---

## 1. Chantier A — Audit contradictoire Ground Truth (`n = 80` fiches)

Relecture directe des **56 PDF AMMC locaux** (`data/raw/ammc_pdfs/`), des pages officielles et contre-vérification publique indépendante sur **5 points** (identité/mandat actif au 30/12/2026, dates, école/catégorie/pays, fonction dominante, accession et `consulting_or_ib_stint`).

### 1.1 Taux d'erreur factuelle par strate (IC 95 % de Wilson sur erreurs majeures)

| Strate | `n` audité | `VERIFIED_OK` | `MINOR_ERROR` | `MAJOR_ERROR` | `UNVERIFIABLE_OPAQUE` | Taux majeur (IC 95 %) | Taux total (MAJ+MIN) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `CEO_Top25` | 25 | 19 | 6 | **0** | 0 | 0,0 % ([0,0; 13,3]) | 24,0 % |
| `COMEX_N1` | 18 | 7 | 6 | **2** | 3 | 11,1 % ([3,1; 32,8]) | 44,4 % |
| `CEO_MASI_hors_Top25` | 10 | 4 | 1 | **1** | 4 | 10,0 % ([1,8; 40,4]) | 20,0 % |
| `CEO_EEP_2026` | 8 | 6 | 1 | **0** | 1 | 0,0 % ([0,0; 32,4]) | 12,5 % |
| `CEO_Hist_2000_2025` | 11 | 7 | 4 | **0** | 0 | 0,0 % ([0,0; 25,9]) | 36,4 % |
| `CEO_Unlisted_Foreign_2026` | 8 | 2 | 2 | **2** | 2 | 25,0 % ([7,1; 59,1]) | 50,0 % |
| Échantillon stratifié (hors Top 25) | **55** | 26 | 14 | **5** | 10 | **9,1 %** ([3,9; 19,6]) | 34,5 % |
| **TOTAL AUDITÉ (Vague 1)** | **80** | 45 | 20 | **5** | 10 | **6,2 %** ([2,7; 13,8]) | 31,2 % |

**Extension adaptative Vague 2 (`consulting_or_ib_stint` sur `COMEX_N1`) :** après détection de `2` faux positifs HR/juridique en Vague 1 (`DIORH`, `Artémis Conseil`), les **`32` autres fiches `COMEX_N1`** codées `true` ont toutes été vérifiées (`40/40` auditées au total). Verdicts Vague 2 : **`21` `CONFIRMED_TRUE`**, **`5` `FLIP_TO_FALSE`**, **`6` `UNVERIFIABLE`** — soit **`7` faux positifs `true → false` corrigés** sur l'ensemble de `COMEX_N1`.

### 1.2 Corrections majeures appliquées (`29` champs sur Vagues 1 + 2)

| Lot | Table.ID | Champ | Avant → Après | Grade | Justification |
|---|---|---|---|---|---|
| `5D-A2` | `individuals.khalid_nasr` | `dominant_function_pre_ceo` | `commercial_marketing` → `finance_audit` | A | DR_BOA_021_2026.pdf (05/08/2026, p. 64) shows an entire career in finance, capital markets, and investment ban |
| `5D-A2` | `individuals.kenza_sefrioui` | `birth_year` | `1979` → `` | B | HOMONYM CONFLATION: 'Born in Paris in 1979' belongs to Kenza Sefrioui the Moroccan cultural journalist, litera |
| `5D-A2` | `individuals.kenza_sefrioui` | `secondary_degree_or_mba` | `Doctorat en littérature comparée, Univer` → `` | B | HOMONYM CONFLATION: The PhD in Comparative Literature from Université Paris IV-Sorbonne (Prix Grand Atlas thes |
| `5D-A2` | `individuals.kenza_sefrioui` | `notes` | `Née en 1979 à Paris. Fille du PDG fondat` → `Née en 1979 à Paris. Fille du PDG fondateur A` | B | Removes conflated homonym attributes (Paris 1979 birth, Sorbonne PhD, publisher career). |
| `5D-A2` | `individuals.redouan_bayed` | `primary_school_name` | `Université Pierre-et-Marie-Curie (Paris ` → `` | B | UNSOURCED / CONTRADICTS OWN NOTES & AMMC: ind_notes itself states 'Formation initiale non confirmée publiqueme |
| `5D-A2` | `individuals.redouan_bayed` | `primary_school_category` | `fr_university` → `unknown` | B | Specific school in Rouen is not confirmed in AMMC filings or public press; cannot assert fr_university vs fr_g |
| `5D-A2` | `individuals.redouan_bayed` | `primary_degree_level` | `master` → `unknown` | B | DESS Électronique (Paris VI) is unsourced/unverified in AMMC and public press. |
| `5D-A2` | `individuals.redouan_bayed` | `secondary_degree_or_mba` | `DESS Électronique (Paris VI)` → `` | B | Unsourced/unverified claim contradicting record's own ind_notes. |
| `5D-A2` | `individuals.redouan_bayed` | `prior_key_employers` | `École Supérieure d'Électronique de Rouen` → `Innovatron Ingénierie` | A | A school name ('École Supérieure d'Électronique de Rouen') was erroneously entered as a prior employer. AMMC M |
| `5D-A3` | `individuals.gilles_fromageot` | `primary_degree_level` | `mba` → `ingenieur` | A | IE Business School was a LATER Executive MBA (2008), not his primary degree. CFG Bank's AMMC Document de Référ |
| `5D-A3` | `individuals.gilles_fromageot` | `primary_school_name` | `IE Business School` → `Universitat Politècnica de Catalunya (UPC)` | A | Primary degree misattributed to later Executive MBA (IE Business School, 2008) instead of his engineering degr |
| `5D-A3` | `individuals.gilles_fromageot` | `consulting_or_ib_stint` | `unknown` → `true` | A | CFG Bank's AMMC Document de Référence (p. 45) explicitly states: 'Il a débuté sa carrière en 2000 en tant qu'a |
| `5D-A3` | `individuals.hassan_boulaknadal` | `consulting_or_ib_stint` | `false` → `true` | A | CFG Bank's AMMC Document de Référence (August 2026, p. 46) explicitly confirms he held executive responsibilit |
| `5D-B1` | `individuals.amjad_hebbazi` | `primary_school_name` | `University of Hawaii` → `Université Al Akhawayn (AUI)` | A | AMMC Grade A Akdital_RFA_2024.pdf p.8 (& DR_AKDITAL_006_2024_1.pdf) states explicitly: 'Bachelor en finance et |
| `5D-B1` | `individuals.amjad_hebbazi` | `primary_school_category` | `intl_north_america` → `ma_grande_ecole_com` | A | Aligned with primary_school_name correction to Université Al Akhawayn (AUI) per Akdital RFA 2024 p.8. |
| `5D-B1` | `individuals.amjad_hebbazi` | `primary_study_country` | `US` → `MA` | A | Aligned with primary_school_name correction to Université Al Akhawayn (AUI) per Akdital RFA 2024 p.8. |
| `5D-B1` | `individuals.mohamed_lahlou_alliances` | `consulting_or_ib_stint` | `true` → `false` | B | Strict codebook audit: CFC Audit Systèmes (founded 1970s, dir. Hamid Lahlou) is a small independent Moroccan C |
| `5D-B1` | `individuals.adil_bouya` | `consulting_or_ib_stint` | `true` → `false` | B | Strict codebook audit: BJ Group / BJ Consult is a market research and survey/polling agency (CAPI/CATI, myster |
| `5D-B1` | `individuals.samir_mezine` | `consulting_or_ib_stint` | `true` → `false` | A | Strict codebook audit: entire career within BNP Paribas commercial/corporate banking and internal audit (Trade |
| `5D-B1` | `individuals.houda_chafil` | `consulting_or_ib_stint` | `true` → `false` | B | Strict codebook audit: career spanned commercial/corporate banking (BMCI chargée d'affaires entreprises, Bank  |
| `5D-B2` | `individuals.yasmine_tabet_derraz` | `consulting_or_ib_stint` | `true` → `false` | B | Strict codebook audit: jurist & independent ethics/governance advisor (Lesieur Cristal Ethika program); NO str |
| `5D-B2` | `individuals.amine_cherrat` | `primary_school_name` | `École Centrale de Nantes` → `TBS Education (ex-ESC Toulouse)` | A | AMMC Note d'Information Lafarge Ciments S.A. states Mohamed Amine Cherrat (né en 1971, Lafarge 2000 East Med & |
| `5D-B2` | `individuals.amine_cherrat` | `primary_school_category` | `fr_grande_ecole_ing` → `fr_grande_ecole_com` | A | Aligned with corrected primary school TBS Education (ex-ESC Toulouse / ESCT) per AMMC Lafarge Ciments filing. |
| `5D-B2` | `individuals.amine_cherrat` | `primary_degree_level` | `ingenieur` → `bac_plus_5` | A | Aligned with corrected primary school TBS Education (ex-ESC Toulouse / ESCT) per AMMC Lafarge Ciments filing. |
| `5D-B2` | `individuals.amine_cherrat` | `secondary_degree_or_mba` | `MBA École des Ponts ParisTech` → `ENA (France)` | A | AMMC Lafarge Ciments filing states ESCT and ENA (France), not MBA École des Ponts ParisTech. |
| `5D-B2` | `individuals.amine_cherrat` | `consulting_or_ib_stint` | `unknown` → `true` | A | AMMC Lafarge Ciments filing states strategy consultant at Bossard & Gemini Consulting (Paris) prior to joining |
| `5D-B3` | `individuals.najib_hakim_belmaachi` | `primary_school_name` | `IHES Casablanca` → `HEC Montréal` | A | Error/homonym in CSV (listed IHES Casablanca 1997-2001). Official Mutandis DR p.42 and Disway RFA 2023 p.87 co |
| `5D-B3` | `individuals.najib_hakim_belmaachi` | `primary_school_category` | `ma_grande_ecole_com` → `intl_north_america` | A | Follow-on from school correction IHES Casablanca -> HEC Montréal (Canada). |
| `5D-B3` | `individuals.najib_hakim_belmaachi` | `primary_study_country` | `MA` → `CA` | A | Follow-on from school correction IHES Casablanca (MA) -> HEC Montréal (CA). |

*(Plus **47 corrections mineures** : dates affinées `YYYY → YYYY-MM-DD`, notes texte périmées réalignées, titres complets, `primary_degree_level`, `international_career`, `prior_key_employers` ; `3` cas limites prudemment conservés en notes : `hassan_boulaknadal`, `hamza_kabbaj`, `omar_el_harti`.)*

---

## 2. Chantier B — Couverture générationnelle Avant (`cfa8f29`) → Après (Packet 5D)

- **Nouvelle colonne :** `graduation_year` ajoutée dans `individuals.csv` juste après `primary_study_country` (**+103** années de diplôme principal sourcées, **0** estimation, **0** `Autodidacte`).
- **`birth_year` :** **+27** nouvelles années de naissance sourcées (**-1** purge d'homonymie sur `kenza_sefrioui`).

| Groupe | `n` uniques | `birth_year` Av (`cfa8f29`) | `birth_year` Ap (5D) | `graduation_year` Ap (5D) | **Combiné (`birth` OU `grad`)** |
|---|---:|---:|---:|---:|---:|
| `CEO_Top25` | 25 | 11/25 (44,0 %) | **14/25 (56,0 %)** | **13/25 (52,0 %)** | **20/25 (80,0 %)** |
| `COMEX_N1` | 158 | 15/158 (9,5 %) | **27/158 (17,1 %)** | **46/158 (29,1 %)** | **61/158 (38,6 %)** |
| `CEO_MASI_2026` | 79 | 18/79 (22,8 %) | **28/79 (35,4 %)** | **32/79 (40,5 %)** | **46/79 (58,2 %)** |
| `CEO_MASI_hors_Top25` | 55 | 8/55 (14,5 %) | **15/55 (27,3 %)** | **19/55 (34,5 %)** | **27/55 (49,1 %)** |
| `CEO_EEP_2026` | 40 | 13/40 (32,5 %) | **17/40 (42,5 %)** | **20/40 (50,0 %)** | **24/40 (60,0 %)** |
| `CEO_Hist_2000_2025` | 228 | 91/228 (39,9 %) | **92/228 (40,4 %)** | **9/228 (3,9 %)** | **96/228 (42,1 %)** |
| `CEO_Unlisted_Foreign_2026` | 114 | 16/114 (14,0 %) | **20/114 (17,5 %)** | **12/114 (10,5 %)** | **27/114 (23,7 %)** |
| `ALL_individuals` | 592 | 142/592 (24,0 %) | **171/592 (28,9 %)** | **103/592 (17,4 %)** | **233/592 (39,4 %)** |

---

## 3. Premier diagnostic générationnel (`CEO Top 25` vs `COMEX_N1`, `ma_ge` vs `fr_ge`, conseil/IB)

> **Transparence méthodologique :** `birth_year` et `graduation_year` stockés dans `individuals.csv` sont **100 % observés et sourcés**. Le **proxy combiné `grad_or_birth+23`** (`graduation_year` si connu, sinon `birth_year + 23`) est **strictement calculé en mémoire** pour ce diagnostic et n'est jamais écrit dans les CSV.

| Comparaison | `n1` | Médiane (Moy.) g1 | `n2` | Médiane (Moy.) g2 | Écart moy. (ans) | Mann-Whitney `p` | Welch `p` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `birth_year` pur : CEO Top 25 vs COMEX_N1 | 14 | 1962,0 (1960,0) | 27 | 1971,0 (1970,1) | -10.1 | `0,0034` | `0,0085` |
| `graduation_year` pur : CEO Top 25 vs COMEX_N1 | 13 | 1989,0 (1987,8) | 46 | 1998,0 (1998,1) | -10.2 | `0,0005` | `0,0066` |
| **Proxy `grad_or_birth+23`** : CEO Top 25 vs COMEX_N1 | 20 | 1987,0 (1985,9) | 61 | 1997,0 (1996,8) | -10.9 | `0,0000` | `0,0003` |
| **Proxy `grad_or_birth+23`** : COMEX_N1 `ma_ge` vs `fr_ge` | 21 | 1997,0 (1996,0) | 23 | 2000,0 (1998,5) | -2.5 | `0,2299` | `0,1924` |
| **Proxy `grad_or_birth+23`** : CEO MASI `ma_ge` vs `fr_ge` | 4 | 1994,5 (1994,8) | 22 | 1989,0 (1989,2) | +5.5 | `0,2403` | `0,1419` |
| **Proxy `grad_or_birth+23`** : COMEX_N1 `cons_ib=true` vs `false` | 21 | 1999,0 (1998,0) | 34 | 1996,0 (1995,9) | +2.1 | `0,2180` | `0,2882` |
| `graduation_year` pur : COMEX_N1 `ma_ge` vs `fr_ge` | 20 | 1997,0 (1996,1) | 17 | 2001,0 (2000,2) | -4.1 | `0,0523` | `0,0501` |

---

## 4. Impact sur les résultats du Packet 5 (`cfa8f29` → Packet 5D)

| Indicateur clé | Avant (`cfa8f29`) | Après (Packet 5D) | Interprétation |
|---|---:|---:|---|
| Actionnariat domine (nb / 9 variables) | 5/9 | **5/9** | Stable |
| `ma_ge` trend plein (OR/déc., `p cluster`) | 1,71 (`0,0018`) | **1,68 (`0,0027`)** | Robuste |
| `cons_ib` trend plein (OR/déc., `p cluster`) | 1,48 (`0,0024`) | **1,47 (`0,0027`)** | Robuste |
| Paradoxe conseil/IB **Spec A** (`CEO` vs `N-1`, Fisher `p`) | 12,0 % vs 32,8 % (`0,052`) | **12,0 % vs 27,6 % (`0,1300`)** | Écart réduit après purge des 7 faux positifs ! |
| Paradoxe conseil/IB **Spec B** (MASI élargi, Fisher `p`) | — | **12,2 % vs 27,6 % (`0,0124`)** | Contrôle élargi |
| Paradoxe conseil/IB **Spec C** (hors Sonasid/Cosumar, `p`) | — | **13,0 % vs 28,3 % (`0,1925`)** | Contrôle robustesse |
| Firth `Spec A` `ma_ge` (OR, `p PLRT`) | 0,14 (`0,00763`) | **0,12 (`0,00412`)** | Robuste |
| Firth `Spec A` `cons_stint` (OR, `p PLRT`) | 0,22 (`0,00371`) | **0,24 (`0,00596`)** | À lire avec la purge 5D |
| Firth `Spec A` `fn_legal_hr` (OR, `p PLRT`) | 0,11 (`0,03088`) | **0,10 (`0,02245`)** | Robuste |

---

## 5. Validation finale (`scripts/validate_data.py` — 25 contrôles)

```text
=== VALIDATION MOROCCO-CEO-STUDY ===
companies.csv   : 252 lignes (panel 2000-2026 : 146, échantillon N-1 : 25)
individuals.csv : 592 dirigeants uniques
mandates.csv    : 652 mandats (227 CEO courants 2026 + 266 CEO historiques 2000-2025 + 158 COMEX_N1 courants)
signals.jsonl   : 190 signaux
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
