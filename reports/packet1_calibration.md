# Rapport de calibration — Task Packet 1 (`morocco-ceo-study`)

**Date de référence :** 30 décembre 2026  
**Sources primaires archivées dans `data/raw/` :**
- Bourse de Casablanca — Tableau live des actions (`2026-12-30_masi_casablanca_bourse.csv` / `.json`, **84 lignes**, réconciliées à **100 %** : 81 actives + 3 suspendues longue durée `SAM`, `DLM`, `DIS`).
- *Économie & Entreprises* — *Les 500 Global 2026* (`2026-12-30_les500_top100.jpg`, Top 100 publié en octobre 2026).
- Kerix / OMPIC — *Maroc1000* par ordre de chiffre d'affaires (`2026-12-30_maroc1000_extract.csv`, **300 premières entités sociales**, comptes 2023).
- Ministère de l'Économie et des Finances / DEPP & Constitution 2011 (art. 49) / Loi organique n° 02-12 (Annexe 1) — EEP stratégiques.
- AMMC et sites investisseurs officiels — états financiers consolidés 2025 et gouvernance (Top 30 MASI).

---

## 1. Synthèse de l'univers construit (`data/companies.csv`)

| Indicateur | Nombre | Commentaire |
|---|---:|---|
| **Total de lignes dans `data/companies.csv`** | **255** | 0 erreur, 0 avertissement (`scripts/validate_data.py`) |
| Entités consolidées actives (`is_consolidated_top_level = true`) | **195** | Têtes de groupe / entreprises autonomes sans double compte |
| Filiales actives liées (`parent_group_id` renseigné) | **40** | Grandes filiales cotées MASI ou opérationnelles suivies séparément |
| Entités historiques (`merged` / `delisted`) | **20** | Panel longitudinal 2000–2026 (fusions, OPR/transferts, liquidations) |
| Sociétés actives cotées MASI (`is_masi_2026 = true`) | **81** | 84 lignes BVC moins 3 suspendues longue durée (`SAM`, `DLM`, `DIS`) |
| Panel longitudinal 2000–2026 (`in_longitudinal_panel_2000_2026 = true`) | **146** | Toutes MASI 2026 + EEP stratégiques + ex-cotées/OPR + 20 disparues |
| Candidates évaluées N-1 (Top 30 MASI par capitalisation) | **30** | Test empirique COMEX/DGD/Directoire nominatif |
| Groupe de contrôle N-1 retenu (`in_n1_control_sample = true`) | **25** | **83,3 %** de disponibilité nominative publique vérifiée |
| Signaux faibles terrain (`data/signals.jsonl`) | **14** | Transitions actionnariales, réformes, anomalies et risques de double compte |

> Note : `data/individuals.csv` et `data/mandates.csv` sont initialisés avec leurs en-têtes uniquement (0 ligne), conformément au critère de fin du Task Packet 1.

---

## 2. Répartition de l'univers par `ownership_regime` et par `sector`

### 2.1 Par régime de propriété (`ownership_regime`)

| `ownership_regime` | Consolidées actives (`top_level`) | Dont CA/PNB/Primes/Actifs renseigné | Filiales actives liées | Historiques (`merged`/`delisted`) | Total lignes | Dont MASI 2026 |
|---|---:|---:|---:|---:|---:|---:|
| `listed_private` | 46 | 23 (50,0 %) | 19 | 10 | 75 | 65 |
| `eep_public` | 34 | 17 (50,0 %) | 5 | 4 | 43 | 0 |
| `unlisted_family` | 56 | 37 (66,1 %) | 11 | 0 | 67 | 0 |
| `foreign_subsidiary` | 53 | 48 (90,6 %) | 2 | 5 | 60 | 10 |
| `mixed_state_private` | 6 | 5 (83,3 %) | 3 | 1 | 10 | 6 |
| **Total** | **195** | **130 (66,7 %)** | **40** | **20** | **255** | **81** |

