# Journal des décisions méthodologiques (`decisions_log.md`)

Ce fichier trace chaque arbitrage méthodologique, cas limite ou ajustement de règle rencontré durant la construction de la base `morocco-ceo-study`.

---

## 2026-12-30 — Initialisation du dépôt et règles structurantes (Task Packet 1)

### D-01 : Architecture des fichiers et absence de versioning artificiel
- **Décision** : Utilisation de fichiers CSV UTF-8 (séparateur virgule, fins de ligne LF) et JSONL sans suffixes de version (`v1`, `v2`, `v3`), avec suivi d'historique via Git.
- **Justification** : Transparence, auditabilité humaine directe, diff Git propre et compatibilité universelle sans dépendance propriétaire (pas de DuckDB/Parquet).

### D-02 : Règle holding vs filiale (`is_consolidated_top_level` et `parent_group_id`)
- **Décision** :
  - Les groupes consolidants au sommet au Maroc (holdings privés, EEP têtes de groupe, entités marocaines consolidées de groupes étrangers, sociétés indépendantes) reçoivent `is_consolidated_top_level = true` et `parent_group_id = ""`.
  - Les grandes filiales cotées au MASI ou filiales opérationnelles autonomes suivies séparément (dotées d'un dirigeant exécutif propre) dont le groupe consolidant marocain est présent dans `companies.csv` conservent leur propre ligne avec `parent_group_id = <id_parent>` et `is_consolidated_top_level = false`.
  - Les entités historiques (`merged`, `delisted`) reçoivent systématiquement `is_consolidated_top_level = false` afin de ne jamais gonfler les totaux actifs 2026.
- **Justification** : Éviter le double comptage du chiffre d'affaires consolidé (notamment pour les groupes Al Mada, Akwa Group, Holmarcom, O Capital Group, CDG, Ynna Holding, Saham Group, Sanam Holding, BCP) tout en préservant l'intégralité du panel des dirigeants exécutifs du MASI.

### D-03 : Périmètre des EEP stratégiques (Article 49 / Loi organique 02-12 & DEPP)
- **Décision** : Inclure dans `companies.csv` les Établissements et Entreprises Publics (EEP) à vocation économique, industrielle, financière, énergétique, infrastructurelle, logistique, audiovisuelle publique ou d'investissement (ex. OCP Group, ONEE, ONCF, RAM, ONDA, TMSA/Tanger Med, CDG, Al Omrane, ADM, MASEN, Barid Al-Maghrib, Marsa Maroc, ANP, ONHYM, Crédit Agricole du Maroc, Tamwilcom, Fonds Mohammed VI pour l'Investissement, Ithmar Capital, SNRT, SOREAD-2M, CNSS, CMR, etc.). Exclure les régulateurs/autorités administratives pures (Bank Al-Maghrib, AMMC, ACAPS, ANRT, Conseil de la Concurrence), les universités publiques, CHU et fondations culturelles/sociales non marchandes.
- **Justification** : L'étude porte sur les dirigeants exécutifs des grandes entreprises marocaines (logique productive, financière ou d'infrastructure), non sur les hauts fonctionnaires d'autorités de régulation ou d'institutions académiques. Cette frontière sera revue avec l'auteur avant le Task Packet 2 pour les caisses sociales/retraites et agences d'aménagement.

### D-04 : Traitement des groupes familiaux non cotés sans CA consolidé public
- **Décision** : Conserver les grands holdings familiaux non cotés en tant que `is_consolidated_top_level = true`, avec `revenue_mad_millions = ""` si aucun chiffre d'affaires consolidé officiel n'est publié. Ne jamais sommer artificiellement les chiffres d'affaires de filiales partielles pour fabriquer un CA consolidé fictif.
- **Justification** : Respect strict de la règle de traçabilité absolue (zéro donnée inventée ou interpolée).

### D-05 : Traitement des sociétés radiées de la cote (OPR) mais toujours actives
- **Décision** : Distinguer :
  - `status_2026 = merged` : entité juridiquement absorbée ou fusionnée dans une autre entité (ex. BCM, Wafabank, ONA, Holcim Maroc, Lafarge Ciments, Atlanta, Sanad, ONE, ONEP, ODEP).
  - `status_2026 = delisted` : entité radiée et liquidée, suspendue en liquidation judiciaire ou dont l'activité historique a été transférée/cessée (ex. Samir, SNI transformée en Al Mada, Delattre Levivier Maroc, CGI si dissoute/absorbée ou selon statut juridique vérifié).
  - `status_2026 = active` avec `is_masi_2026 = false` et `in_longitudinal_panel_2000_2026 = true` : société retirée de la cote par OPR mais poursuivant son activité opérationnelle autonome sous le même nom (ex. Centrale Danone, Nexans Maroc, Timar, etc.), avec mention explicite de la date d'OPR dans `notes`.
- **Justification** : Éviter de confondre un retrait boursier volontaire (OPR) avec une disparition économique réelle lors de l'analyse longitudinale 2000–2026. Cas listé pour arbitrage explicite dans `reports/packet1_calibration.md`.

### D-06 : Protocole d'évaluation du groupe de contrôle N-1 (Top 30 MASI)
- **Décision** : Sélectionner les 30 plus grandes sociétés cotées actives du MASI (selon capitalisation boursière / taille de revenus PNB/CA/Primes vérifiés) et tester empiriquement dans les derniers rapports financiers annuels publics (RFA 2024/2025, AMMC, sites investisseurs officiels) la publication nominative de la composition du COMEX / Comité de direction / Directoire / DGD. Renseigner `comex_n1_public_available` (`true`, `false`, `unknown`) et ne marquer `in_n1_control_sample = true` que pour les sociétés effectivement retenues dans le groupe de contrôle (25 à 30 valeurs).
- **Justification** : Valider la faisabilité empirique d'un échantillon témoin N-1 avant d'engager la collecte biographique massive du Task Packet 2.

---

## 2026-12-30 — Arbitrages empiriques rencontrés durant la collecte terrain

### D-07 : Reclassement des transitions actionnariales 2023–2026
- **Décision** :
  - `bmci` : rattachée à `parent_group_id = holmarcom` (`ownership_regime = listed_private`), car Holmarcom Finance Company a acquis 66,74 % du capital auprès de BNP Paribas le 30/11/2026 (cotation suspendue depuis le 04/12/2026 pour OPA obligatoire). L'historique `foreign_subsidiary` pré-décembre 2026 est documenté dans `notes` et `signals.jsonl`.
  - `saham_bank` (ex-SGMB) et `la_marocaine_vie` : rattachées à `saham_group` (`unlisted_family`) suite à la finalisation de la cession par Société Générale en décembre 2024 et au rebranding en juin 2025.
  - `cosumar` : codée `listed_private` (`board_control_type = institutional_private`), sans parent, suite au désengagement de Wilmar (30/11/2023 et cession finale Wilmaco le 25/12/2026) au profit d'investisseurs institutionnels marocains (MAMDA/MCMA, CIMR, RCAR) et Sucden.
  - `soread_2m` : rattachée à `snrt` suite à la prise de contrôle majoritaire de la SNRT en avril 2026 (pôle audiovisuel public).
- **Justification** : Refléter l'état exact du contrôle capitalistique à la date de clôture de référence (fin décembre 2026) tout en conservant la trace des transitions pour l'analyse longitudinale du Task Packet 2.

### D-08 : Prise en compte des bascules de gouvernance `dualiste` → `moniste_dissocie`
- **Décision** : Coder `governance_structure` selon l'état en vigueur à fin 2026 (`moniste_dissocie` pour `maroc_telecom` depuis juin 2025 et pour `marsa_maroc` depuis juin 2024) tout en documentant explicitement la date de bascule dans `notes` et `data/signals.jsonl`.
- **Justification** : L'étude des mandats historiques (2000–2026) dans le Task Packet 2 distinguera `role_type` et `exact_title` par mandat, évitant toute perte d'information historique.

### D-09 : Intégration des SRM (Loi 83-21) et filtrage des anomalies OMPIC/Maroc1000
- **Décision** :
  - Intégrer les 7 principales Sociétés Régionales Multiservices (SRM) opérationnelles identifiées dans le cadre de la loi n° 83-21 (`eep_public`), et marquer `lydec` en `status_2026 = delisted` (radiée le 30/12/2022, 100 % transférée à SRM Casablanca-Settat le 01/10/2024).
  - Exclure `Radiologie La Wilaya` (rang 26 Maroc1000 OMPIC 2023 avec 7 663,36 M MAD de CA) après contrôle de plausibilité, en consignant l'anomalie dans `data/signals.jsonl`.
  - Dédupliquer systématiquement les entités sociales d'un même groupe dans Maroc1000 (ex. OCP Nutricrops / OCP S.A. / JFC I–V, Renault Tanger / SOMACA / Renault Commerce, Label'Vie / Maxi LV / Hypermarché LV, Taqa / JLEC 5&6).
- **Justification** : Prévenir la pollution statistique par double comptage ou erreur d'unité dans les liasses fiscales déposées.

