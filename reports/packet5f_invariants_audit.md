# Audit et suite de tests fondamentaux d'invariants multi-granularités — Task Packet 5F (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Référence Avant → Après :** commit `f190b08` → Packet 5F (`origin/main`)  
**Architecture pérenne :** `tests/test_data_invariants.py` (`pytest`), `scripts/run_invariants.py` (lanceur autonome), `data/invariant_exceptions.json` (registre auditable des `SOFT FLAG` acquittés).

---

## 1. Bilan Avant (scan à blanc `f190b08`) → Après (Packet 5F)

| Indicateur | Avant (scan à blanc) | Après (Packet 5F) |
|---|---:|---:|
| **`HARD FAIL` (bloquants)** | 10 | **0** |
| **`SOFT FLAG` non acquittés** | 58 | **0** |
| **`SOFT FLAG` acquittés (occurrences / clés uniques)** | 0 / 0 | **29 / 24** |
| **Exceptions orphelines** | 0 | **0** |
| **Corrections de données appliquées** | — | **41** |
| **`m5_size_effects.csv` `Q4 rev_max` (MDH)** | `382 000 0` (`Actifs` CDG inclus) | **`113 940.0`** (flux `CA`/`PNB`/`Primes` purs) |

---

## 2. Catalogue des règles d'invariants implémentées (5 granularités)

