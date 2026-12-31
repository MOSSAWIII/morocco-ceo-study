# Codebook — Morocco CEO Study

Ce document définit le schéma, le format et les valeurs autorisées de chaque fichier structuré du dépôt `morocco-ceo-study`.

## Conventions générales

- **Encodage** : UTF-8 (sans BOM), fins de ligne LF (`\n`).
- **Séparateur CSV** : virgule (`,`), guillemets standard (`"`) selon la RFC 4180.
- **Valeurs manquantes** : chaîne vide (`""`) pour les champs libres/numériques/dates, ou `unknown` pour les énumérations qui l'autorisent. Ne jamais utiliser `N/A`, `null`, `-`, `TODO` ni inventer/interpoler une donnée.
- **Booléens** : chaînes minuscules `true` ou `false`.
- **Identifiants** : slugs uniques en minuscules ASCII (`^[a-z0-9_]+$`), sans accents ni espaces.
- **Sources** : URL canonique vérifiable (AMMC, Bourse de Casablanca, Bulletin Officiel, site officiel, presse économique établie) ou référence documentaire précise. Aucune URL de redirection temporaire.

## Conformité loi 09-08 / RGPD et hygiène du dépôt public

Le dépôt GitHub `MOSSAWIII/morocco-ceo-study` est **public**. En conséquence :
- `data/raw/` est strictement ignoré par `.gitignore` et ne contient aucun fichier suivi dans Git (ni images de classements, ni PDF complets, ni dumps HTML tiers).
- Les fichiers `data/individuals.csv`, `data/mandates.csv`, `notes` et `data/signals.jsonl` respectent strictement la **loi marocaine n° 09-08** et les principes du **RGPD** :
  - **Sources exclusivement publiques et vérifiables** (rapports annuels AMMC, communiqués officiels, Bulletin Officiel, sites institutionnels, presse économique établie).
  - **Zéro donnée personnelle privée** (coordonnées, adresse, vie privée, état de santé, convictions).
  - **Zéro spéculation non sourcée** (parenté supposée, proximité politique non publique, rumeurs).
  - **Formulation strictement factuelle et neutre**.

---

## 1. `data/companies.csv`

Un enregistrement par entité économique suivie (groupe consolidant, filiale cotée/autonome liée, ou entité historique fusionnée/radiée depuis 2000).

