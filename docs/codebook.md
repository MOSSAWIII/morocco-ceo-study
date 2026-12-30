# Codebook — Morocco CEO Study

Ce document définit le schéma, le format et les valeurs autorisées de chaque fichier structuré du dépôt `morocco-ceo-study`.

## Conventions générales

- **Encodage** : UTF-8 (sans BOM), fins de ligne LF (`\n`).
- **Séparateur CSV** : virgule (`,`), guillemets standard (`"`) selon la RFC 4180.
- **Valeurs manquantes** : chaîne vide (`""`). Ne jamais utiliser `N/A`, `null`, `-`, `TODO` ou de valeur inventée/interpolée.
- **Booléens** : chaînes minuscules `true` ou `false`.
- **Identifiants** : slugs uniques en minuscules ASCII (`^[a-z0-9_]+$`), sans accents ni espaces.
- **Sources** : URL canonique vérifiable (ex. `https://www.casablanca-bourse.com/...`, `https://www.ammc.ma/...`, `https://www.finances.gov.ma/...`, site officiel de l'entreprise) ou référence documentaire précise (ex. `Loi organique n° 02-12, Annexe 1`). Aucune URL de redirection temporaire.

---

## 1. `data/companies.csv`

Un enregistrement par entité économique suivie (groupe consolidant, filiale cotée/autonome liée, ou entité historique fusionnée/radiée depuis 2000).

| Colonne | Type / Format | Valeurs autorisées / Règle | Obligatoire | Description |
|---|---|---|---|---|
| `company_id` | slug (`^[a-z0-9_]+$`) | Unique | Oui | Identifiant interne stable en minuscules (ex. `attijariwafa_bank`, `ocp_group`). |
| `company_name` | texte | Nom officiel usuel | Oui | Raison sociale ou dénomination usuelle officielle (sans sigle ambigu non expliqué). |
| `parent_group_id` | slug ou `""` | Doit exister dans `company_id` (si non vide) ; pas de cycle ni d'auto-référence | Non | `company_id` du groupe consolidant marocain si l'entité est une filiale suivie séparément. |
| `is_consolidated_top_level` | booléen | `true`, `false` | Oui | `true` pour les têtes de groupe actives au Maroc (évite les doubles comptes holding/filiale). `false` pour les filiales liées à un `parent_group_id` présent dans le CSV et pour les entités `merged`/`delisted`. |
| `sector` | énumération | `Banque`, `Assurance`, `Télécoms`, `Énergie & Mines`, `Industrie & Auto`, `BTP & Immobilier`, `Distribution & Agroalimentaire`, `Transport & Logistique`, `Santé`, `Tech & Services`, `Holding diversifié` | Oui | Secteur d'activité principal standardisé. |
| `ownership_regime` | énumération | `listed_private`, `eep_public`, `unlisted_family`, `foreign_subsidiary`, `mixed_state_private` | Oui | Régime de propriété dominant en 2026 (ou à la date de disparition pour les entités historiques). |
| `is_masi_2026` | booléen | `true`, `false` | Oui | `true` uniquement si la société est cotée et active à la Bourse de Casablanca (indice MASI) à fin 2026. |
| `in_longitudinal_panel_2000_2026` | booléen | `true`, `false` | Oui | `true` pour toutes les sociétés MASI 2026, les EEP stratégiques retenus, et les grandes sociétés/EEP historiques disparus ou fusionnés depuis 2000. |
| `in_n1_control_sample` | booléen | `true`, `false` | Oui | `true` pour les 25 à 30 plus grandes sociétés cotées MASI retenues pour le groupe de contrôle COMEX/DGD (N-1). Implique `is_masi_2026 = true`. |
| `revenue_mad_millions` | nombre positif ou `""` | Décimal `.` (ex. `34520.5`), > 0 | Non | Dernier chiffre d'affaires consolidé (ou PNB pour banques / primes émises pour assurances) vérifié en millions de MAD. |
| `revenue_metric_type` | énumération ou `""` | `CA`, `PNB`, `Primes`, `Actifs`, `""` | Conditionnel | Obligatoire si `revenue_mad_millions` est renseigné. |
| `revenue_year` | entier ou `""` | `1995` à `2026`, `""` | Conditionnel | Exercice fiscal de la métrique publiée. Obligatoire si `revenue_mad_millions` est renseigné. |
| `governance_structure` | énumération ou `""` | `moniste_cumule`, `moniste_dissocie`, `dualiste`, `eep_conseil_admin`, `autre`, `""` | Non | Architecture de gouvernance (CA avec PDG cumulé, CA avec Président/DG dissociés, Directoire/CS, Conseil d'administration d'EEP). |
| `board_control_type` | énumération ou `""` | `family`, `state`, `institutional_private`, `foreign_parent`, `dispersed`, `""` | Non | Nature du contrôle exercé au conseil d'administration ou de surveillance. |
| `comex_n1_public_available` | énumération ou `""` | `true`, `false`, `unknown`, `""` | Non | Disponibilité publique nominative du COMEX / Comité de direction / DGD (renseigné pour les 30 grandes sociétés MASI évaluées pour le groupe de contrôle N-1). |
| `status_2026` | énumération | `active`, `merged`, `delisted` | Oui | Statut juridique/opérationnel à fin 2026. `merged` = absorbée/fusionnée ; `delisted` = radiée/liquidée ou activité cessée. |
| `source_url` | URL ou réf. précise | Non vide | Oui | Source principale vérifiable appuyant l'enregistrement (URL canonique ou texte officiel précis). |
| `notes` | texte | Libre | Non | Remarques concises : ticker BVC, date d'IPO/OPR/fusion, changement de nom, nuance actionnariale ou périmètre de CA. |

### Détail des valeurs de `ownership_regime`
- `listed_private` : société cotée à la Bourse de Casablanca sous contrôle majoritaire privé marocain, familial, institutionnel privé ou flottant dispersé (hors contrôle étranger direct majoritaire et hors contrôle étatique significatif).
- `eep_public` : établissement public ou société anonyme détenue majoritairement/exclusivement par l'État (ou bras financier souverain comme CDG / Fonds Mohammed VI).
- `unlisted_family` : groupe ou entreprise non coté(e) sous contrôle familial ou entrepreneurial privé marocain (incluant holdings royaux/privés et coopératives agricoles privées majeures, documentées en notes).
- `foreign_subsidiary` : filiale marocaine (cotée ou non) contrôlée majoritairement par une multinationale ou un groupe étranger.
- `mixed_state_private` : entité à contrôle ou actionnariat stratégique mixte État/privé (ou État/étranger), ex. sociétés cotées à participation publique structurante (Maroc Telecom, BCP, Marsa Maroc, etc.) ou coentreprises publiques-privées.

---

## 2. `data/individuals.csv` (initialisé vide — en-têtes uniquement dans ce packet)

Colonnes prévues pour le Task Packet 2 :
`individual_id,full_name,gender,birth_year,nationality,primary_degree_level,primary_school_name,primary_school_category,primary_study_country,secondary_degree_or_mba,high_school_type,public_sector_stint,consulting_or_ib_stint,international_career,dominant_function_pre_ceo,prior_key_employers,data_completeness_score,source_urls,notes`

---

## 3. `data/mandates.csv` (initialisé vide — en-têtes uniquement dans ce packet)

Colonnes prévues pour le Task Packet 2 :
`mandate_id,company_id,individual_id,role_type,exact_title,start_date,end_date,is_current_2026,accession_mode,source_url,notes`

---

## 4. `data/signals.jsonl`

Fichier JSON Lines (un objet JSON valide par ligne) consignant les signaux faibles, mutations structurelles et cas non prévus au schéma initial observés sur le terrain.

Clés obligatoires par ligne :
- `date` : date d'observation au format ISO `YYYY-MM-DD`.
- `entity_id` : `company_id` concerné ou identifiant thématique (ex. `sector_eep`, `masi_market`) lorsque le signal est transversal.
- `signal_type` : catégorie courte en snake_case (ex. `governance_shift`, `ownership_transition`, `data_gap`, `regulatory_reform`, `double_counting_risk`, `ipo_wave`, `delisting_trend`, `n1_disclosure_pattern`).
- `detail` : description factuelle et concise de l'observation.
- `source` : URL canonique ou référence documentaire précise.