| Niveau | Règle (`rule_id`) | Sévérité | Définition |
|---|---|---|---|
| 1 — Individu | `L1_BIRTH_YEAR_RANGE` | `HARD` | `birth_year` dans `[1920, 2005]` |
| 1 — Individu | `L1_ACTIVE_AGE_2026` | `HARD` / `SOFT` | Âge en 2026 : `HARD` hors `[22, 98]`, `SOFT` hors `[28, 85]` |
| 1 — Individu | `L1_GRAD_MINUS_BIRTH` | `HARD` / `SOFT` | `graduation_year - birth_year` : `HARD` hors `[17, 45]`, `SOFT` hors `[19, 28]` |
| 1 — Individu | `L1_SCHOOL_CATEGORY_COHERENCE` | `HARD` | École renseignée sans catégorie ou libellé descriptif non canonique |
| 1 — Individu | `L1_SCHOOL_COUNTRY_COHERENCE` | `HARD` | Cohérence stricte `primary_school_category` ↔ `primary_study_country` |
| 1 — Individu | `L1_BINARY_FLAGS_EVIDENCE` | `SOFT` | Flags `consulting_or_ib_stint`, `public_sector_stint`, `international_career` cohérents avec employeurs/notes/pays |
| 1 — Individu | `L1_GENDER_TITLE_COHERENCE` | `HARD` / `SOFT` | `M` avec titre féminin (`HARD`) ; `F` avec titre masculin (`SOFT`) |
| 1 — Individu/Global | `L1_ENCODING_SENTINELS` | `HARD` | Absence de mojibake (`Ã©`, `â€™`) et de sentinelles (`N/A`, `TBD`, `null`, `None`) |
| 2 — Mandat | `L2_AGE_AT_START` | `HARD` / `SOFT` | Âge à la prise de poste (`birth_year` ou proxy `grad-23`) : `HARD` hors `[20, 82]`, `SOFT` `< 27` hors fondateur/héritier ou `> 72` |
| 2 — Mandat | `L2_START_GE_GRAD` | `HARD` / `SOFT` | `start_year >= graduation_year` (`HARD` salarié/État, `SOFT` fondateur/héritier) |
| 2 — Mandat | `L2_DATES_AND_DURATION` | `HARD` / `SOFT` | `end >= start`, date `<= 2026-12-31` (`HARD`) ; durée `> 35` ans hors fondateur/héritier (`SOFT`) |
| 2 — Mandat | `L2_CURRENT_VS_END_DATE` | `HARD` | `is_current_2026=true` ⇒ `end_date` vide ; `false` ⇒ `end_date` remplie |
| 2 — Mandat | `L2_ROLE_VS_TITLE` | `SOFT` | `CEO` à titre purement fonctionnel ou `COMEX_N1` à titre nu de numéro 1 |
| 2 — Mandat | `L2_NON_EMPTY_TITLE` | `HARD` | `exact_title` non vide |
| 3 — Inter-tables | `L3_REGIME_ACCESSION_COMPAT` | `HARD` / `SOFT` | `eep_public` + fondateur/héritier (`HARD`) ; privé/étranger + `state_appointment` (`SOFT`) |
| 3 — Inter-tables | `L3_SIMULTANEOUS_ACTIVE_CEOS` | `SOFT` | Cumul PDG actif sur ≥ 2 entreprises hors même groupe racine |
| 3 — Inter-tables | `L3_CURRENT_ON_ACTIVE_COMPANY` | `HARD` | Aucun mandat courant sur entreprise non `active` |
| 3 — Inter-tables | `L3_N1_SAMPLE_COHERENCE` | `HARD` | Cohérence `in_n1_control_sample` / `comex_n1_public_available` / mandats `COMEX_N1` |
| 3 — Inter-tables | `L3_PARENT_GRAPH_AND_TOP_LEVEL` | `HARD` | Graphe `parent_group_id` acyclique, parents valides, filiales non `top_level` |
| 3 — Inter-tables | `L3_SIGNALS_SCHEMA` | `HARD` / `SOFT` | Champs requis non vides (`HARD`) ; `entity_id` transversal hors `companies.csv` (`SOFT`) |
| 4 — Macro/Entreprise | `L4_REVENUE_PLAUSIBILITY` | `HARD` / `SOFT` | `> 0` + métrique requise (`HARD`) ; flux `< 10` ou `> 100 000` MDH, `Actifs > 500 000` (`SOFT`) |
| 4 — Macro/Entreprise | `L4_MACRO_PARTITIONS` | `HARD` | `MASI + non-MASI = actifs`, panel `= 146`, échantillon N-1 `= 25`, `Actifs` réservés au secteur financier |
| 5 — Tables analytiques | `L5_TABLES_COMPLETE` | `HARD` | Les `25` CSV de `reports/tables/` présents et non vides |
| 5 — Tables analytiques | `L5_MODEL_CONVERGENCE` | `HARD` | `converged = True` à 100 % sur Firth/LPM |
| 5 — Tables analytiques | `L5_NO_INF_OR_BAD_NAN` | `HARD` | `0` `Inf`/`-Inf`, `0` `NaN` dans les colonnes de comptage |
| 5 — Tables analytiques | `L5_ACTIFS_EXCLUDED_FROM_SIZE` | `HARD` | `Q4 rev_max` de `m5_size_effects.csv` ≤ max flux `CA`/`PNB`/`Primes` |
| 5 — Tables analytiques | `L5_SAMPLE_COUNTS_MATCH` | `HARD` | Concordance exacte des `n` entre `reports/tables/` et `data/*.csv` + présence de `cohort_2000_plus_non_founder` |

---

## 3. Anomalies de données et correctifs analytiques majeurs (Packet 5F)

### 3.1 Correctifs analytiques (`scripts/analysis/module5_free_exploration.py`)
- **Isolation stricte des flux dans `m5_size_effects.csv`** : exclusion de `revenue_metric_type == 'Actifs'` (`cdg_group` `382 000` MDH  `cimr` `102 000` MDH  `cdg_capital` `21 700` MDH). `Q4 rev_max` reflète désormais le plus grand flux réel (`113 940.0` MDH  `ocp_group`).
- **Contrôle de troncature `<2000` dans `m5_age_at_appointment.csv`** (`cohort_2000_plus_non_founder`) : même en retirant `<2000` et tous les fondateurs/héritiers, le vieillissement managérial reste significatif — Spearman proxy `rho = 0.207` (`p = 0.01140`, `n = 148`) ; Spearman observé `rho = 0.259` (`p = 0.00393`, `n = 122`), contre `rho = 0.348` (`p = 0.00000`, `n = 198`) sur le panel brut.

### 3.2 Journal complet des `41` corrections appliquées