| Colonne | Type / Format | Valeurs autorisées / Règle | Obligatoire | Description |
|---|---|---|---|---|
| `company_id` | slug (`^[a-z0-9_]+$`) | Unique | Oui | Identifiant interne stable en minuscules. |
| `company_name` | texte | Nom officiel usuel | Oui | Raison sociale ou dénomination usuelle officielle. |
| `parent_group_id` | slug ou `""` | Existe dans `company_id` (si non vide) ; sans cycle ni auto-référence | Non | `company_id` du groupe consolidant marocain si filiale suivie séparément. |
| `is_consolidated_top_level` | booléen | `true`, `false` | Oui | `true` pour les têtes de groupe actives au Maroc (évite les doubles comptes). `false` pour les filiales liées à un `parent_group_id` et les entités `merged`/`delisted`. |
| `sector` | énumération | `Banque`, `Assurance`, `Télécoms`, `Énergie & Mines`, `Industrie & Auto`, `BTP & Immobilier`, `Distribution & Agroalimentaire`, `Transport & Logistique`, `Santé`, `Tech & Services`, `Holding diversifié` | Oui | Secteur d'activité principal standardisé. |
| `ownership_regime` | énumération | `listed_private`, `eep_public`, `unlisted_family`, `foreign_subsidiary`, `mixed_state_private`, `mutual_or_cooperative` | Oui | Régime de propriété dominant en 2026 (arbitrages A1 & A4). |
| `is_joint_venture` | booléen | `true`, `false` | Oui | `true` pour les coentreprises industrielles ou commerciales (ex. 50/50) comme `holcim_maroc`, `sonasid`, `jesa`, `safi_energy_company`, `salam_gaz` (arbitrage A2). |
| `is_holding_head` | booléen | `true`, `false` | Oui | `true` pour les grands holdings têtes de groupe conservés dans l'univers CEO même sans CA consolidé public (arbitrage A3). |
| `is_public_agency` | booléen | `true`, `false` | Oui | `true` pour les agences de développement/promotion et caisses sociales (CNSS, CMR, Bouregreg, Marchica Med, AMEE, AMDL, SONARGES) ; `false` pour les EEP marchands/financiers et les SRM opérationnelles (arbitrage A5). |
| `has_autonomous_ceo` | booléen | `true`, `false` | Oui | `true` pour toute entité active disposant d'une direction générale opérationnelle propre (y compris filiales cotées autonomes) ; `false` pour les entités disparues ou purement juridiques sans dirigeant distinct (arbitrage A6). |
| `is_masi_2026` | booléen | `true`, `false` | Oui | `true` si cotée et active à la Bourse de Casablanca (indice MASI) à fin 2026. |
| `in_longitudinal_panel_2000_2026` | booléen | `true`, `false` | Oui | `true` pour toutes les sociétés MASI 2026, EEP stratégiques, ex-cotées/OPR et entités disparues depuis 2000. |
| `in_n1_control_sample` | booléen | `true`, `false` | Oui | `true` pour les 25–30 grandes sociétés cotées MASI retenues pour le groupe de contrôle COMEX/DGD (Packet 4). Implique `is_masi_2026 = true`. |
| `revenue_mad_millions` | nombre positif ou `""` | Décimal `.` > 0 | Non | Dernier CA consolidé (ou PNB / primes émises / actifs) vérifié en millions de MAD. |
| `revenue_metric_type` | énumération ou `""` | `CA`, `PNB`, `Primes`, `Cotisations`, `Actifs`, `""` | Conditionnel | Obligatoire si `revenue_mad_millions` est renseigné (`Cotisations` réservé aux caisses sociales publiques CNSS/CMR ; isolé des quartiles industriels `CA`/`PNB`/`Primes` avec `Actifs`). |
| `revenue_year` | entier ou `""` | `1995` à `2026`, `""` | Conditionnel | Exercice fiscal de la métrique publiée. Obligatoire si `revenue_mad_millions` est renseigné. |
| `governance_structure` | énumération ou `""` | `moniste_cumule`, `moniste_dissocie`, `dualiste`, `eep_conseil_admin`, `autre`, `""` | Non | Architecture de gouvernance effective au 30/12/2026. |
| `board_control_type` | énumération ou `""` | `family`, `state`, `institutional_private`, `foreign_parent`, `dispersed`, `""` | Non | Nature du contrôle exercé au conseil d'administration ou de surveillance. |
| `comex_n1_public_available` | énumération | `true`, `false`, `unknown`, `not_in_n1_sample` | Oui | Disponibilité publique nominative du COMEX/CODIR/DGD (évaluée sur le Top 30 MASI ; `not_in_n1_sample` pour les entités hors périmètre d'audit N-1). |
| `status_2026` | énumération | `active`, `merged`, `delisted` | Oui | `active` (inclut les OPR actives), `merged` (fusionnée/absorbée), `delisted` (liquidée/radiée/transférée). |
| `source_url` | URL ou réf. précise | Non vide | Oui | Source principale vérifiable. |
| `notes` | texte | Libre, factuel et neutre | Non | Ticker BVC, dates d'IPO/OPR/fusion, nuances actionnariales ou de gouvernance. |

### Détail des valeurs de `ownership_regime`
- `listed_private` : société cotée BVC sous contrôle privé marocain, familial, institutionnel privé ou flottant dispersé.
- `eep_public` : établissement public ou société à contrôle public/parapublic **> 50 %** (État, CDG, Tanger Med, Fonds Mohammed VI, etc.).
- `unlisted_family` : groupe ou entreprise non coté(e) sous contrôle familial ou entrepreneurial privé marocain.
- `foreign_subsidiary` : filiale marocaine (cotée ou non) contrôlée majoritairement par une multinationale ou un groupe étranger (inclut les JV dont l'opérateur étranger assure le contrôle majoritaire/opérationnel).
- `mixed_state_private` : participation publique ou parapublique comprise entre **20 % et 50 %** sans contrôle majoritaire unique.
- `mutual_or_cooperative` : mutuelle d'assurance, caisse privée de retraite complémentaire ou coopérative (ex. COPAG, CIMR, MAMDA, MCMA).

---

## 2. `data/individuals.csv`

Un enregistrement par dirigeant exécutif unique (une même personne dirigeant plusieurs entités de la base n'apparaît qu'une seule fois).

| Colonne | Type / Format | Valeurs autorisées | Description |
|---|---|---|---|
| `individual_id` | slug (`^[a-z0-9_]+$`) | Unique (`prenom_nom`, ASCII sans accents) | Identifiant unique de la personne. |
| `full_name` | texte | Nom usuel officiel | Prénom et nom du dirigeant. |
| `gender` | énumération | `M`, `F`, `unknown` | Genre tel que publié dans les sources officielles. |
| `birth_year` | entier ou `""` | `1920`–`2005` ou `""` | Année de naissance uniquement si sourcée publiquement. |
| `nationality` | texte | Code ISO-2 (ou codes séparés par `;` si binationalité sourcée) ou `unknown` | Nationalité(s) publiquement documentée(s). |
| `primary_degree_level` | texte | ex. `bac_plus_5`, `ingenieur`, `master`, `doctorat`, `mba`, `licence`, `bac_plus_4`, `bac_plus_3`, `self_taught`, `unknown` | Niveau du diplôme principal de formation initiale. |
| `primary_school_name` | texte | Nom normalisé ou `""` | Établissement principal de formation initiale. |
| `primary_school_category` | énumération | `fr_grande_ecole_ing`, `fr_grande_ecole_com`, `fr_university`, `ma_grande_ecole_ing`, `ma_grande_ecole_com`, `ma_university`, `intl_north_america`, `intl_europe_other`, `other_or_self_taught`, `unknown` | Catégorie standardisée d'établissement supérieur principal. |
| `primary_study_country` | code ISO-2 ou `unknown` | `MA`, `FR`, `US`, `CA`, `GB`, `CH`, `ES`, `DE`, etc., ou `unknown` | Pays de la formation supérieure principale. |
| `graduation_year` | entier ou `""` | `1935`–`2026` ou `""` | Année d'obtention du diplôme **principal** (`primary_school_name`) uniquement si sourcée publiquement (jamais un MBA tardif, jamais estimée ni renseignée pour `Autodidacte` ; écart `18–45` ans vérifié si `birth_year` est connu). |
| `secondary_degree_or_mba` | texte | Libre ou `""` | MBA, Executive Education, second diplôme ou doctorat complémentaire sourcé. |
| `high_school_type` | énumération | `mission_fr`, `public_ma`, `private_ma`, `foreign`, `unknown` | Type de lycée (uniquement si sourcé publiquement). |
| `public_sector_stint` | trivalent | `true`, `false`, `unknown` | Passage documenté dans la haute fonction publique, un cabinet ministériel ou un EEP. |
| `consulting_or_ib_stint` | trivalent | `true`, `false`, `unknown` | Passage **pré-mandat** documenté en conseil en stratégie/management (MBB, Tier-2, Valyans, etc.), audit international Tier-1 / Big 4 (PwC, EY, Deloitte, KPMG, Arthur Andersen, Mazars, Grant Thornton, BDO) ou banque d'affaires / M&A / CIB. Exclut banque commerciale, DFI/fonds souverains, PE/VC pur, CFO interne, SSII/IT, RH, conseil niche eau/gouvernance et CPA locaux (`D-42`). |
| `international_career` | trivalent | `true`, `false`, `unknown` | Expérience **professionnelle** significative documentée hors du Maroc (les études supérieures à l'étranger seules ne suffisent pas, `D-42`). |
| `dominant_function_pre_ceo` | énumération | `finance_audit`, `operations_engineering`, `commercial_marketing`, `strategy_consulting`, `general_management`, `public_administration`, `legal_hr`, `entrepreneur_founder`, `unknown` | Filière fonctionnelle dominante avant l'accès au poste de numéro 1. |
| `prior_key_employers` | texte | Liste séparée par `;` (normalisée) ou `""` | Principaux employeurs **antérieurs** documentés (incubateurs). Ne jamais y faire figurer l'employeur courant 2026 ni le dernier mandat historique (contrôle bloquant `[EMPLOYEUR_COURANT_DANS_PRIOR]` dans `scripts/validate_data.py`). |
| `data_completeness_score` | décimal `0.00`–`1.00` | Calculé automatiquement sur **12 critères** (`D-52`) | Score de complétude recalibré au Packet 5M : 10 champs individuels (`gender`, `birth_year`, `graduation_year`, `primary_school_name`, `primary_school_category`, `primary_study_country`, `dominant_function_pre_ceo`, `public_sector_stint`, `consulting_or_ib_stint`, `international_career`) + 2 champs du mandat principal (`start_date` renseigné, `accession_mode` ≠ `unknown`). |
| `source_urls` | texte | URL(s) canonique(s) séparées par `;` | Sources publiques vérifiables de la notice biographique (non vide). |
| `notes` | texte | Factuel et neutre | Précisions utiles ou lacunes documentées. Le marqueur `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` signale une fiche fouillée sérieusement (protocole `/allint` public) sans trace publique fiable d'établissement de formation initiale. |

---

## 3. `data/mandates.csv`

Un enregistrement par couple `(company_id, individual_id, rôle/période)`. Couvre les mandats `CEO` courants 2026 (Packet 2), les mandats `CEO` historiques 2000–2025 du panel longitudinal (Packet 3) et les membres `COMEX_N1` courants du Top 25 MASI (Packet 4).

| Colonne | Type / Format | Valeurs autorisées | Description |
|---|---|---|---|
| `mandate_id` | slug (`^[a-z0-9_]+$`) | Unique (ex. `attijariwafa_bank_mohamed_el_kettani_ceo`) | Identifiant unique du mandat. |
| `company_id` | slug | Présent dans `data/companies.csv` | Entreprise dirigée. |
| `individual_id` | slug | Présent dans `data/individuals.csv` | Dirigeant titulaire. |
| `role_type` | énumération | `CEO` (Packet 2) ; `COMEX_N1` réservé au Packet 4 | Catégorie de fonction exécutive. |
| `exact_title` | texte | Intitulé exact officiel | ex. `Président-Directeur Général`, `Directeur Général`, `Président du Directoire`. |
| `start_date` | date partielle ou `""` | `YYYY-MM-DD`, `YYYY-MM`, `YYYY`, ou `""` | Date de prise de poste selon la précision vérifiée (ne jamais inventer jour/mois). |
| `end_date` | date partielle ou `""` | Vide si `is_current_2026 = true` | Date de fin de mandat (réservé à l'historique Packet 3). |
| `is_current_2026` | booléen | `true`, `false` | `true` pour le titulaire effectif au 30 décembre 2026. |
| `accession_mode` | énumération | `founder`, `family_heir`, `internal_promotion`, `external_private_hire`, `state_appointment`, `foreign_parent_transfer`, `unknown` | Mode d'accession au poste de numéro 1. |
| `regime_at_mandate_start` | énumération | Mêmes 6 valeurs que `companies.ownership_regime` | Régime de propriété **à la date de début du mandat** (`start_date`), afin de neutraliser les biais de projection rétroactive lors de privatisations, IPO, M&A ou changements de contrôle 2000–2026 (`D-46`). |
| `source_url` | URL ou réf. précise | Non vide | Source officielle vérifiant la nomination et le mandat en cours. |
| `notes` | texte | Factuel et neutre | Transition annoncée début 2027, intérim, co-DG, cumul, etc. |

---

## 4. `data/signals.jsonl`

Un objet JSON valide par ligne consignant les signaux faibles, mutations structurelles et cas limites observés sur le terrain. Clés obligatoires : `date` (`YYYY-MM-DD`), `entity_id`, `signal_type`, `detail`, `source`.

Depuis le Packet 5M (`D-52`), `signal_type` est verrouillé sur une **taxonomie fermée de 12 types canoniques** : `leadership_transition`, `governance_change`, `ownership_ma_change`, `revolving_door`, `n1_pipeline_event`, `board_interlock`, `institutional_role`, `short_interim_excluded`, `data_quality_fix`, `data_gap_opacity`, `methodology_note`, `sector_macro_trend`.

---

## 5. Limites structurelles assumées (variables partiellement observables au Maroc)

Certaines caractéristiques individuelles sont **structurellement sous-déclarées** dans les sources publiques marocaines (rapports AMMC, presse économique, communiqués officiels) ; leur faible couverture reflète des normes de divulgation publique homogènes, et non un défaut de collecte (`D-47`) :

- **`high_school_type` (~`7 %` renseigné)** : le lycée d'origine n'est presque jamais publié dans les documents de référence AMMC ni dans les biographies officielles (hors quelques profils très médiatisés de grandes familles ou de ministres). Variable conservée à titre indicatif uniquement, exclue des régressions multivariées.
- **Binationalité (`nationality`, ex. `FR;MA`)** : les documents réglementaires marocains mentionnent généralement la seule nationalité marocaine ; les binationalités sont donc systématiquement sous-déclarées dans la presse et les fiches AMMC.
- **`secondary_degree_or_mba`** : champ complémentaire non exhaustif (MBA, Executive Education, doctorat tardif, second diplôme cité publiquement). L'absence d'entrée ne prouve pas l'absence de diplôme complémentaire ; seuls les diplômes **initiaux** (`primary_school_name`, `graduation_year`) sont utilisés comme variables de contrôle générationnel et de sélection scolaire.

---

## 6. `data/board_seats.csv` (Task Packet 5J — Conseils du Top 25 MASI)

Un enregistrement par couple unique `(company_id, director_id)`. Couvre les conseils d'administration (`conseil_administration`) et conseils de surveillance (`conseil_surveillance`) des 25 sociétés de l'échantillon contrôle MASI (`D-48`).

| Colonne | Valeurs / Format | Description |
|---|---|---|
| `seat_id` | slug unique | `<company_id>__<director_id>` |
| `company_id` | FK `companies.csv` | Entreprise du Top 25 MASI |
| `director_id` | slug normalisé | Identifiant dédupliqué de l'administrateur (y compris hors `individuals.csv`) |
| `director_name` | texte | Nom officiel de la personne physique (ou entité si aucun représentant permanent publié) |
| `individual_id` | FK `individuals.csv` ou `""` | Renseigné lorsque l'administrateur figure dans `individuals.csv` (sans homonymie) |
| `seat_role` | énumération | `chair_exec`, `chair_non_exec`, `vice_chair`, `director`, `permanent_rep`, `independent_director`, `state_rep` |
| `representing_entity` | texte canonisé ou `""` | Holding / institutionnel représenté (`Al Mada`, `CDG`, `Holmarcom`, `CIMR`, `MAMDA-MCMA`, etc.) |
| `is_independent`, `is_female` | trivalent | `true`, `false`, `unknown` |
| `board_type` | énumération | `conseil_administration`, `conseil_surveillance` |
| `reference_year` | entier | Millésime de référence (`2024`–`2026`) |
| `source_url` | URL profonde stricte | Source publique Grade A/B (AMMC / RFA / gouvernance officielle) |

---

## 7. `data/institutional_roles.csv` (Task Packet 5J — Capital institutionnel)

Passages institutionnels publics vérifiés Grade A/B sur le périmètre actif `CEO MASI` + `CEO EEP` + `COMEX_N1` (`D-48`).

| Colonne | Valeurs / Format | Description |
|---|---|---|
| `inst_role_id` | slug unique | Identifiant unique du mandat institutionnel |
| `individual_id` | FK `individuals.csv` | Dirigeant concerné |
| `institution_category` | énumération | `cgem_patronat`, `government_minister`, `ministerial_cabinet`, `royal_commission_csmd`, `regulator_central_bank` |
| `institution_name` | texte | Institution (`CGEM`, `GPBM`, `FMA`, `CSMD`, `CESE`, `Bank Al-Maghrib`, ministère, etc.) |
| `role_title` | texte | Fonction exacte vérifiée |
| `start_year`, `end_year` | entier ou `""` | Années connues publiquement |
| `is_current_2026` | booléen | `true` / `false` |
| `timing_vs_ceo` | énumération | `pre_ceo`, `same_year`, `post_ceo`, `n1_only`, `unknown` (calculé automatiquement : `start_year` vs première année `CEO` connue dans `mandates.csv`, `D-52`) |
| `source_url` | URL profonde stricte | Source publique Grade A/B |
