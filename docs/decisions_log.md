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