- SCHOOL_CLEAR hadj_fahim: 'École du Génie Rural' -> '' (moved to notes)
- SCHOOL_SET ayman_cheikh_lahlou: 'École de commerce à Lille (FR)' -> 'SKEMA Business School' (fr_grande_ecole_com, FR)
- SCHOOL_SET sakher_el_materi: 'Certificat en gestion (Bruxelles)' -> 'United Business Institute (Bruxelles)' (intl_europe_other, BE)
- SCHOOL_CLEAR_DESC francis_savoye: 'Université française non précisée (Maîtrise sciences économiques)' -> '' (moved to notes)
- SCHOOL_CLEAR_DESC rachid_mohammadi: 'École américaine non précisée (diplôme ingénieur)' -> '' (moved to notes)
- SCHOOL_CLEAR_DESC younes_el_aouad: 'Master commerce et marketing (école non précisée)' -> '' (moved to notes)
- GRAD_CLEAR_PHD ahmed_amin_benjelloun_touimi: '1991' -> '' (moved to secondary_degree_or_mba)
- GRAD_CLEAR_PHD driss_mounji: '1999' -> '' (moved to secondary_degree_or_mba)
- MANDATE_FIX tgcc_moulay_ahmed_iraqui_comex_n1: start_date '1999' -> ''
- MANDATE_FIX ennakl_automobiles_sakher_el_materi_2005_ceo: accession_mode->founder, start_date->2006-09-06
- COMPANY_FIX longometal_afrique: ownership_regime->foreign_subsidiary, board_control_type->foreign_parent, is_joint_venture->true (sister of sonasid under NSI)
- MERGER_FIX allianz_maroc -> sanlam_maroc (AGE 2026-07-02): status=merged, has_autonomous_ceo=false, mandate closed
- TITLE_FIX safran_aircraft_engine_services_morocco_zahira_bouaouda_ceo: 'Directeur Général' -> 'Directrice Générale'
- TITLE_FIX smt_tabacs_alina_vicovan_ceo: 'Directeur Général' -> 'Directrice Générale'
- TITLE_FIX toyota_du_maroc_salma_moukbil_ceo: 'Directeur Général' -> 'Directrice Générale'
- FLAG_FLIP abdeslam_alaoui_smaili.consulting_or_ib_stint: true -> false (IT consulting)
- FLAG_CLUE ali_harraj.consulting_or_ib_stint: clue added
- FLAG_CLUE amine_guennoun.consulting_or_ib_stint: clue added
- FLAG_CLUE ayoub_azami.consulting_or_ib_stint: clue added
- FLAG_CLUE bassim_jai_hokimi.consulting_or_ib_stint: clue added
- FLAG_CLUE brahim_benjelloun_touimi.consulting_or_ib_stint: clue added
- FLAG_CLUE christophe_buso.consulting_or_ib_stint: clue added
- FLAG_CLUE hatim_senhaji.consulting_or_ib_stint: clue added
- FLAG_CLUE jean_francois_fourt.consulting_or_ib_stint: clue added
- FLAG_CLUE naziha_belkeziz.consulting_or_ib_stint: clue added
- FLAG_CLUE saad_bendidi.consulting_or_ib_stint: clue added
- FLAG_CLUE khalid_oudghiri.consulting_or_ib_stint: clue added
- FLAG_CLUE abderrahmane_saaidi.consulting_or_ib_stint: clue added
- FLAG_CLUE abdelmounaim_faouzi.consulting_or_ib_stint: clue added
- FLAG_CLUE amine_cherrat.consulting_or_ib_stint: clue added
- FLAG_CLUE luc_gerard_nyafe.public_sector_stint: clue added
- FLAG_FLIP mostapha_miri.public_sector_stint: true -> unknown
- FLAG_FLIP ali_bennis.international_career: true -> unknown
- FLAG_CLUE amine_kouch.international_career: clue added
- FLAG_FLIP badreddine_belghiti.international_career: true -> false
- FLAG_CLUE lhou_maacha.international_career: clue added
- FLAG_CLUE mohammed_regba.international_career: clue added
- FLAG_CLUE noureddine_sail.international_career: clue added
- FLAG_CLUE omar_naimi.international_career: clue added
- FLAG_CLUE redouan_bayed.international_career: clue added
- SIGNAL_CLEAN: removed literal '(N/A)' from masi_market data_gap signal