*Lecture :* la majorité des données manquantes sur `listed_private` (23/46) correspond aux **petites capitalisations MASI** (< 1 Md MAD de capitalisation) absentes du Top 160 OMPIC/Maroc1000. Sur `unlisted_family`, les 19 manquants correspondent principalement aux **grands holdings familiaux consolidants non cotés** qui ne publient pas de CA consolidé officiel (Al Mada, Akwa Group, Holmarcom, O Capital Group, Saham Group, Sanam Holding, Anouar Invest, Zalar, Safari, Best Financière, etc.) ainsi qu'aux coopératives/groupes familiaux privés sans comptes consolidés publiés. Sur `eep_public`, les 17 manquants regroupent les fonds souverains sans CA commercial (Fonds Mohammed VI, Ithmar Capital), les caisses sociales (CNSS, CMR), les agences d'aménagement/promotion (AMEE, AMDL, Bouregreg, Marchica Med, SONARGES), Barid Al-Maghrib (non consolidé public) et les 7 nouvelles SRM créées en 2024–2025.

### 2.2 Tableau croisé — Entités consolidées actives (`top_level = 195`) : `sector` × `ownership_regime`

| Secteur | `listed_private` | `eep_public` | `unlisted_family` | `foreign_subsidiary` | `mixed_state_private` | Consolidées (`top_level`) | Total (incl. filiales & hist.) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Distribution & Agroalimentaire | 8 | 0 | 19 | 15 | 0 | **42** | 52 |
| Énergie & Mines | 2 | 12 | 7 | 6 | 2 | **29** | 41 |
| Industrie & Auto | 3 | 0 | 8 | 17 | 0 | **28** | 31 |
| BTP & Immobilier | 13 | 3 | 5 | 6 | 1 | **28** | 31 |
| Tech & Services | 9 | 3 | 2 | 2 | 0 | **16** | 17 |
| Holding diversifié | 2 | 3 | 10 | 0 | 0 | **15** | 17 |
| Transport & Logistique | 0 | 8 | 0 | 2 | 1 | **11** | 13 |
| Assurance | 2 | 2 | 3 | 3 | 0 | **10** | 18 |
| Santé | 6 | 0 | 2 | 1 | 0 | **9** | 9 |
| Banque | 1 | 2 | 0 | 0 | 1 | **4** | 21 |
| Télécoms | 0 | 1 | 0 | 1 | 1 | **3** | 5 |
| **Total** | **46** | **34** | **56** | **53** | **6** | **195** | **255** |

*Point structurel remarquable :* le secteur **Banque** compte 21 lignes au total mais seulement **4 entités consolidées `top_level`** (BCP, Crédit Agricole du Maroc, CFG Bank, Tamwilcom), car les grandes banques commerciales sont presque toutes adossées à un grand holding marocain (`attijariwafa_bank` → `al_mada`, `bank_of_africa` → `o_capital_group`, `credit_du_maroc` & `bmci` → `holmarcom`, `saham_bank` → `saham_group`, `cih_bank` → `cdg_group`, `al_barid_bank` → `barid_al_maghrib`).

---

## 3. Distribution des chiffres d'affaires et calibration Top 150 vs Top 200

### 3.1 Distribution des métriques de flux (`CA`, `PNB`, `Primes`) sur les entités consolidées actives (`n = 128` hors `Actifs` CDG/CIMR)

- **Répartition par année fiscale** (130 entités avec métrique financière, dont 2 en `Actifs`) : `2025` = **53**, `2024` = **4**, `2023` = **73** (majoritairement issues des liasses OMPIC/Maroc1000).
- **Répartition par type de métrique** : `CA` = **119**, `PNB` = **5**, `Primes` = **4**, `Actifs` = **2** (`cdg_group`, `cimr`).
- **Quantiles (M MAD, hors `Actifs`)** :
  - Min : **482,00** (`onhym`, EEP stratégique)
  - P10 : **1 438,48**
  - P25 : **1 760,00**
  - Médiane : **3 299,55**
  - P75 : **6 190,00**
  - P90 : **10 630,00**
  - Max : **113 940,00** (`ocp_group`)

| Tranche de taille (M MAD, flux) | Nombre d'entités consolidées actives |
|---|---:|
| ≥ 10 000 M MAD (≥ 10 Md) | 17 |
| 5 000 – 9 999 M MAD | 30 |
| 3 000 – 4 999 M MAD | 22 |
| 1 500 – 2 999 M MAD | 45 |
| 500 – 1 499 M MAD | 13 |
| < 500 M MAD | 1 |

**Top 10 des entités consolidées actives (flux)** : OCP Group (113 940 M, CA 2025), Groupe Renault Maroc (59 250 M, CA 2025), ONEE (41 500 M, CA 2025), Maroc Telecom (36 700 M, CA 2025), BCP (27 000 M, PNB 2025), Royal Air Maroc (21 530 M, CA 2025), Vivo Energy Maroc (20 230,14 M, CA 2023), Stellantis Maroc (18 606,83 M, CA 2023), SGTM (15 200 M, CA 2025), TotalEnergies Marketing Maroc (15 126 M, CA 2025).