### D-10 : Joint-ventures 50/50 et statuts coopératifs/mutualistes
- **Décision** : En l'absence de valeur `joint_venture` ou `cooperative` dans les 5 régimes autorisés (`ownership_regime`), coder provisoirement :
  - `holcim_maroc` et `sonasid` (JV industrielles avec Al Mada) en `foreign_subsidiary` (`board_control_type = foreign_parent`).
  - `jesa` (OCP/Worley) et `safi_energy_company` (Nareva/Engie/Mitsui) en `mixed_state_private` (`board_control_type = institutional_private`).
  - `copag` (coopérative agricole), `cimr` (retraite complémentaire privée), `mutuelle_taamine_chaabi` et `mcma` (mutuelles) en `unlisted_family` (avec mention explicite du statut juridique réel en `notes`).
- **Justification** : Respect strict de la nomenclature du Task Packet 1 tout en signalant explicitement ces cas ambigus à l'utilisateur dans `reports/packet1_calibration.md` avant le Task Packet 2.

---

## 2026-12-30 — Arbitrages finaux et lancement de la collecte CEO (Task Packet 2)

### D-11 : Seuil d'inclusion de l'univers (1,5 Md MAD / Top 100 *Les 500 Global 2026*)
- **Décision** : Retenir les 81 sociétés actives du MASI, les EEP stratégiques (voir `D-16`), les grands holdings familiaux têtes de groupe (voir `D-14`), les 20 entités historiques (`merged`/`delisted`) pour le Packet 3, et les entreprises non cotées / filiales étrangères dont le CA consolidé atteint **au moins 1,5 Md MAD** (ou figurant dans le Top 100 *Les 500 Global 2026*). Retrait des 3 entités non-MASI / non-EEP / hors Top 100 situées sous 1,5 Md MAD (`gromic` 1 409,4 M, `savola_morocco` 1 456,95 M, `lc_waikiki_maroc` 1 403,3 M).
- **Justification** : Cohérence avec la cassure naturelle identifiée dans `reports/packet1_calibration.md` (~rang 150 OMPIC/Maroc1000).