---

## 4. Registre des exceptions `SOFT FLAG` acquittées (`data/invariant_exceptions.json`, `n = 24` clés uniques)

| `rule_id` | `entity_id` | Date vérif. | Justification | Source |
|---|---|---|---|---|
| `L1_ACTIVE_AGE_2026` | `jacqueline_mathias` | `2026-12-31` | PDG active de Balima à 87 ans (née en 1939), confirmée par balima_rfa_2025_wp.pdf p. 67 (âge 86 en FY2025) et fiche AMMC 2738. | [source](https://www.ammc.ma/fr/espace-emetteurs/liste-des-emetteurs/2738) |
| `L1_ACTIVE_AGE_2026` | `othman_benjelloun` | `2026-12-31` | PDG actif de Bank of Africa et O Capital Group à 94 ans (né en 1932), confirmé par entretien Médias24 (juillet 2025) et DR_BOA_021_2026.pdf. | [source](https://medias24.com/2025/07/06/bilan-et-avenir-de-boa-un-entretien-avec-othman-benjelloun/) |
| `L1_BINARY_FLAGS_EVIDENCE` | `ahmed_rahhou:consulting_or_ib_stint` | `2026-12-31` | Passage banque/direction financière et transformation (Crédit du Maroc, Lesieur Cristal, CIH Bank) documenté historiquement dans la notice biographique. | [source](https://fr.wikipedia.org/wiki/Ahmed_Rahhou) |
| `L1_BINARY_FLAGS_EVIDENCE` | `ilyas_el_harti:international_career` | `2026-12-31` | Expérience antérieure chez A.R.D. Consultants et à l'international avant Akdital (DGD OST). | [source](https://ledesk.ma/enoff/ilyas-el-harti-nomme-dgd-operations-supports-et-transformation-du-groupe-akdital/) |
| `L1_BINARY_FLAGS_EVIDENCE` | `jauad_el_kharraz:consulting_or_ib_stint` | `2026-12-31` | Fondateur du cabinet de conseil WECEN (énergie/eau) après MEDRC (Oman) et RCREEE (Le Caire). | [source](https://lobservateur.info/article/120817/economie/jauad-el-kharraz-un-parcours-entre-recherche-eau-et-transition-energetique-a-la-tete-de-lamee) |
| `L1_BINARY_FLAGS_EVIDENCE` | `said_ibrahimi:consulting_or_ib_stint` | `2026-12-31` | Parcours bancaire/financier (BNP Paribas, BMCI, BMAO, CNCA, CFCA) documenté dans la biographie publique. | [source](https://fr.wikipedia.org/wiki/Sa%C3%AFd_Ibrahimi) |
| `L1_BINARY_FLAGS_EVIDENCE` | `severin_weig:consulting_or_ib_stint` | `2026-12-31` | Parcours direction financière / M&A corporate chez Heidelberg Materials avant Ciments du Maroc. | [source](https://www.moroccoworldnews.com/2024/01/24742/who-is-severin-weig-new-ceo-of-ciments-du-maroc/) |
| `L1_BINARY_FLAGS_EVIDENCE` | `tarik_senhaji:consulting_or_ib_stint` | `2026-12-31` | DG fondateur du fonds souverain Ithmar Capital (FMDT) puis DG de la Bourse de Casablanca et président de l'AMMC. | [source](https://www.finances.gov.ma/fr/pages/detail-actualite.aspx?fiche=2613) |
| `L1_BINARY_FLAGS_EVIDENCE` | `tarik_sijilmassi:consulting_or_ib_stint` | `2026-12-31` | Carrière banque/capital-investissement (CNCA/CAM, fondateur Tessera Capital) documentée dans DR_CAM_003_2022.pdf. | [source](https://www.ammc.ma/sites/default/files/DR_CAM_003_2022.pdf) |
| `L1_BINARY_FLAGS_EVIDENCE` | `younes_maamar:consulting_or_ib_stint` | `2026-12-31` | Expérience en structuration et financement de projets internationaux (Banque Mondiale / AES Corporation). | [source](https://ledesk.ma/enoff/younes-maamar-enrole-par-chariot-oil-gas-puis-heliporte-lixus/) |
| `L3_REGIME_ACCESSION_COMPAT` | `attijariwafa_bank_abdelaziz_alami_1968_ceo` | `2026-12-31` | Mandat historique débuté en 1968 sous influence publique/parapublique (BCM avant privatisation et fusion BCM-Wafabank 2003-2004). | [source](https://www.casablanca-bourse.com/sites/default/files/pemetteur/2026-07/communique%252008-01-03_fr.pdf) |
| `L3_REGIME_ACCESSION_COMPAT` | `maroc_telecom_abdeslam_ahizoune_1999_ceo` | `2026-12-31` | Nommé par l'État marocain en 1999 lorsque Maroc Telecom était encore un EEP avant sa privatisation partielle (Vivendi puis e&). | [source](https://medias24.com/2025/02/25/mohamed-benchaaboun-remplace-abdeslam-ahizoun-a-la-tete-de-maroc-telecom/) |
| `L3_REGIME_ACCESSION_COMPAT` | `maroc_telecom_mohamed_benchaaboun_ceo` | `2026-12-31` | Nomination en février 2025 avec aval explicite de l'État marocain (actionnaire minoritaire stratégique à 22 % aux côtés d'e&). | [source](https://fr.le360.ma/economie/qui-est-mohamed-benchaaboun-nouvel-homme-fort-de-maroc-telecom_USVJYTPOZ5DQ3IV6QWCR4OW46Q/) |
| `L3_REGIME_ACCESSION_COMPAT` | `ona_mourad_cherif_1999_ceo` | `2026-12-31` | Mandat historique 1999-2002 (ancien ministre nommé PDG de l'ONA avec aval des pouvoirs publics / actionnaire de contrôle). | [source](https://www.ammc.ma/sites/default/files/ONA2.pdf) |
| `L3_SIMULTANEOUS_ACTIVE_CEOS` | `ismail_akalay` | `2026-12-31` | Sociétés sœurs sous contrôle commun NSI (JV ArcelorMittal / Al Mada) : Sonasid (64,86 %) et Longométal Afrique (99,04 %) — distincte de Longométal Armatures. | [source](https://boursenews.ma/article/marches/ismail-akalay-reelu-asm) |
| `L3_SIMULTANEOUS_ACTIVE_CEOS` | `yves_peyrot_des_gachons` | `2026-12-31` | Sociétés sœurs sous contrôle commun Stellantis N.V. : PCAM/Stellantis Maroc (usine de Kénitra) et Sopriam (acquise à 100 % par Stellantis début 2025). | [source](https://lobservateur.info/article/116977/auto/stellantis-maroc-accelere-en-2025-et-signe-une-croissance-de-225-sur-le-marche-automobile) |
| `L3_SIGNALS_SCHEMA` | `masi_market` | `2026-12-31` | Identifiant transversal légitime pour signaux macro concernant l'ensemble du marché MASI. | [source](https://www.ammc.ma/fr/espace-emetteurs/liste-des-emetteurs/2780) |
| `L3_SIGNALS_SCHEMA` | `sector_eep` | `2026-12-31` | Identifiant transversal légitime pour signaux macro concernant le portefeuille public EEP. | [source](https://www.finances.gov.ma/fr/Nos-metiers/Pages/depp.aspx) |
| `L3_SIGNALS_SCHEMA` | `source_maroc1000` | `2026-12-31` | Identifiant transversal documentant la source de classement Maroc1000. | [source](https://www.maroc1000.net/Ordre-chiffre-d'affaires) |
| `L3_SIGNALS_SCHEMA` | `source_les500` | `2026-12-31` | Identifiant transversal documentant la source de classement Les 500 Global. | [source](https://les500.ma/classement/) |
| `L3_SIGNALS_SCHEMA` | `panel_family_holdings` | `2026-12-31` | Identifiant transversal documentant la méthodologie d'inclusion des holdings familiaux. | [source](https://medias24.com/2025/07/06/bilan-et-avenir-de-boa-un-entretien-avec-othman-benjelloun/) |
| `L3_SIGNALS_SCHEMA` | `maroc1000_dataset` | `2026-12-31` | Identifiant transversal documentant l'audit de millésime FY2023/FY2024 sur Maroc1000 (Packet 5C). | [source](https://www.maroc1000.net/Ordre-chiffre-d'affaires) |
| `L4_REVENUE_PLAUSIBILITY` | `ocp_group` | `2026-12-31` | Premier groupe industriel et exportateur du Maroc : CA consolidé FY2025 de 113 940 MDH vérifié sur rapports financiers officiels. | [source](https://www.ammc.ma/fr/espace-emetteurs/ocp) |
| `L4_REVENUE_PLAUSIBILITY` | `rebab_company` | `2026-12-31` | Holding coté BVC quasi-inactif sans activité industrielle directe : CA FY2025 de 0,03 MDH vérifié. | [source](https://www.casablanca-bourse.com/live-market/actions) |

---

## 5. Sorties verbatim de la triple validation

### `python scripts/validate_data.py`
```text
=== VALIDATION MOROCCO-CEO-STUDY ===
companies.csv   : 252 lignes (panel 2000-2026 : 146, échantillon N-1 : 25)
individuals.csv : 592 dirigeants uniques
mandates.csv    : 652 mandats (226 CEO courants 2026 + 267 CEO historiques 2000-2025 + 158 COMEX_N1 courants)
signals.jsonl   : 191 signaux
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

### `python scripts/run_invariants.py`
```text
=== SUITE D'INVARIANTS MULTI-GRANULARITÉS (MOROCCO-CEO-STUDY) ===
  Niveau 1 : PASS | HARD= 0 | SOFT_ACK=10 | SOFT_UNACK= 0
  Niveau 2 : PASS | HARD= 0 | SOFT_ACK= 0 | SOFT_UNACK= 0
  Niveau 3 : PASS | HARD= 0 | SOFT_ACK=17 | SOFT_UNACK= 0
  Niveau 4 : PASS | HARD= 0 | SOFT_ACK= 2 | SOFT_UNACK= 0
  Niveau 5 : PASS | HARD= 0 | SOFT_ACK= 0 | SOFT_UNACK= 0

STATUT INVARIANTS : OK (0 HARD, 0 SOFT non acquitté)
```

### `pytest -v tests/test_data_invariants.py`
```text
============================= test session starts =============================
platform win32 -- Python 3.11.5, pytest-8.3.5, pluggy-1.6.0 -- C:\Users\ab\AppData\Local\Programs\Python\Python311\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\ab\Desktop\CEOs of Morocco
plugins: anyio-3.7.1, dash-4.1.0, asyncio-0.21.1, base-url-2.1.0, cov-4.1.0, mock-3.11.1, playwright-0.7.2
asyncio: mode=Mode.STRICT
collecting ... collected 6 items

morocco-ceo-study/tests/test_data_invariants.py::test_level1_individuals PASSED [ 16%]
morocco-ceo-study/tests/test_data_invariants.py::test_level2_mandates PASSED [ 33%]
morocco-ceo-study/tests/test_data_invariants.py::test_level3_inter_tables PASSED [ 50%]
morocco-ceo-study/tests/test_data_invariants.py::test_level4_companies_macro PASSED [ 66%]
morocco-ceo-study/tests/test_data_invariants.py::test_level5_analytical_tables PASSED [ 83%]
morocco-ceo-study/tests/test_data_invariants.py::test_exceptions_registry_valid PASSED [100%]

============================== 6 passed in 1.30s ==============================
```

- `git ls-files data/raw/` et `git log --all --stat -- data/raw` : **vides**.