### 3.2 Courbe de décroissance OMPIC/Maroc1000 et cassure naturelle Top 150 vs Top 200

| Rang social OMPIC (`maroc1000_extract.csv`) | CA social 2023 (M MAD) | Exemple à la frontière |
|---:|---:|---|
| 50 | 4 829,91 | Jlec 5&6 *(filiale de Taqa Morocco)* |
| 100 | 2 695,48 | Jet Contractors |
| 125 | 1 881,05 | Toyota du Maroc |
| **150** | **1 534,97** | **Cooper Pharma** |
| 175 | 1 288,10 | LG Electronics |
| **200** | **1 142,90** | **Copralim** |
| 250 | 949,62 | T2S |
| 300 | 841,58 | OCP Green Water *(filiale d'OCP)* |

### 3.3 Recommandation méthodologique sur le seuil

La cassure empirique est très nette **autour de 1,5 Md MAD de chiffre d'affaires consolidé (soit ~120 à 150 groupes consolidés réels + l'intégralité du MASI et des EEP stratégiques)** :
1. **L'illusion du « Top 200 social » :** sur les 200 premières lignes de Maroc1000 (OMPIC), une part importante est constituée d'entités juridiques filiales déjà consolidées par les mêmes groupes (OCP, Renault, Label'Vie, Taqa, Leoni, Coficab, Yazaki, Aptiv, Safran, JESA, etc.) et d'erreurs de dépôt (ex. *Radiologie La Wilaya* rang 26 à 7,66 Md MAD). Une fois dédupliquées, les 200 premières entités sociales tombent mécaniquement à **~135–155 vrais groupes consolidés**.
2. **Dégradation rapide de la visibilité des dirigeants entre 1,1 et 1,5 Md MAD :** au-dessous de ~1,5 Md MAD de CA (rangs 150–200 de Maroc1000), on trouve principalement des PME/ETI industrielles de distribution, de sous-traitance automobile monosite ou des sociétés importatrices non cotées dont l'identité et la biographie du numéro 1 deviennent très coûteuses à documenter de manière homogène.
3. **Seuil recommandé pour le Task Packet 2 :**
   - **Noyau principal analytique** : **toutes les 81 sociétés actives MASI 2026** + **tous les EEP stratégiques retenus** + **les entreprises non cotées / filiales étrangères d'un CA ≥ 1,5 Md MAD (ou figurant dans le Top 100 *Les 500 Global 2026*)** → soit un cœur d'environ **150 à 165 dirigeants exécutifs consolidables et documentables proprement**, complété des filiales cotées autonomes (20+ CEO propres de banques, assurances, mines).

---

## 4. Cas ambigus à arbitrer avant le Task Packet 2

| # | Catégorie | Entités concernées | Codage provisoire actuel | Options d'arbitrage pour le Packet 2 |
|---|---|---|---|---|
| **A1** | **Holdings mixtes État / privé ou étranger** | `maroc_telecom` (e& 53 %, État 22 %), `marsa_maroc` (Tanger Med / État / ANGSPE / flottant), `bcp` (BPR mutualistes / État / institutionnels), `cih_bank` (CDG), `ctm` (CDG), `jesa` (OCP/Worley 50/50), `safi_energy_company` (Nareva/Engie/Mitsui), `salam_gaz` (JV Afriquia/Vivo/Total/Petrom) | `mixed_state_private` (sauf `cih_bank` et `ctm` en `mixed_state_private` avec `parent=cdg_group`) | Confirmer si le critère `mixed_state_private` s'applique à toute participation publique/parapublique ≥ 20 % ou uniquement en l'absence d'actionnaire majoritaire unique (auquel cas `maroc_telecom` passerait en `foreign_subsidiary` et `cih_bank` en `eep_public`). |
| **A2** | **Joint-ventures industrielles 50/50 (Al Mada / étranger)** | `holcim_maroc` (Holcim / Al Mada), `sonasid` (ArcelorMittal / Al Mada) | `foreign_subsidiary` (`board_control_type = foreign_parent`) | Confirmer le rattachement à `foreign_subsidiary` ou créer une règle explicite de codage des coentreprises 50/50 dans le codebook (notamment pour analyser l'origine du CEO : expatrié vs cadre marocain nommé par l'actionnaire local). |
| **A3** | **Groupes familiaux non cotés sans CA consolidé public** | `al_mada`, `akwa_group`, `holmarcom`, `o_capital_group`, `ynna_holding`, `saham_group`, `sanam_holding`, `anouar_invest`, `zalar_holding`, `safari_group`, `best_financiere`, `azura_group`, `richbond_group`, `koutoubia_holding`, `ingelec`, `palmeraie_group` | `is_consolidated_top_level = true`, `revenue_mad_millions = ""` | Valider qu'on conserve les **holdings têtes de groupe** dans l'analyse de sélection des CEO (ou uniquement leurs filiales opérationnelles lorsqu'on contrôle par la taille de CA). |
| **A4** | **Coopératives, mutuelles et caisses de retraite privées** | `copag` (coopérative), `cimr` (retraite complémentaire privée), `mutuelle_taamine_chaabi` (MAMDA), `mcma` | `unlisted_family` (avec statut réel en `notes`) | Décider de conserver ce regroupement provisoire ou d'ajouter une modalité `mutual_or_cooperative` au codebook avant le Task Packet 2. |
| **A5** | **Frontière EEP stratégiques Art. 49** | Caisses sociales (`cnss`, `cmr`), agences d'aménagement (`agence_bouregreg`, `marchica_med`), agences techniques (`amee`, `amdl`), sport (`sonarges`), et **7 SRM régionales** (`srm_*`, Loi 83-21) | Inclus en `eep_public` (hors régulateurs purs BAM, AMMC, ACAPS, ANRT, universités, CHU) | Décider si l'on restreint le cœur EEP aux seuls **opérateurs marchands/financiers** (en écartant `cnss`, `cmr`, `amee`, `amdl`, `agence_bouregreg`, `marchica_med`) et si l'on ajoute les 5 SRM restantes dès qu'elles seront toutes documentées. |
| **A6** | **Filiales cotées autonomes / chaînes à 2 niveaux** | Ex. `wafa_assurance` → `attijariwafa_bank` → `al_mada` ; `smi` → `managem` → `al_mada` ; `jet_energy` → `jet_contractors` ; `eqdom` → `saham_group` ; `bmci` → `holmarcom` (OPA en cours depuis déc. 2026) | Conservées en lignes liées (`is_consolidated_top_level = false`) | Valider que le Task Packet 2 collecte bien le dirigeant exécutif de chaque filiale cotée autonome **et** que l'échantillon statistique principal neutralise l'effet « groupe » (clustering par `parent_group_id` ou sous-échantillon `top_level`). |
| **A7** | **Radiées par OPR mais actives vs disparues** | `centrale_danone` (OPR 2022), `nexans_maroc` (OPR 2021), `timar` (OPR 2024) | `status_2026 = active`, `is_masi_2026 = false`, `in_longitudinal_panel_2000_2026 = true` | Valider cette distinction vs `lydec` (OPR 2022 puis absorbée/transférée à `srm_casablanca_settat` en oct. 2024 → `delisted`). |

---

## 5. Test empirique de faisabilité du groupe de contrôle N-1 (Top 30 MASI)

Sur les **30 plus grandes sociétés actives du MASI** par capitalisation boursière au 30 décembre 2026 :
- **Disponibilité nominative publique confirmée (`comex_n1_public_available = true`) : 25 / 30 (83,3 %)** → **pleinement suffisant** pour constituer un groupe de contrôle N-1 robuste de 25 grandes sociétés cotées !
- **Non disponible nominativement (`comex_n1_public_available = false`) : 5 / 30 (16,7 %)**.
- **Inconnu (`unknown`) : 0 / 30**.

### 5.1 Taux de publication nominative par régime et par gouvernance (Top 30 MASI)

| Dimension | Catégorie | Disponibles / Évaluées | Taux |
|---|---|---:|---:|
| `ownership_regime` | `mixed_state_private` | 4 / 4 | **100,0 %** |
| `ownership_regime` | `foreign_subsidiary` | 6 / 7 | **85,7 %** |
| `ownership_regime` | `listed_private` | 15 / 19 | **78,9 %** |
| `governance_structure` | `dualiste` | 3 / 3 | **100,0 %** |
| `governance_structure` | `moniste_cumule` | 12 / 14 | **85,7 %** |
| `governance_structure` | `moniste_dissocie` | 10 / 13 | **76,9 %** |

### 5.2 Détail nominatif des 30 grandes sociétés MASI évaluées

| Rang Cap. | Ticker | Société | Régime | Gouvernance | `comex_n1_public_available` | Retenue N-1 | Format publié / Motif |
|---:|---|---|---|---|---|---|---|
| 1 | `ATW` | Attijariwafa bank | `listed_private` | `moniste_cumule` | `true` | Oui | PDG + 5 DGD + DGA au COMEX (RFA AMMC) |
| 2 | `MNG` | Managem | `listed_private` | `moniste_cumule` | `true` | Oui | COMEX nominatif (RFA AMMC / site officiel) |
| 3 | `IAM` | Maroc Telecom | `mixed_state_private` | `moniste_dissocie` | `true` | Oui | COMEX 6 membres nominatifs (AMMC, post-réforme juin 2025) |
| 4 | `MSA` | Marsa Maroc | `mixed_state_private` | `moniste_dissocie` | `true` | Oui | DG + équipe dirigeante nominative (AMMC / site) |
| 5 | `BCP` | Banque Centrale Populaire | `mixed_state_private` | `moniste_cumule` | `true` | Oui | Comité de Direction Générale nominatif (RFA AMMC) |
| 6 | `BOA` | Bank of Africa | `listed_private` | `moniste_cumule` | `true` | Oui | DGD + 3 Directeurs Généraux Exécutifs (RFA AMMC) |
| 7 | `LHM` | Holcim Maroc | `foreign_subsidiary` | `moniste_dissocie` | `true` | Oui | Comité de Direction 8 membres (site officiel) |
| 8 | `GTM` | SGTM | `listed_private` | `moniste_cumule` | `true` | Oui | PDG + 2 DGD + DGA Finances (Note IPO AMMC nov. 2025) |
| 9 | `TQM` | Taqa Morocco | `foreign_subsidiary` | `dualiste` | `true` | Oui | Directoire 6 membres nominatifs (AMMC) |
| 10 | `TGC` | TGCC | `listed_private` | `moniste_cumule` | `true` | Oui | COMEX 7 membres nominatifs (tgcc.ma / AMMC) |
| 11 | `CMA` | Ciments du Maroc | `foreign_subsidiary` | `moniste_dissocie` | `true` | Oui | Comité de Direction 7 membres (site officiel) |
| 12 | `SAH` | Sanlam Maroc | `foreign_subsidiary` | `moniste_dissocie` | `false` | Non | DG + DGD publiés, COMEX non nominatif dans RFA |
| 13 | `WAA` | Wafa Assurance | `listed_private` | `moniste_cumule` | `true` | Oui | COMEX (PDG, DGD, 2 DGA) publié (site officiel) |
| 14 | `CSR` | Cosumar | `listed_private` | `moniste_dissocie` | `true` | Oui | Comité de Direction 12 membres (site officiel) |
| 15 | `ADH` | Addoha | `listed_private` | `moniste_cumule` | `true` | Oui | PDG + 4 DGD + DAF au COMEX (site/rapports) |
| 16 | `AKT` | Akdital | `listed_private` | `moniste_cumule` | `true` | Oui | PDG + 2 DGD + CFO + SG + pôles (AMMC) |
| 17 | `GAZ` | Afriquia Gaz | `listed_private` | `moniste_cumule` | `false` | Non | PDG + DGD + DAF uniquement, pas de COMEX publié |
| 18 | `SOT` | Sothema | `listed_private` | `moniste_cumule` | `true` | Oui | COMEX 5 membres + DG filiales (site officiel) |
| 19 | `CIH` | CIH Bank | `mixed_state_private` | `moniste_cumule` | `true` | Oui | PDG + DGD + pôles exécutifs (cihbank.ma) |
| 20 | `LBG` | Label'Vie Groupe | `listed_private` | `moniste_dissocie` | `false` | Non | DG + CFO publiés, pas de COMEX exhaustif (AMMC) |
| 21 | `CDM` | Crédit du Maroc | `listed_private` | `dualiste` | `true` | Oui | Directoire 4 membres nominatifs (AMMC) |
| 22 | `TMA` | TotalEnergies Marketing Maroc | `foreign_subsidiary` | `moniste_dissocie` | `true` | Oui | CODIR / management nominatif (site officiel) |
| 23 | `BCI` | BMCI | `listed_private` | `dualiste` | `true` | Oui | Directoire 4 membres nominatifs (bmci.ma / AMMC) |
| 24 | `LES` | Lesieur Cristal | `foreign_subsidiary` | `moniste_dissocie` | `true` | Oui | COMEX 7 membres nominatifs (site officiel) |
| 25 | `ADI` | Alliances | `listed_private` | `moniste_cumule` | `true` | Oui | COMEX 8 membres nominatifs (alliances.co.ma) |
| 26 | `SID` | Sonasid | `foreign_subsidiary` | `moniste_dissocie` | `true` | Oui | COMEX nominatif (sonasid.ma) |
| 27 | `ATL` | AtlantaSanad | `listed_private` | `moniste_cumule` | `false` | Non | Cite « 9 directeurs » au Comité DG sans publier les noms |
| 28 | `CMT` | Compagnie Minière de Touissit | `listed_private` | `moniste_dissocie` | `false` | Non | Dissociation PCA/DG déc. 2024, pas de COMEX nominatif |
| 29 | `CFG` | CFG Bank | `listed_private` | `moniste_dissocie` | `true` | Oui | COMEX nominatif (> 12 membres) sur cfgbank.com |
| 30 | `NEJ` | Auto Nejma | `listed_private` | `moniste_dissocie` | `true` | Oui | CODIR 9 membres nominatifs (autonejma.ma) |

---

## 6. Premiers signaux faibles notables (`data/signals.jsonl`)

Les **14 signaux faibles** enregistrés mettent en évidence quatre dynamiques structurantes pour la suite du working paper :

1. **Vague d'IPO historique 2024–2026 (`ipo_wave`)** : 8 introductions majeures récentes (CMGP Group déc. 2024, Cash Plus et SGTM déc. 2025, Vicenne, T2S Group juil. 2026, Jet Energy nov. 2026, Laprophan nov. 2026, Watec déc. 2026) élargissent fortement la cote MASI et la diversité sectorielle (santé, fintech, énergie solaire, eau).
2. **Marocanisation et reconcentration bancaire/audiovisuelle (`ownership_transition`)** : reprise de SGMB → Saham Bank (déc. 2024 / juin 2025) et de La Marocaine Vie par Saham Group ; acquisition de 66,74 % de BMCI par Holmarcom (30 nov. 2026, OPA en cours) ; sortie totale de Wilmar de Cosumar (nov. 2023 / déc. 2026) ; MBO d'Intelcia vis-à-vis d'Altice (fin 2025 / début 2026) ; rapprochement SNRT / Soread-2M (avril 2026).
3. **Recul du modèle dualiste sur le MASI (`governance_shift`)** : Maroc Telecom (juin 2025) et Marsa Maroc (juin 2024) ont tous deux abandonné le binôme Directoire / Conseil de surveillance au profit d'un Conseil d'administration unifié avec dissociation PCA/DG — seuls 3 des 30 plus grands émetteurs MASI (`taqa_morocco`, `credit_du_maroc`, `bmci`) demeurent en `dualiste` à fin 2026.
4. **Réforme des services publics régionaux et biais de sources (`regulatory_reform`, `double_counting_risk`, `data_anomaly`, `data_gap`)** : déploiement des Sociétés Régionales Multiservices (Loi 83-21, plan 78 Md MAD 2025–2030) remplaçant Lydec (transférée oct. 2024) et les anciennes régies/délégations ; risque massif de double comptage dans les comptes sociaux OMPIC/Maroc1000 (OCP, Renault, Label'Vie, Taqa scindés en multiples entités) ; erreur manifeste d'unité sur *Radiologie La Wilaya* (exclue) ; opacité consolidée persistante des holdings familiaux non cotés.

---

## 7. Vérification d'intégrité (`scripts/validate_data.py`)

Exécution : `python scripts/validate_data.py` → **Code retour `0` — OK (0 erreur, 0 avertissement)** :
- En-têtes conformes sur `companies.csv`, `individuals.csv`, `mandates.csv`.
- 255 `company_id` uniques au format slug strict.
- Toutes les énumérations, dates et relations `parent_group_id` / `is_consolidated_top_level` valides et sans cycle.
- 255 / 255 lignes dotées d'une source vérifiable (aucune URL de redirection ni placeholder).
- 14 / 14 lignes JSON valides et complètes dans `data/signals.jsonl`.