### D-12 : Arbitrage A1 — Clarification de `mixed_state_private` vs `eep_public`
- **Décision** : Réserver `mixed_state_private` aux entités présentant une participation publique/parapublique (État, CDG, FMD, etc.) comprise entre **20 % et 50 %** sans contrôle majoritaire unique. Au-delà de 50 % de contrôle public, classer en `eep_public`. Application empirique vérifiée fin 2026 :
  - `marsa_maroc` (Tanger Med Dev Log 50 % + 1 action + État ~10 % = 60 % public) → `eep_public`, `parent_group_id = tanger_med_group`.
  - `cih_bank` (Massira Capital/CDG 50,05 % + RCAR 5,47 % + CDG directe ~5,1 %) → `eep_public`, `parent_group_id = cdg_group`.
  - `sofac` (CIH Bank 66,31 % + Barid Al-Maghrib 33,56 %) → `eep_public`.
  - `ctm` : correction factuelle suite à vérification AMMC — la CDG n'est pas actionnaire de référence ; RMA (~49,52 %) et Othman Benjelloun (~28,84 %) contrôlent ~79,8 % → reclassée `listed_private`, `parent_group_id = o_capital_group`, `board_control_type = family`.
  - `maroc_telecom` (e& 53 %, État 22 %, RCAR 5,32 %) → `foreign_subsidiary` (majoritaire unique e& 53 %, avec note explicite sur la participation stratégique de l'État à 22 % et la présidence du CA).
  - `safi_energy_company` (JV privée Nareva/Engie/Mitsui, sans participation publique directe > 20 %) → `foreign_subsidiary` (`is_joint_venture = true`).
  - `salam_gaz` (JV privée Afriquia Gaz/Vivo/TotalEnergies/Petrom) → `unlisted_family` (`is_joint_venture = true`).
  - `bcp` et `maroc_leasing` (filiale BCP) : maintenues en `mixed_state_private` ; `jesa` (JV 50/50 OCP/Worley) : maintenue en `mixed_state_private` (`is_joint_venture = true`).
- **Justification** : Éliminer les zones grises capitalistiques en appliquant un seuil chiffré auditable (20–50 % vs > 50 %).

### D-13 : Arbitrage A2 — Ajout de `is_joint_venture`
- **Décision** : Ajout de la colonne booléenne `is_joint_venture` dans `data/companies.csv` (`true` pour `holcim_maroc`, `sonasid`, `jesa`, `safi_energy_company`, `salam_gaz`). `ownership_regime` reflète l'opérateur assurant le pilotage opérationnel.
- **Justification** : Permettre l'analyse économétrique de l'effet JV (ex. nomination d'expatriés vs dirigeants nationaux) sans multiplier les modalités de `ownership_regime`.

### D-14 : Arbitrage A3 — Ajout de `is_holding_head`
- **Décision** : Ajout de la colonne booléenne `is_holding_head` (`true` pour `al_mada`, `akwa_group`, `holmarcom`, `o_capital_group`, `ynna_holding`, `saham_group`, `diana_holding`, `sanam_holding`, `anouar_invest`, `zalar_holding`, `safari_group`, `best_financiere`, `cdg_group`, `barid_al_maghrib`, `al_omrane`, `delta_holding`, `zellidja`, `tanger_med_group`, `fonds_mohammed_vi`, `ithmar_capital`). Ces entités restent dans l'univers CEO même si leur CA consolidé n'est pas publié.
- **Justification** : Identifier les têtes de groupe holding et permettre un filtrage analytique propre entre holdings et filiales opérationnelles.

### D-15 : Arbitrage A4 — Ajout de `mutual_or_cooperative` à `ownership_regime`
- **Décision** : Création de la 6e modalité `mutual_or_cooperative` et reclassement de `copag`, `cimr`, `mcma` et `mutuelle_taamine_chaabi`.
- **Justification** : Ne pas assimiler artificiellement une coopérative agricole, une caisse de retraite par répartition/capitalisation privée ou des mutuelles à des holdings familiaux.

### D-16 : Arbitrage A5 — Ajout de `is_public_agency`
- **Décision** : Ajout de la colonne booléenne `is_public_agency` (`true` pour `cnss`, `cmr`, `agence_bouregreg`, `marchica_med`, `amee`, `amdl`, `sonarges` ; `false` pour tous les EEP marchands/financiers et les SRM opérationnelles).
- **Justification** : Isoler proprement les agences de développement/aménagement et caisses sociales du cœur des EEP commerciaux et financiers lors des analyses.

### D-17 : Arbitrages A6 & A7 — `has_autonomous_ceo` et `status_2026`
- **Décision** : Ajout de `has_autonomous_ceo` (`true` pour toute entité active disposant d'une direction générale opérationnelle propre, y compris filiales cotées autonomes ; `false` pour les entités historiques `merged`/`delisted` ou structures purement juridiques sans dirigeant distinct). Maintien de la distinction `active` (retrait boursier volontaire, ex. `centrale_danone`, `nexans_maroc`, `timar`) vs `merged`/`delisted` (`lydec`, `bcm`, `wafabank`, etc.).
- **Justification** : Aligner exactement le périmètre de collecte `mandates.csv` (Packet 2) et préparer l'analyse multi-niveaux holding/filiale.

### D-18 : Formule de calcul de `data_completeness_score` et hygiène GitHub publique
- **Décision** : Calcul automatique de `data_completeness_score` (`0.00` à `1.00`) sur 10 critères : `gender != unknown`, `primary_school_name != ""`, `primary_school_category != unknown`, `primary_study_country != unknown`, `dominant_function_pre_ceo != unknown`, `public_sector_stint != unknown`, `consulting_or_ib_stint != unknown`, `international_career != unknown`, plus `start_date != ""` et `accession_mode != unknown` sur le mandat courant. Retrait immédiat de `data/raw/` de l'index Git (`git rm -r --cached data/raw/`) et ajout dans `.gitignore` pour conformité du dépôt public.
- **Justification** : Mesure objective et reproductible de la transparence biographique par régime de propriété, et respect strict de la loi 09-08 / RGPD et des droits tiers sur un dépôt public.

### D-19 : Corrections factuelles de référentiel, déduplication et cas limites CEO (fin 2026)
- **Décision** :
  - **Corrections capitalistiques et libellés** dans `data/companies.csv` issues de la vérification terrain : `sopriam` (acquise à 100 % par Stellantis début 2025 → `foreign_subsidiary`, `parent_group_id = ""`, `top_level = true`) ; `stam` (acquise à 60 % par TGCC le 30/05/2025 → `parent_group_id = tgcc`, `top_level = false`) ; `bgn_energy_maroc` et `global_engines` → `foreign_subsidiary` ; `laprophan` (famille Bennis et non Lahlou) ; `alf_sahel` (groupe indépendant Mohemmane et non Zalar) ; `winxo` (Hogespar / Hassan Agzenai et non Benjelloun/Rif) ; `mutuelle_taamine_chaabi` (libellé dissocié de MAMDA, adossée à MCMA).
  - **Déduplication nominative** : fusion de `saida_lamrani_karim` (`safari_group`) et `saida_karim_lamrani` (`smeia`) sous un seul `individual_id = saida_karim_lamrani`, et normalisation `Attijariwafa Bank (ex-BCM)` → `Attijariwafa Bank` dans `prior_key_employers`.
  - **Entités sans mandat CEO autonome en `mandates.csv`** : `fujikura_kenitra` (`has_autonomous_ceo = false`, `[DIRIGEANT_NON_PUBLIC]`) et `nexteer_automotive_morocco` (`has_autonomous_ceo = false`, représentation légale régionale EMEASA) ; `agence_bouregreg` conservée `has_autonomous_ceo = true` avec `[VACANCE_DOCUMENTEE]`.
  - **Transitions annoncées au 01/01/2027** : les titulaires effectifs au **30/12/2026** sont conservés dans `mandates.csv` (`saham_bank` : Ahmed El Yacoubi ; `eqdom` : Amine Lahrichi ; `stellantis_maroc` & `sopriam` : Yves Peyrot des Gachons), avec documentation de la succession annoncée dans `notes` et `signals.jsonl`.
- **Justification** : Exactitude factuelle au 30 décembre 2026 et cohérence stricte entre `has_autonomous_ceo` et `mandates.csv`.

---

## 2026-12-30 — Purge Git `data/raw/`, rattrapage ciblé et panel longitudinal 2000–2025 (Task Packet 3)

### D-20 : Purge définitive de `data/raw/` de l'historique Git public
- **Décision** : Sauvegarde locale hors dépôt puis réécriture complète de l'historique Git via `git filter-branch --index-filter "git rm -rf --cached --ignore-unmatch data/raw"` (suivi de la suppression de `refs/original/`, `git reflog expire --expire=now --all`, `git gc --prune=now --aggressive` et `git push --force origin main`). Restauration locale des 15 fichiers bruts (ignorés par `.gitignore`).
- **Justification** : Garantir qu'aucun dump HTML, classement tiers ou PDF complet ne subsiste dans l'historique public GitHub (`git log --all --stat -- data/raw` strictement vide), avec contrôle automatisé permanent dans `scripts/validate_data.py`.

### D-21 : Règles chronologiques du panel longitudinal 2000–2025 (`n = 146` entités)
- **Décision** :
  - Inclure tout dirigeant exécutif numéro 1 (`role_type = CEO`, `is_current_2026 = false`) ayant exercé **au moins 6 mois** entre le 01/01/2000 et le 30/12/2026 (en conservant la vraie `start_date` si antérieure à 2000).
  - Exclure les intérims de moins de 6 mois non pérennisés de `mandates.csv` et les documenter en `notes` / `signals.jsonl` (ex. Saâd Bendidi à Attijariwafa bank mai–sept. 2007 et CNIA Saada déc. 2013–avr. 2014 ; Ali Harraj à CIH avr.–oct. 2009 ; Amine Louali à Cosumar oct. 2021–avr. 2022 ; Larbi Belarbi à 2M janv.–avr. 2000 ; Ahmed Bensaid à CMR janv.–juin 2017).
  - Entités créées après 2000 (TMSA, MASEN, Al Omrane, ANP, Al Barid Bank, FM6I, Ithmar Capital, AMDL, AMEE, Marchica Med, Bouregreg, SONARGES, 7 SRM 2024–2025) : remontée jusqu'à la création effective.
  - Sociétés introduites en bourse après 2000 : remontée au minimum à l'IPO, et jusqu'en 2000 lorsque la continuité fondateur/héritier est documentée.
  - Entités historiques (`merged` / `delisted`, `n = 20`) : couverture de 2000 jusqu'à la fusion, absorption, liquidation ou transfert effectif (ex. `branoma` corrigée au 20/06/2014 selon visa AMMC `VI/EM/013/2014` ; `lydec` au 04/09/2024 transfert SRM Casablanca-Settat).
  - Dissociations et tandems exécutifs historiques : `auto_hall` (`abdellatif_guerraoui` borné à `2019-03` lors de la dissociation PCA/DG) ; `cnia_saada` (`[CO_DG]` documenté entre `moulay_hafid_elalamy` PDG et `mehdi_tazi` DG opérationnel sur 2011–2013).
- **Justification** : Reconstituer sans biais de survie ni double compte artificiel la rotation des dirigeants sur 27 ans.

### D-22 : Déduplication inter-entreprises et circulation des élites
- **Décision** : Fusion stricte sous un unique `individual_id` ASCII de toute variante orthographique ou nom inversé vérifié (ex. `mohamed_abdeljalil` fusionné dans `mohammed_abdeljalil`, `mohammed_benchaaboun` → `mohamed_benchaaboun`, `mustapha_bakkoury` → `mostafa_bakkoury`). Intégration dans `scripts/validate_data.py` d'un contrôle bloquant sur les permutations de jetons et d'un avertissement sur les distances d'édition ≤ 2. Les 5 paires de proximité restantes (`adil_boutaleb`/`aziz_boutaleb`, `mohamed_amimi`/`mohamed_amine`, `mohamed_chaibi`/`mohamed_chami`/`mohamed_chaoui`) ont été vérifiées individuellement comme distinctes (avec note de vigilance sur `adil_boutaleb` vs `aziz_boutaleb` à Maroc Leasing).
- **Justification** : Mesurer fidèlement la circulation inter-entreprises (`revolving door`, 40 dirigeants ≥ 2 entreprises distinctes) et l'effet des grands incubateurs nationaux.

---

## 2026-12-30 — Groupe de contrôle COMEX N-1 sur le Top 25 MASI (Task Packet 4)

### D-23 : Périmètre et règles de symétrie du groupe de contrôle N-1 (`COMEX_N1`)
- **Décision** :
  - Collecte de tous les membres actuels (au 30/12/2026) du COMEX, Comité de Direction Générale, CODIR, Directoire (hors Président) ou DGD sur les **25 entreprises** avec `in_n1_control_sample = true` → **159 mandats `COMEX_N1`** (`155` nouveaux individus + `4` passerelles réutilisées avec des CEO existants).
  - Exclusion stricte de tout doublon `(company_id, individual_id)` simultanément `CEO` courant et `COMEX_N1` courant sur la même entreprise (contrôle bloquant dans `scripts/validate_data.py`).
  - Désambiguïsation explicite des homonymes : `mohamed_lahlou_alliances` (CFO Alliances) conservé distinct de `mohamed_lahlou` (ex-PDG Agma 1999–2017).
  - Cartographie fonctionnelle `dominant_function_pre_ceo` alignée sur la fonction exécutive actuelle au COMEX (`finance_audit`, `legal_hr`, `operations_engineering`, `commercial_marketing`, `strategy_consulting`, `general_management`).
- **Justification** : Garantir un groupe de contrôle intra-entreprise strictement symétrique pour identifier les filtres de sélection entre N-1 et numéro 1 (genre, diplôme, fonction, passages conseil/banque d'affaires).

### D-24 : Asymétrie d'observabilité N-1 vs CEO et limite des catégories d'écoles MENA
- **Décision** : Documenter explicitement le différentiel de complétude entre `CEO Top 25` (`0,97` sur 10 critères ; `0,96` sur 8 champs biographiques) et `COMEX_N1` (`0,75` sur 10 critères ; `0,77` sur 8 champs biographiques), concentré sur 3 sociétés (`sonasid`, `cosumar`, `alliances`), sans jamais interpoler de diplôme ou de date. Les rares diplômes d'universités MENA hors Maroc (Le Caire, Monastir) sont codés `other_or_self_taught` / `intl_europe_other` avec précision explicite en `notes` afin de ne pas modifier les 10 catégories du codebook en cours de packet.
- **Justification** : Transparence méthodologique totale sur les biais d'observabilité avant la modélisation économétrique et la rédaction du working paper.

---

## 2026-12-30 — Nettoyage `prior_key_employers` et enrichissement `/allint` (Task Packet 4B)

### D-25 : Nettoyage global de `prior_key_employers` et contrôle bloquant `[EMPLOYEUR_COURANT_DANS_PRIOR]`
- **Décision** : Retirer systématiquement de `prior_key_employers` l'employeur courant 2026 (ou le dernier mandat historique pour les individus historiques-only) ainsi que ses alias directs (table `EXACT_SELF_ALIASES`, normalisation ASCII et suppression des parenthèses et suffixes juridiques). Les entités pré-fusion juridiquement distinctes (`BCM`, `Wafabank`, `ONE`, `ONEP`), les filiales étrangères distinctes (`Total Tunisie`, `LafargeHolcim Grèce`, `Attijariwafa bank Egypt`, `Danone France`, etc.), les groupes parents distincts (`Vinci Energies`, `Bouygues Bâtiment International`, `CITIC Dicastal`, etc.) et les mandats antérieurs d'un dirigeant multi-mandats sont conservés. Règle verrouillée dans `scripts/validate_data.py` par le contrôle bloquant #14 (`[EMPLOYEUR_COURANT_DANS_PRIOR]`).
- **Justification** : Éliminer le biais de recopie d'employeur courant détecté sur `COMEX_N1` (`cosumar`, `sonasid`, `alliances`, `totalenergies_marketing_maroc`, etc.) et `CEO` (**359 individus / 362 jetons nettoyés**) avant toute analyse des incubateurs de dirigeants.

### D-26 : Protocole d'enrichissement `/allint` strictement public et marqueur d'opacité
- **Décision** : Conduire la recherche ciblée sur les **239 individus** sans école (ou `CEO MASI 2026 < 0,70`) selon 2 vagues parallèles (9 lots disjoints) en mode `/allint` strictement public (Tracks A public, B dépôts AMMC/URD/BO, D archives/Maghress/Wayback, F vérification et anti-collision). Seuls les faits de grade **A** ou **B** liés explicitement à l'entreprise cible et sourcés par URL canonique (zéro redirection Google, zéro donnée privée/fuite) entrent dans `individuals.csv` et `mandates.csv`. Chaque fiche fouillée sans école publique fiable reçoit le marqueur `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` dans `notes` (**157 fiches**).
- **Justification** : Maximiser le taux de couverture tout en préservant intégralement la conformité loi 09-08 / RGPD et en mesurant de façon transparente l'opacité biographique par régime de propriété.

### D-27 : Corrections structurelles issues de l'audit Track F
- **Décision** :
  1. **Scission de `mohamed_al_alami`** en deux personnes distinctes : `sidi_mohamed_el_alami` (Sidi Mohamed El Alami, PDG d'`aluminium_du_maroc` de juin 2020 jusqu'à son décès le `2024-06-30`) et `mohamed_al_alami` (Mohamed Al Alami, DG de `promopharm` / Hikma Maroc depuis le `2024-07-11`).
  2. **Fusion de `claude_damnon` dans `pierre_damnon`** : `holcim_maroc_claude_damnon_2010_ceo` renommé `holcim_maroc_pierre_damnon_2010_ceo` (`end_date = 2012-03-06`), l'article d'`aujourdhui.ma` (mars 2012) comportant une erreur typographique de prénom.
  3. **Remplacement de `onda_dalil_guendouz_1999_ceo`** par `onda_ahmed_el_biaz_1990_ceo` (`ahmed_el_biaz`, ENAC Paris, DG de l'ONDA jusqu'au `2003-09-15`) ; `dalil_guendouz` n'a exercé qu'un mandat unique à l'ONDA (`2010-02` à `2014-01-20`).
- **Justification** : Corriger trois erreurs factuelles héritées des Packets 2–3 découvertes lors de la vérification croisée multi-sources Track F (également documentées dans `data/signals.jsonl`).

---

## 2026-12-31 — Enrichissement multi-canaux (Task Packet 4C)

### D-28 : Passe d'enrichissement par nouveaux canaux et gestion locale des PDF AMMC
- **Décision** : Compléter les poches résiduelles du Packet 4B via quatre nouveaux canaux distincts (en deux vagues parallèles de 3 lots `c1`–`c3` puis `c4`–`c6`, après reprise suite à une interruption quota HTTP 429 lors du premier lancement à 6 sous-agents simultanés) :
  1. **PDF AMMC / BVC / émetteurs parsés localement (`pdf_ammc`)** : téléchargement dans `data/raw/ammc_pdfs/` (strictement ignoré par `.gitignore`, jamais suivi ni commité dans Git) et extraction via PyMuPDF (`fitz`) / `pypdf` des **46** documents repérés (**35** PDF complets et valides parsés).
  2. **Requêtes en script arabe (`arabic_press`)** sur `mapexpress.ma`, `hespress.com`, `ar.le360.ma`, `alyaoum24.com`, `al3omk.com`, `snrtnews.com`, `tangerpress.com`, `meknespress.com`.
  3. **Profils professionnels publics et annuaires alumni indexés (`public_profiles_alumni`)** avec règle stricte de double ancre (nom + entreprise exacte) et zéro donnée privée.
  4. **Registres publics européens et Wayback Machine (`european_registries_wayback`)** (`pappers.fr`, `societe.com`, `opencorporates.com`, `northdata.com`, `web.archive.org`, URD maisons mères), limités aux seuls attributs professionnels publics et année de naissance 4 chiffres (conformité loi 09-08 / RGPD).
- **Levée de `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]`** : toute fiche précédemment marquée comme sans biographie publique dont `primary_school_category` est désormais renseignée voit son marqueur retiré automatiquement et proprement de `notes` (**12 fiches débloquées**). Le contrôle bloquant #14 (`[EMPLOYEUR_COURANT_DANS_PRIOR]`) reste maintenu à `0` erreur.
- **Justification** : Distinguer rigoureusement l'absence d'accès aux documents primaires (AMMC, arabe, alumni) de l'opacité biographique structurelle réelle (groupes familiaux non cotés, filiales étrangères discrètes, émetteurs MASI ne publiant pas de CV COMEX dans leurs RFA).

---

## 2026-12-31 — Méthodologie quantitative, économétrique et réseaux (Task Packet 5)

### D-29 : Dates partielles, survie Kaplan-Meier et panel à périmètre constant
- **Décision** : Pour les durées de mandat, imputer les dates partielles au milieu de la période (`YYYY-MM` → jour 15, `YYYY` → 1er juillet), censurer à droite les mandats courants au `2026-12-30` (borne inférieure `0,08` an), et doubler chaque estimation Kaplan-Meier / log-rank Mantel-Haenszel d'un contrôle de sensibilité restreint aux entrants `start_year >= 2000` (neutralisation de la troncature gauche). Pour contrôler l'effet de composition (SRM 2024–2025, créations/IPO récentes), doubler toutes les tendances par cohorte d'un sous-panel à périmètre constant défini par les **109 entreprises** actives dès `earliest_start <= 2007`.
- **Justification** : Garantir que les hausses observées (percée des grandes écoles marocaines, conseil/IB, féminisation) et les écarts de survie ne sont pas des artefacts de nouvelles entités ou de troncature gauche.

### D-30 : Spécifications économétriques du passage N-1 → CEO
- **Décision** : Utiliser systématiquement **trois spécifications** : **Spec A** appariée (`25` CEO Top 25 vs `159` `COMEX_N1`), **Spec B** élargie (`81` mandats CEO MASI vs `159` `COMEX_N1`, erreurs standards clusterisées par `parent_group_id`), et **Spec C** de robustesse hors `sonasid` et `cosumar` (`23` CEO vs `141` N-1 à 82,3 % de couverture école). Adopter la **régression logistique pénalisée de Firth** (prior de Jeffreys, Newton-Raphson avec step-halving et p-values par test du rapport de vraisemblance pénalisé PLRT, implémentée dans `scripts/analysis/common.py`) afin de traiter proprement la séparation complète (`legal_hr = 0 %` chez les CEO) et la faible taille d'échantillon, doublée d'un **LPM à effets fixes entreprise**. Dans le duel actionnariat vs secteur (Module 1), traiter les très petites strates (`mixed_state_private` `n=3`, `mutual_or_cooperative` `n=4`) à part et regrouper les secteurs `< 10` observations pour éviter le surajustement.
- **Justification** : Assurer des estimations convergentes, non biaisées par la séparation quasi-complète et transparentes sur la perte de puissance en multivarié.

### D-31 : Analyse de réseaux (`networkx`) sur données nettoyées
- **Décision** : Construire deux graphes distincts avec `networkx` (`3.6.1`) : (1) le graphe de circulation inter-entreprises des **40 dirigeants multi-mandats** (2000–2026) — projection non orientée pondérée, graphe orienté des transitions chronologiques, assortativité par régime et détection de communautés par modularité gloutonne — et (2) le graphe biparti des employeurs antérieurs nettoyés (`prior_key_employers`, `441` individus, `753` employeurs normalisés à la marge pour l'analyse réseau) avec projection sur les incubateurs de degré ≥ 3.
- **Justification** : Mesurer de façon reproductible le degré d'intégration vs de cloisonnement (public/EEP, holdings/banques privées, multinationales) sans contamination par les auto-références corrigées au Packet 4B.

---

## 2026-12-31 — Audit forensique profond et durcissement qualité (Task Packet 5B)

### D-32 : Traçabilité par liens profonds et vérification HTTP automatisée
- **Décision** : Remplacer systématiquement les URLs génériques de pages d'accueil par des URLs profondes canoniques et vérifiées (`companies.csv` : `55,2 % → 94,4 %`, `individuals.csv` : `39,6 % → 99,8 %`, `mandates.csv` : `24,4 % → 84,2 %`), en supprimant les pages d'accueil redondantes dès qu'un lien profond est présent. Contrôle HTTP parallèle sur **590 nouvelles URLs** (`544` HTTP 200 OK, `30` WAF/auth, `9` timeouts, `2` 406, `0` erreur DNS) avec remplacement immédiat des **5 URLs `404`**.
- **Justification** : Rendre chaque observation directement auditable par les pairs et prévenir tout lien mort ou URL générique.

### D-33 : Cohérence école/catégorie/pays, unification orthographique et ré-audit `general_management`
- **Décision** : Résoudre les **16 anomalies** école/catégorie/pays (`mohammed_yousfi` → `EMI Rabat`, `badr_lahmoudi` → `ENSMR (ex-ENIM)`, `laurent_dupuch` → `Télécom SudParis (ex-INT)`, `philippe_dumel` → `Mines Saint-Étienne`, `robert_engel` → `RWTH Aachen`, `mohamed_amine` → `ISI Charleroi` `BE`, `karima_melouane` → `FR` diplôme français délocalisé, retrait de `ISG` non vérifié chez `younes_el_aouad`, `Autodidacte` standardisé) et unifier les **7 familles de variantes** de noms d'écoles (`+15` fiches). Ré-auditer les **155 CEO uniques** codés `general_management` avec une grille conservatrice : **30 reclassements sourcés (19,4 %)** (`21` Grade A, `9` Grade B) et `125` généralistes/ex-PDG/héritiers maintenus.
- **Justification** : Éliminer les biais de catégorisation (notamment le fourre-tout `general_management` et la dispersion HHI artificielle causée par les doublons d'orthographe d'écoles).

### D-34 : Nouveaux contrôles bloquants #15 à #19 et résolutions chronologiques
- **Décision** : Étendre `scripts/validate_data.py` de 14 à **19 contrôles** (#15 liens profonds, #16 cohérence école/catégorie/pays, #17 trous chronologiques ≥ 2 ans sur le panel, #18 cohérence âge à la prise de poste `18–95` ans, #19 cohérence `governance_structure` / `exact_title` / régime). Combler ou documenter tous les trous ≥ 2 ans (`colorado` `abed_chagar` DG dès `2013-03-26`, `marsa_maroc` `Saïd Asbaai`, `sonarges` `Karim Aqary`, `oncf`, `snrt`, `tanger_med_group`), récupérer les CEO pré-2006 de `sonasid`, `maroc_leasing`, `cmt`, `risma`, `auto_nejma`, `cgi`, corriger les 3 écarts gouvernance/titre (`centrale_danone`, `ib_maroc`, `richbond_group`), fermer les 2 sorties vérifiées (`vincent_daniault` → Jamaïque, `youssef_chentouf` → Fluidra) et compléter le CA 2025 d'`ennakl_automobiles` (`2 120,2` MDH).
- **Justification** : Verrouiller durablement la qualité de la base avant la production des figures finales et la rédaction du working paper (Task Packet 6).

---

## 2026-12-31 — Canonisation, finition traçabilité et chasse structurelle (Task Packet 5C)

### D-35 : Canonisation stricte de `primary_school_name` et séparation des diplômes secondaires
- **Décision** : Éclater les **17 chaînes multi-écoles** (`;`, `/`, `+`) dans `primary_school_name` en conservant l'établissement principal cohérent avec `primary_school_category` / `primary_study_country` et en migrant les autres diplômes vers `secondary_degree_or_mba` (sans doublon). Unifier les **23 variantes** d'appellation (`EMI Rabat`, `CentraleSupélec`, `École des Ponts ParisTech`, `ESTP Paris`, `EDHEC Business School`, `ENSMR (ex-ENIM)`, `Université Paris-Dauphine`, `Université Al Akhawayn (AUI)`, `Arts et Métiers ParisTech`, etc.) via une table `SCHOOL_CANON_MAP` synchronisée avec le contrôle bloquant **#20 `[ECOLE_CANON]`** dans `scripts/validate_data.py` (`205` → `172` chaînes distinctes).
- **Justification** : Éliminer la fragmentation artificielle du calcul HHI et des classements Top 5 d'écoles tout en préservant l'information de double diplôme dans `secondary_degree_or_mba`.

### D-36 : Canonisation de `prior_key_employers` (règle entité mère vs filiales distinctes)
- **Décision** : Canoniser directement dans `data/individuals.csv` les variantes d'identité stricte (même personne morale / sigle / préfixe `Groupe` / suffixes de dates ou rôles redondants) : `CDG`, `OCP`, `ONA`, `SNI / Al Mada`, `BCP`, `BCM`, `Bank of Africa`, `BMCI`, `BNP Paribas`, `Société Générale`, `Société Générale Maroc`, `Crédit du Maroc`, `CIH Bank`, `CFG Bank`, `Saham Group`, `Heidelberg Materials`, `EY`, `PwC`, `Deloitte`, `Arthur Andersen`, `Suez`, `Procter & Gamble`, `Coca-Cola`, `Ministère du Commerce et de l'Industrie`, `Ministère de l'Équipement et du Transport`, `Administration des Douanes`, etc. ; scinder les jetons concaténés (`BMCE Bank / BMCE Capital`, `Optorg / Tractafric Motors`, `CMA CGM / Delmas (Angola)`) ; retirer les 3 descriptions génériques non-employeurs et le fragment corrompu `depuis 2018)` (`taoufik_lachker_hidara`). Conserver en revanche **distinctes** les filiales opérationnelles marocaines juridiquement séparées (`CDG Capital`, `CDG Développement`, `Wafasalaf`, `BMCE Capital`, `BMCI`, `Société Générale Maroc`, `Saham Assurance`), les filiales étrangères (`Attijariwafa Bank Egypt`, `TotalEnergies Tunisie`, etc.) et les entités historiques pré-fusion (`BCM`, `Wafabank`, `ONE`, `ONEP`, `ODEP`, `ONA`). Supprimer l'ancien dictionnaire ad-hoc `EMP_CANON` et le strip agressif de parenthèses dans `scripts/analysis/module4_networks.py` afin que le graphe biparti lise fidèlement les jetons canonisés de `individuals.csv`. Règle verrouillée par le contrôle bloquant **#21 `[EMPLOYEUR_CANON]`** (`793` → `713` jetons distincts).
- **Justification** : Garantir une correspondance 1-pour-1 auditable entre `individuals.csv` et les centralités/communautés d'incubateurs du Module 4, sans réintroduire de collision avec `[EMPLOYEUR_COURANT_DANS_PRIOR]`.

### D-37 : Corrections structurelles, audit HTTP intégral et traçabilité 100 %
- **Décision** :
  1. **Audit HTTP global pré-5C (`1 029` URLs uniques)** + vérification des **`103` nouvelles URLs 5C** : remplacement intégral des **16 liens morts** (`404`/`410`/DNS) détectés avant 5C (`34` références mises à jour sur les 3 CSV), ajout de liens profonds sur les `14` entreprises restantes, les `37` mandats multi-mandats et les `62` mandats mono-mandat → **100,0 % de liens profonds** (`companies=252/252`, `individuals=592/592`, `mandates=652/652`) et **`0` lien `404`/`410` connu** (`98` OK `2xx/3xx` + `5` WAF/auth sur les `103` nouvelles URLs).
  2. **Clustering multi-sauts dans `scripts/analysis/common.py`** : résolution itérative jusqu'à la racine de `parent_group_id` (corrige le bug 1-hop où `smi` → `managem` et `wafa_assurance` → `attijariwafa_bank` ne remontaient pas jusqu'à `al_mada`).
  3. **Verdicts `bgn_energy_maroc` et `o_capital_group`** : retrait de `olla_saleh_mohammad` (`bgn_energy_maroc_olla_saleh_mohammad_ceo`) confirmée DG de **Novo Nordisk Pharma SAS** (`Al Bayane DU 14-12-2023FR.pdf`, RC Casablanca `29/11/2023`) et marquage `[DIRIGEANT_NON_PUBLIC]` sur `bgn_energy_maroc` ; correction de `o_capital_group_othman_benjelloun_ceo` (`start_date` `2021-05` → `1988`, création de Holding Benjelloun Mezian).
  4. **Chevauchements chronologiques, nationalités ISO-2 et CA 2024–2025** : résolution des **17 / 17** chevauchements CEO (`cnia_saada`, `cfg_bank`, `marchica_med` `2023-10-19`, `maroc_telecom` `2025-03-01` et `13` dates exactes de passation), tri alphabétique ISO-2 (`jacqueline_mathias` : `MA;FR` → `FR;MA`), mise à jour de **12 CA FY2024–2025** vérifiés (les 13 autres fiches `maroc1000.net` `<= 2023` sans corroboration externe indépendante sont conservées prudemment à `2023` avec signal `maroc1000_dataset`), et ajout des contrôles bloquants **#22 `[NATIONALITE_CANON]`** et **#23 `[CHEVAUCHEMENT_STRICT_CEO]`**.
  5. **Correction faux positif `TODO` dans `check_source()`** : recherche par mot entier (`\bTODO\b`) pour ne pas bloquer l'URL légitime `leseco.ma/...mastodontes...`.
- **Justification** : Porter la base au standard de publication académique avant l'arbitrage des figures finales et la rédaction du working paper (Task Packet 6).

---

## 2026-12-31 — Audit contradictoire Ground Truth et variable générationnelle (Task Packet 5D)

### D-38 : Protocole d'audit contradictoire Ground Truth (`n = 80`) et extension `consulting_or_ib_stint`
- **Décision** : Réaliser un audit factuel contradictoire sur les sources primaires effectives (relecture des **56 PDF AMMC locaux**, pages officielles, presse économique et contre-vérification indépendante) sur **100 % du `CEO Top 25 MASI`** (`n = 25`) et un **échantillon aléatoire stratifié reproductible** (`SEED = 20261231`, `n = 55` : `18` `COMEX_N1`, `10` `CEO MASI hors Top 25`, `8` `EEP 2026`, `11` `CEO Hist 2000–2025`, `8` `Non coté / Filiales étrangères 2026`). Taxonomie stricte : `VERIFIED_OK`, `MINOR_ERROR`, `MAJOR_ERROR`, `UNVERIFIABLE_OPAQUE`.
- **Extension adaptative (Vague 2)** : la Vague 1 ayant révélé `2` faux positifs `consulting_or_ib_stint = true` sur du conseil RH/juridique (`DIORH`, `Artémis Conseil`), l'audit a été étendu aux **`32` autres `COMEX_N1`** codés `true` (`40/40` couverts au total) → **`7` faux positifs `true → false` corrigés** (`fedoua_ikkez`, `imane_belmejdoub`, `mohamed_lahlou_alliances`, `adil_bouya`, `samir_mezine`, `houda_chafil`, `yasmine_tabet_derraz`). Plus purge de l'homonymie `kenza_sefrioui` (`addoha`), et corrections majeures d'écoles sur `redouan_bayed` (`m2m_group`), `gilles_fromageot` (`axa_assurance_maroc`), `amjad_hebbazi` (`akdital`), `amine_cherrat` (`holcim_maroc`) et `najib_hakim_belmaachi` (`disway`/`mutandis`), et de fonction sur `khalid_nasr` (`bank_of_africa`).
- **Justification** : Mesurer objectivement le taux d'erreur factuelle résiduel avant les stress-tests économétriques et le working paper, et éviter que des sur-codages `consulting_or_ib_stint` ne gonflent artificiellement le paradoxe conseil/IB.

### D-39 : Ajout de `graduation_year` et règles anti-interpolation générationnelles
- **Décision** : Ajouter la colonne `graduation_year` (`YYYY` `1935–2026` ou `""`, **diplôme principal uniquement** dans `primary_school_name`, jamais un MBA tardif, jamais l'année d'entrée type `X1982`, jamais renseignée pour `Autodidacte`) dans `data/individuals.csv` juste après `primary_study_country`, ainsi que dans `docs/codebook.md`. Enrichir conjointement `birth_year` et `graduation_year` à partir des seuls faits publics sourcés (grades A/B ; les âges DR AMMC ambigus ±1 an sont conservés uniquement en notes lorsque non ancrés). Maintenir le score `data_completeness_score` sur les 10 critères historiques pour comparabilité inter-packets.
- **Contrôles bloquants ajoutés** : **#24 `[GRADUATION_YEAR]`** et **#25 `[AGE_DIPLOME_INCOHERENT]`** (`18 <= graduation_year - birth_year <= 45`) dans `scripts/validate_data.py` (`25` contrôles actifs). Les proxies générationnels combinés (`grad_or_birth_plus23 = graduation_year` sinon `birth_year + 23`) sont **strictement calculés en mémoire** dans les scripts d'analyse et jamais stockés dans les CSV.
- **Justification** : Permettre de tester rigoureusement l'effet de génération dans le passage N-1 → CEO et entre diplômés marocains (`ma_ge`) et français (`fr_ge`) sans aucune donnée estimée dans le jeu de données source.

---

## 2026-12-31 — Intégration analytique des variables générationnelles 5D (Task Packet 5E)

### D-40 : Extensions économétriques et descriptives 5E (`m3_generational_firth`, `m4_incubators_consolidated`, `m5_women_ceos_anatomy`, `m5_age_at_appointment`)
- **Décision** : Sans modifier aucun CSV source de `data/`, étendre `scripts/analysis/` sur quatre axes complémentaires :
  1. **Module 3 (`m3_generational_firth.csv`)** : construire exclusivement en mémoire `cohort_grad_proxy` (`graduation_year`, sinon `birth_year + 23`, centré-réduit par décennie `(proxy - 1995)/10`) et estimer sur le **même sous-échantillon complet** les modèles Firth et LPM avant/après ajout de `cohort_grad_dec` (neutralisation totale de l'effet de sélection d'échantillon), doublés d'une spécification élargie (`firth_gen_broad_*`).
  2. **Module 4 (`m4_incubators_consolidated.csv`)** : produire une vue consolidée par groupe mère (`INCUBATOR_GROUP_MAP`, déduplication par `individual_id` au sein de chaque groupe) en complément de la table par entité juridique `m4_incubator_network.csv`.
  3. **Module 5 (`m5_women_ceos_anatomy.csv`)** : croiser les `20` femmes CEO 2026 par `is_masi_2026`, `ownership_regime` et canal d'accession (`family_or_founder`, `state_appointment`, `merit_managerial`) avec 4 tests exacts de Fisher.
  4. **Module 5 (`m5_age_at_appointment.csv`)** : mesurer l'âge à la prise de poste CEO (`obs` strictement observé et `imp` proxy en mémoire borné `[18, 95]`) par régime, mode d'accession, type d'école, cohorte et genre (tests de Kruskal-Wallis, Mann-Whitney et Spearman).
- **Justification** : Tester formellement si les effets `ma_ge`, `legal_hr` et `cons_stint` survivent à génération égale, offrir la double lecture entité/groupe des incubateurs, et décomposer la surreprésentation féminine hors MASI avant le Task Packet 6 (figures et rédaction).

---

## 2026-12-31 — Suite de tests fondamentaux d'invariants multi-granularités (Task Packet 5F)

### D-41 : Invariants à deux niveaux (`HARD`/`SOFT`), registre d'exceptions et correctifs structurels
- **Décision** : Mettre en place une suite pérenne d'invariants à 5 granularités (`tests/test_data_invariants.py` compatible `pytest` et `scripts/run_invariants.py`) avec deux sévérités strictes : **`HARD`** (bloquant absolu) et **`SOFT`** (bloquant tant que non acquitté dans `data/invariant_exceptions.json` avec `{rule_id, entity_id, reason, source_url, verified_date}` ; toute exception orpheline fait également échouer la suite).
- **Corrections primaires majeures** :
  1. **Fusion-absorption `allianz_maroc` → `sanlam_maroc` (`2026-07-02`)** : AGEs du 2 juillet 2026 (effet rétroactif 01/01/2026, dissolution sans liquidation, marque `SanlamAllianz Maroc`) — `allianz_maroc` passe `status_2026 = merged`, `has_autonomous_ceo = false`, `parent_group_id = sanlam_maroc`, mandat `allianz_maroc_yahia_chraibi_ceo` clos au `2026-07-02`.
  2. **`longometal_afrique`** : société sœur de `sonasid` sous contrôle commun NSI (`99,04 %`, distincte de `Longométal Armatures` consolidée à `97 %` par Sonasid) — reclassée `foreign_subsidiary` / `foreign_parent` / `is_joint_venture = true`.
  3. **Écoles descriptives et doctorats tardifs** : `ayman_cheikh_lahlou` → `SKEMA Business School`, `sakher_el_materi` → `United Business Institute (Bruxelles)`, 4 libellés non précisés déplacés vers `notes` (`[ECOLE_NON_PRECISEE]`) ; `graduation_year` des doctorats tardifs (`ahmed_amin_benjelloun_touimi` 1991, `driss_mounji` 1999) déplacée vers `secondary_degree_or_mba`.
  4. **Mandats et titres** : `ennakl_automobiles_sakher_el_materi_2005_ceo` corrigé (`founder`, `2006-09-06` per `NI_ENNAKL.pdf`), `tgcc_moulay_ahmed_iraqui_comex_n1` `start_date` vidée (1999 = embauche ingénieur), 3 titres féminins harmonisés en `Directrice Générale`, nettoyage de `(N/A)` dans `signals.jsonl` L175 et des flags binaires (`mostapha_miri`, `ali_bennis`, `badreddine_belghiti`, `abdeslam_alaoui_smaili`).
- **Correctifs analytiques (`module5_free_exploration.py`)** : exclusion stricte de `revenue_metric_type == 'Actifs'` dans `m5_size_effects.csv` (`Q4 rev_max` `382 000` → `113 940` MDH, flux purs) et ajout de la stratification `cohort_2000_plus_non_founder` dans `m5_age_at_appointment.csv` (qui confirme le vieillissement managérial réel : `rho = +0,214`, `p = 0,0089` en proxy ; `rho = +0,263`, `p = 0,0033` en observé).
- **Justification** : Verrouiller durablement la cohérence biologique, chronologique, sémantique, inter-tables et statistique avant le Task Packet 6 (figures et rédaction).

---

## 2026-12-31 — Symétrisation, assainissement non-MASI, mécanisme du vieillissement et invariants vivants (Task Packet 5G)

### D-42 : Règle stricte et symétrique pour `consulting_or_ib_stint` et `international_career`
- **Décision** : Appliquer exactement la même définition restrictive à tous les `CEO` (courants et historiques) et `COMEX_N1` :
  - **`consulting_or_ib_stint = true`** uniquement en cas de passage **pré-mandat** vérifié dans : (1) un cabinet de conseil en stratégie/management (MBB, Tier-2 stratégie, Valyans, Southbridge, Finactu, Orga Consultants, etc.), (2) un Big Four / cabinet d'audit international Tier-1 (PwC, EY, Deloitte, KPMG, Arthur Andersen, Mazars, Grant Thornton, BDO, Fidaroc) ou (3) une banque d'affaires / M&A / CIB / marchés de capitaux (Lazard, Rothschild, Dresdner, Sal. Oppenheim, Calyon/Natixis CIB, CFG Bank IB, BMCE Capital, Attijari Finances Corp, Mediafinance, etc.).
  - **`false`** pour la banque commerciale/détail, les fonds souverains/DFI (`FMDT`/`Ithmar`, `IFC`, `Banque Mondiale`), les directions financières/M&A internes, le PE/VC pur sans passage conseil/IB (`saad_bendidi`, `jean_francois_fourt`), les cabinets CPA locaux non affiliés, les SSII/IT (`IMEG`, `Sema Group`), le recrutement RH, le conseil eau/énergie (`WECEN`) ou gouvernance (`naziha_belkeziz`), et toute structure fondée **après** la fin du mandat (`tarik_sijilmassi` / Tessera Capital 2026).
  - **`unknown`** si un passage conseil est attesté sans nom de cabinet public vérifiable (symétrie exacte `ahmed_rahhou` côté CEO et `zineb_baiz` côté `COMEX_N1`).
  - **`international_career = true`** exige une **expérience professionnelle effective à l'étranger** (des études supérieures hors du Maroc ne suffisent pas : `abdelaziz_abarro` et `tarik_sijilmassi` basculés `false`).
- **Impact** : 16 bascules `consulting_or_ib_stint` (12 `→ false`, 3 `→ unknown`, 1 `→ true` sur `aymane_taud`), retrait des 7 exceptions consulting obsolètes dans `data/invariant_exceptions.json`. Le paradoxe conseil/IB **se renforce** : `CEO Top 25` `12,0 % → 8,0 %` (`2/25`) vs `COMEX_N1` `26,4 %` (`32/121`), Firth `OR = 0,16` (`p PLRT = 0,00126`), LPM FE `b = -0,272` (`p = 0,038`).

### D-43 : Audit exhaustif de la strate non-MASI (`n = 102`) et gouvernance des passations `01/01/2027`
- **Décision** : Auditer individuellement les 43 `foreign_subsidiary` et 59 `unlisted_family` non cotées au MASI sur sources publiques Grade A/B (français et arabe).
  - **Cutoff maintenu au `30/12/2026`** : les dirigeants dont le départ/transfert est annoncé au `01/01/2027` (`stellantis_maroc` & `sopriam` : Yves Peyrot des Gachons → Matthieu Tenenbaum ; `amendis` : fin Veolia → SRM-TTA ; `saham_bank` : Ahmed El Yacoubi → Moulay Mhamed Elalamy) restent `is_current_2026 = true` (`end_date = ""`) avec la passation tracée dans `notes` et `signals.jsonl`.
  - **Corrections structurelles** : `alf_sahel` (décès du fondateur Haj Ahmed Mohemmane en avril 2019 corrigé, succession familiale `mohamed_mohemmane`), `safi_energy_company` (rachat de `15,66 %` d'Engie par Nareva/Al Mada le `21/01/2025` → reclassée `unlisted_family`, `parent_group_id=al_mada`, `is_joint_venture=true`), `stam` (acquisition à `60 %` par TGCC le `30/05/2025` → conservée `unlisted_family` car non cotée directement, avec `parent_group_id=tgcc` et `board_control_type=institutional_private`).
  - **Rétrogradation des claims non vérifiés** : `thibault_rochette` (`newrest_maroc_services` : `SKEMA` et employeurs antérieurs rétrogradés en `unknown` ; le lien *ESCadrille* était un témoignage client) et `brahim_kahfy` (`totalenergies_marketing_maroc` : `ENCG Kénitra` et Big Four rétrogradés en `unknown`). `lorraine_laabi` (`alliances`) est authentifiée via `DR_ADI_034_2025.pdf` pp. 41–42.

### D-44 : Décomposition du vieillissement managérial (`m5_aging_mechanism.csv`) et invariants vivants 5G
- **Décision** : Ajouter la section 5.7 à `scripts/analysis/module5_free_exploration.py` (`m5_aging_mechanism.csv`, `26` tables CSV) décomposant l'allongement de l'âge à la prise de poste (`>= 2000`, hors fondateurs/héritiers) en 10 blocs (`obs_vs_grad`, `career_length_grad`, `by_regime`, `by_accession`, `by_sector`, `first_vs_serial`, `predecessor_links`, `cohort_birth_year`, `stock_vs_flow`, `ols_decomposition` avec SE HC3 et clusterisées entreprise).
- **Invariants vivants ajoutés dans `tests/test_data_invariants.py`** : durcissement symétrique de `CONS_KW_RE`, `L1_INTL_WORK_VS_STUDY` (`SOFT`), `L1_NEG_CONF_CONTRADICTION` (`HARD`), `L2_STALE_DEPARTURE_URL_CLUE` (`SOFT`), et `L5_AGING_MECHANISM_TABLE` (`HARD`). Registre `data/invariant_exceptions.json` ramené de `24` à `18` exceptions.
- **Justification** : Établir de manière causale/descriptive si le vieillissement est un artefact de mesure ou un vrai allongement des filières internes (`M3 OLS` : `+2,20` ans/décennie, `p = 0,011`, partiellement masqué par les Grandes Écoles marocaines à `-3,55` ans, `p = 0,029`) et pérenniser chaque nouvelle classe d'erreur détectée en 5G.

---

## 2026-12-31 — Audit forensique profond de la chaîne de preuve URLs → Contenu → Données (Task Packet 5H)

### D-45 : Validation stricte au niveau de chaque token d'URL, purge des classements génériques et vérification nominative HTML/PDF
- **Décision** : Passer d'une validation de lien profond `any(is_deep_url)` à **`all(is_deep_url)`** sur les 3 tables CSV (contrôle `#26 URL_PROFONDE_STRICT` / `URL_DUPLIQUEE` dans `scripts/validate_data.py` et `L1_ALL_URLS_VALID_DEEP` dans `tests/test_data_invariants.py`), interdire les classements génériques (`les500.ma/classement/`, `maroc1000.net/Ordre-chiffre-d'affaires`, `casablanca-bourse.com/live-market/`, etc.) sur `individuals.csv` et `mandates.csv` (`L1_NO_GENERIC_RANKING_FOR_PERSON`), et signaler tout annuaire (`kerix.net`, `charika.ma`, `telecontact.ma`) sur un mandat `MASI` ou `EEP` (`L2_NO_DIRECTORY_ON_CORE`).
- **Résultats clés de l'audit contenu (1 010 URLs profondes + 182 PDF extraits localement via PyMuPDF)** :
  - **Hygiène URL** : `357` homepages nues (`151` uniques), `2` tokens malformés (`c3794558`, `default`), `8` classements génériques dans `individuals.csv`/`mandates.csv`, `3` liens `HTTP 404` (`mostafa_terrab`, `sofa`, `tractafric_motors`) et les 3 seuls MASI/EEP sur annuaire dans `companies.csv` (`disway`, `loterie_nationale`, `mdjs`) entièrement purgés ou remplacés par des URLs profondes nominatives vérifiées.
  - **Corrections métier & réserves** : `eric_gosse` (`graduation_year = 1988`), `taqa_morocco_said_el_mamouni_comex_n1` (`start_date = 2021-12-22`), `groupe_renault_maroc_mohamed_bachiri_ceo` (`start_date = 2021-12-01`), `loterie_nationale_mohamed_soulaimani_2012_ceo` (`Mohammed Sulaimani`, `start_date = 2012-03-02`), `okay_energy_mouhand_outkhouya_ceo` (`Président-Directeur Général`), `onee_ali_fassi_fihri_2012_ceo` (`04/10/2012`), `tgcc_meryem_nazih_cherkaoui_comex_n1` confirmée active via `tgcc.ma/groupe/gouvernance/`, `cfg_bank` (`16` mandats) basculée sur le miroir officiel AMMC `DR_CFG BANK_022_2026.pdf`, `wafa_assurance` (`5/5`) confirmée live, `onhym` (transformation SONHYM loi `56.24` consignée dans `signals.jsonl`).
  - **Réserve transparente** : 3 membres `COMEX_N1` absents des organes publiés 2025–2026 mais sans date publique de départ sont marqués `[AUDIT_5H_UNCLEAR_COMEX]` (`cih_bank_tarik_charkaoui_comex_n1`, `lesieur_cristal_yasmine_tabet_derraz_comex_n1`, `cfg_bank_zineb_baiz_comex_n1`) et détachés des PDF qui les omettent.
- **Justification** : Garantir une traçabilité vérifiable de bout en bout (lien → texte extrait → donnée codée) sans aucune page d'accueil parasite ni attribution fictive avant le Task Packet 6.

---

## 2026-12-31 — Neutralisation des angles morts structurels et stress-tests économétriques (Task Packet 5I)

### D-46 : Régime dynamique `regime_at_mandate_start`, reclassement `promopharm` et actualisation des millésimes `FY2024`/`FY2025`
- **Décision** : Ajouter la colonne `regime_at_mandate_start` à `data/mandates.csv` (mêmes 6 modalités que `companies.ownership_regime`, placée juste après `accession_mode`) pour refléter le régime de contrôle **effectif à la date d'entrée en fonction**, sans projection rétroactive du régime 2026.
- **Corrections primaires** :
  - **`77` mandats** dont `regime_at_mandate_start != ownership_regime_2026` (privatisations, IPO, rachats et cessions 2000–2026 vérifiés Grade A/B).
  - **`promopharm`** reclassée de `listed_private` vers `foreign_subsidiary` / `foreign_parent` (Hikma Pharmaceuticals acquiert `63,9 %` le `03/10/2011` et détient `94,12 %` en 2026).
  - **Correction systémique des revenus (`64/64` `FY2023` éliminés)** : les 64 montants issus de `maroc1000.net` étiquetés `2023` étaient en réalité des comptes **`FY2024`** (prouvés au dirham près sur 7 comptes audités AMMC), et **11** ont été actualisés en **`FY2025`** (dont `mdjs` `1 575,60` MDH).
  - **Opacité ciblée** : `thomas_vigneron` = `BE` (`24/25` nationalités Top 25) ; `+6` `accession_mode` CEO (`22 → 16` manquants) ; `+15` `birth_year` Grade A et `+1` école (`othmane_tajeddine`) sur `COMEX_N1` (`38,6 % → 48,1 %` de couverture générationnelle) ; retrait de l'école `UTT` sur `omar_el_harti` (`wafa_assurance`, homonymie détectée via CMF Tunisie).

### D-47 : 4 stress-tests de robustesse (`module6_robustness.py`), variables bornées et invariants vivants 5I
- **Décision** : Intégrer `scripts/analysis/module6_robustness.py` dans `run_all.py` (`30` tables CSV) et documenter dans `docs/codebook.md` (Section 5) les 3 variables structurellement bornées au Maroc (`high_school_type`, binationalité `FR;MA` sous-déclarée, exhaustivité de `secondary_degree_or_mba`).
- **Verdicts de robustesse** :
  - **Robustes** : domination `ownership_regime` vs `sector` à l'échelle des groupes racines indépendants (`183` groupes) et pondération `1/k` ; percée `ma_ge` et écarts de survie Kaplan-Meier sous `regime_at_mandate_start` (`log-rank chi2 = 25,34 p < 0,001` tous, `15,69 p < 0,001` entrants `>= 2000`) ; plafonds `ma_ge`/`cons_stint`/`female` au passage `COMEX_N1 → CEO` (invariants en excluant `general_management`, en le contrôlant, ou en pondérant à poids égal `1/n_comex` par entreprise).
  - **Nuancé (à rapporter avec transparence dans le working paper)** : sous pondération inverse de probabilité d'observation (IPW stabilisé), la pente du vieillissement managérial s'atténue d'environ `15–17 %` (`M1 : +1,96 → +1,66` ans/déc., `p = 0,041` ; `M3 : +1,88 → +1,55` ans/déc., `p = 0,071`).
- **Invariants vivants ajoutés** : `L2_REGIME_AT_START_COHERENCE` (`HARD`/`SOFT`), `L4_REVENUE_VINTAGE_CORE` (`HARD` : `revenue_year >= 2024` pour toute entreprise active avec CA) et validation des 4 nouvelles tables `m6_*.csv`.

---

## 2026-12-31 — Capital relationnel (Conseils & Institutions) et anatomie des cas déviants (Task Packet 5J)

### D-48 : Nouvelles tables relationnelles `board_seats.csv` et `institutional_roles.csv`
- **Décision** : Ouvrir deux tables relationnelles normées aux mêmes standards Grade A/B et `all(is_deep_url)` que les 3 CSV centraux :
  1. **`data/board_seats.csv`** (`267` sièges uniques dédupliqués sur `270` bruts, `25/25` conseils du Top 25 MASI, `223` administrateurs uniques, `84` sièges appariés sans homonymie à `individuals.csv`). Les doubles sièges formels (ex. `bank_of_africa`, `marsa_maroc`) sont consolidés en une ligne unique par `(company_id, director_id)` avec mention explicite en `representing_entity` et `notes`.
  2. **`data/institutional_roles.csv`** (`51` rôles vérifiés sur `39` dirigeants uniques dans 5 catégories contrôlées : `cgem_patronat`, `government_minister`, `ministerial_cabinet`, `royal_commission_csmd`, `regulator_central_bank`). Exclusions conservatrices des homonymes et faux indices (`loubna_boutaleb` ≠ `Lamia Boutaleb`, `mohamed_agoumi` ACAPS, `ghita_meziane`, `hynd_chkili`).
- **Résultats clés** : composante géante d'interlocking de **`20/25` (`80,0 %`)** portée par **Al Mada (`22` sièges)**, **Holmarcom (`11`)**, **CIMR (`9` sièges, `7` conseils ; Hassan Boulaknadal = `6` conseils)**, **MAMDA-MCMA (`6`)** et **CDG (`5`)**. L'accès au conseil et au capital institutionnel sépare massivement les `CEO Top 25` des `COMEX_N1` (`board` : `52,0 %` vs `10,1 %`, `OR = 9,61` ; `inst_role` : `48,0 %` vs `3,2 %`, `OR = 28,25`, `p < 0,001`).

### D-49 : Anatomie des cas déviants et décomposition du surcoût d'âge féminin (`module7_relational_and_deviants.py`)
- **Décision** : Extraire les `69` profils déviants (`m7_deviant_cases_profiles.csv`) et effectuer une décomposition leave-one-out du surcoût d'âge féminin (`m7_women_age_premium_decomposition.csv`, `n = 143` dont `8` femmes managers dans M3).
- **Constat empirique** : le surcoût féminin (`+4,82` ans, `p = 0,033`) est **à la fois présent dans le privé (`+4,67`) et le public (`+4,96`)** et reste positif dans **100 % des retraits LOO** (`+3,71` à `+5,88` ans), mais perd sa significativité à `5 %` sans `Nezha Hayat` (`62` ans, `p = 0,086`) — une nuance à rapporter explicitement dans le working paper.
- **Invariants vivants** : `validate_data.py` et `tests/test_data_invariants.py` intègrent désormais `board_seats.csv`, `institutional_roles.csv` (`L3_BOARD_SEATS_INTEGRITY`, `L3_INSTITUTIONAL_ROLES_INTEGRITY`) et les `34` CSV analytiques.

---

## 2026-12-31 — Collecte open-web de fond et assainissement structurel (Task Packet 5M)

### D-50 : Protocole de collecte open-web multilingue parallèle (`5M-1` à `5M-5`)
- **Décision** : Lancer 5 sous-agents de recherche open-web multilingue (français, arabe, anglais, espagnol, allemand, italien, turc, japonais, néerlandais + scan local des PDF AMMC `data/raw/`) ciblant exclusivement les trous visibles dans `00_eda_brut_exploration.ipynb` (écoles `unknown`, `birth_year`, `graduation_year`, revenus d'entreprises actives, gouvernances historiques, dates/accessions manquantes et `institutional_roles.start_year`), avec fusion déterministe stricte (URLs profondes Grade A/B uniquement, canonisation, contrôles biologiques et chronologiques, zéro estimation).
- **Résultats de fusion** : `+19` revenus d'entreprises actives (`10` FY2025, `5` FY2024, `4` FY2023 hors MASI documentés en exceptions `SOFT`), **`20/20` gouvernances historiques** complétées, `+17` écoles vérifiées (retrait de `15` `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` et nettoyage des phrases obsolètes), **`+57` `birth_year`**, **`+35` `graduation_year`**, `+19` `start_date` `COMEX_N1`, `+3` `accession_mode` CEO, `+9` flags binaires, `+3` `prior_key_employers`, `+1` nationalité, `0` rejet.

### D-51 : Corrections factuelles et garde-fous anti-homonymie/symétrie détectés au Packet 5M
- **Décision** :
  1. **`ali_berbich` (`zalar_holding`)** : remplacement d'`IAV Hassan II` (non sourcé) par **`ESTP Paris`** (`fr_grande_ecole_ing`, `FR`) + `MBA Finance, Columbia University`, vérifié dans `NI_EO_Zalagh_035_2014.pdf` p. 66 (`birth_year = 1972`).
  2. **`aziz_cherkaoui` (`salafin`)** : rejet de `birth_year = 1969` (incompatible avec `DEUG Reims 1984` / `Maîtrise Grenoble 1987`), remis à `""` en conservant `graduation_year = 1987`.
  3. **Exclusions conservatrices** : `hamid_tawfiki` (`X1983` = année d'entrée, pas de diplomation), `ahmed_amin_benjelloun_touimi` (`1991` = doctorat déjà consigné dans `secondary_degree_or_mba`), `hadj_fahim` (pays `FR`/`MA` d'`École du Génie Rural` non confirmé), et `bilal_benhima` / `mohammed_koutit` ramenés à `international_career = false` (études en France sans travail à l'étranger attesté, règle `D-42`).
  4. **Nouvelle modalité `Cotisations`** (`CNSS` `36 460` MDH, `CMR` `35 600` MDH) ajoutée à `VALID_REVENUE_METRICS` et exclue des quartiles industriels `m5_size_effects.csv` au même titre que `Actifs`.

### D-52 : Assainissement structurel (`timing_vs_ceo`, taxonomie `signals.jsonl`, score 12 critères, `not_in_n1_sample`)
- **Décision** :
  1. **`data/institutional_roles.csv`** : ajout de `timing_vs_ceo` (`pre_ceo`, `same_year`, `post_ceo`, `n1_only`, `unknown`) calculé de façon déterministe (`17` `pre_ceo`, `3` `same_year`, `19` `post_ceo`, `5` `n1_only`, `7` `unknown`).
  2. **`data/signals.jsonl`** : canonisation des `126` `signal_type` libres en **12 types canoniques** verrouillés dans `validate_data.py` (`VALID_SIGNAL_TYPES`).
  3. **`data_completeness_score`** : recalibré de `10` à **`12` critères** (ajout de `birth_year` et `graduation_year`) afin de ne plus plafonner à `1,00` lorsque l'âge et la promotion manquent (`moyenne = 0,757`, `61` fiches à `1,00`).
  4. **`comex_n1_public_available`** : remplacement des `222` cellules vides hors périmètre d'audit N-1 par **`not_in_n1_sample`**.
- **Invariants vivants 5M** : `L4_REVENUE_VINTAGE_CORE` maintenu `HARD` pour le MASI actif (`>= 2024`) et `SOFT` pour les 4 actifs hors MASI dont le dernier CA public vérifié est `FY2023` (`longometal_afrique`, `salam_gaz`, `sefamar`, `timar`), acquittés dans `data/invariant_exceptions.json`.










