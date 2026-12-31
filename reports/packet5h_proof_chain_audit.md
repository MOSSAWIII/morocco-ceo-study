# Audit forensique profond de la chaîne de preuve (URLs → Contenu → Données) — Task Packet 5H

**Date :** 31 décembre 2026 | **Baseline comparée :** commit `8cc608b` (fin Packet 5G)  
**Périmètre audité :** `companies.csv` (`252`), `individuals.csv` (`593`), `mandates.csv` (`653`), `signals.jsonl` (`206`), soit **`1010` URLs profondes uniques** (dont **`191` PDF**) avant nettoyage et **`1025` URLs profondes uniques** après nettoyage.

---

## 1. Entonnoir de la chaîne de preuve (Baseline `8cc608b`)

Extraction locale du texte HTML et des PDF (PyMuPDF `fitz`, cache local `data/raw/audit_5h_pdfs/` strictement hors Git) sur `1 010` URLs profondes uniques :

| Catégorie HTTP / Contenu | URLs uniques | Part |
|---|---|---|
| `html_ok` | 685 | 67,8 % |
| `pdf_text` | 154 | 15,2 % |
| `waf_blocked` | 111 | 11,0 % |
| `pdf_scanned` | 28 | 2,8 % |
| `html_thin` | 17 | 1,7 % |
| `timeout_or_err` | 9 | 0,9 % |
| `http_5xx_or_4xx` | 3 | 0,3 % |
| `dead_404_410` | 3 | 0,3 % |

*Précision WAF (`fr.wikipedia.org`) :* `46/46` URLs Wikipedia de mandats étaient uniquement bloquées sur un User-Agent Chrome générique ; avec un User-Agent Wikimedia conforme, **`46/46` ont répondu HTTP 200** (`44/46` confirmées nominativement ; les `2` écarts `delta_holding_hadj_fahim_1974_ceo` et `samir_jamal_ba_amer_2004_ceo` ont été corrigés).

### Croisement nominatif initial (`individuals.csv` et `mandates.csv`)
| Verdict | `individuals.csv` (`n=593`) | `mandates.csv` (`n=653`) |
|---|---|---|
| `VERIFIED_NOMINATIVE_MATCH` | 521 | 501 |
| `SOLO_OPAQUE_WAF_TIMEOUT` | 39 | 86 |
| `NOMINATIVE_MISMATCH` | 18 | 28 |
| `UNVERIFIED_OTHER` | 14 | 38 |
| `DEAD_404_410` | 1 | 0 |

---

## 2. Hygiène URL Avant (`8cc608b`) → Après (5H)

| Indicateur d'hygiène URL | Avant (`8cc608b`) | Après (5H) | Invariant bloquant |
|---|---|---|---|
| Pages d'accueil nues (occurrences) | 357 (151 uniq.) | 0 | `#26 URL_PROFONDE_STRICT` / `L1_ALL_URLS_VALID_DEEP` |
| Tokens non-HTTP malformés (`c3794558`, `default`) | 2 | 0 | `#26 URL_PROFONDE_STRICT` / `L1_ALL_URLS_VALID_DEEP` |
| Doublons d'URL intra-cellule | 0 | 0 | `#26 URL_DUPLIQUEE` / `L1_ALL_URLS_VALID_DEEP` |
| Classements génériques dans `individuals.csv` / `mandates.csv` | 12 ind. / 4 mand. | 0 | `L1_NO_GENERIC_RANKING_FOR_PERSON` |
| Annuaires (`kerix`/`charika`/`telecontact`) sur mandats MASI/EEP | 0 (3 dans `companies.csv` corrigées) | 0 | `L2_NO_DIRECTORY_ON_CORE` |
| Liens `HTTP 404` avérés (`mostafa_terrab`, `sofa`, `tractafric`) | 3 | 0 | Audit HTTP 5H |

---

## 3. Audit des causes racines (donnée vs lien) : 66 cas traités (`5H-S1`, `5H-S2`, `5H-S3`)

- **Répartition des verdicts sur `66` cas vérifiés :** `data_confirmed` = **`57`** | `data_error_fixed` = **`5`** | `departed_or_replaced` = **`1`** | `unclear` = **`3`**.
- **Mises à jour de liens :** `48` mandats, `7` entreprises, `6` individus ; `321` homepages retirées directement (+ pages retirées lors de la fusion des cas) et `8` classements génériques purgés des fiches individuelles.

### 3.1 Corrections de données métier (`data_updates`)
| ID | Table | Champ | Modification |
|---|---|---|---|
| `eric_gosse` | `individuals` | `graduation_year` | `` → `1988` |
| `okay_energy_mouhand_outkhouya_ceo` | `mandates` | `exact_title` | `Directeur Général` → `Président-Directeur Général` |
| `taqa_morocco_said_el_mamouni_comex_n1` | `mandates` | `start_date` | `2021-12` → `2021-12-22` |
| `groupe_renault_maroc_mohamed_bachiri_ceo` | `mandates` | `start_date` | `2021-12` → `2021-12-01` |
| `onee_ali_fassi_fihri_2012_ceo` | `mandates` | `notes` | `1er DG de l'ONEE issu de la fusion ONE+ONEP ;` → `1er DG de l'ONEE issu de la fusion ONE+ONEP (à ne pas c` |
| `tanger_med_group_said_elhadi_2003_ceo` | `mandates` | `notes` | `1er président du Directoire de TMSA (lancemen` → `1er président du Directoire de TMSA (2003–30/06/2010, g` |
| `loterie_nationale_mohamed_soulaimani_2012_ceo` | `mandates` | `start_date` | `2012-03` → `2012-03-02` |
| `loterie_nationale_mohamed_soulaimani_2012_ceo` | `mandates` | `notes` | `DG de la SGLN au moins depuis 2012 jusqu'à ja` → `DG de la SGLN (graphie usuelle presse : Mohammed/Mohame` |

### 3.2 Failles majeures résolues (lien ou donnée)
- **`tgcc_meryem_nazih_cherkaoui_comex_n1`** : **toujours active** (la route `tgcc.ma/gouvernance/` était obsolète ; la page officielle live `tgcc.ma/groupe/gouvernance/` la liste explicitement, et elle a signé la convention TGCC–OFPPT du `15/07/2026`).
- **`cfg_bank` (`companies.csv` + 16 mandats)** : le domaine `cfgbank.com` en timeout est remplacé par le miroir officiel AMMC **`DR_CFG BANK_022_2026.pdf`** (identique octet par octet, HTTP 200 SSL strict). **`12/13` `COMEX_N1` confirmés** ; `zineb_baiz` marquée `[AUDIT_5H_UNCLEAR_COMEX]` (absente du ComCo p. 62).
- **`wafa_assurance` (`5/5` `COMEX_N1`)** : absents du PDF financier compressé (`rapport_financier_2025_f_compressed_update.pdf`), mais **5/5 confirmés** sur la page gouvernance live `wafaassurance.ma/fr/compagnie-assurance-maroc/presentation-wafa-assurance`.
- **`cih_bank` (`3/4` `COMEX_N1`)** : **Hayat Mellal**, **Houda Chafil** (promue DGD sept. 2026) et **Meriam Mechahouri** confirmées dans `CIH_Bank_RFA_2025.pdf` / `Rapport_ESG_CIH_2025.pdf` ; **`tarik_charkaoui`** marqué `[AUDIT_5H_UNCLEAR_COMEX]` (absent du CODG à 14 membres, possiblement N-2 sous D. Bennouna).
- **`lesieur_cristal` (`1/2` `COMEX_N1`)** : **`mohamed_el_maalem`** confirmé sur la page live post-juin 2026 ; **`yasmine_tabet_derraz`** marquée `[AUDIT_5H_UNCLEAR_COMEX]` (nommée le `06/05/2025`, mais absente du RFA 2025 p. 59 et de la page live après le remaniement du `10/06/2026`).
- **`onee_ali_fassi_fihri_2012_ceo`** : absence d'homonymie confirmée (1er DG de l'**ONEE** en 2012, distinct d'Ahmed Tazi 1er DG de l'ONE en 1963) ; incohérence interne corrigée (`avril 2012` → `octobre 2012`, Conseil des ministres `04/10/2012`) et lien nécrologique remplacé.
- **`jean_pascal_darriet` (`lydec`)** : mauvais article `fr.le360.ma` (centré sur Youssef Ettazi, ne mentionnant jamais Darriet) remplacé par `archive.challenge.ma` et `leconomiste.com`.
- **`loterie_nationale_mohamed_soulaimani_2012_ceo`** : orthographe presse confirmée **`Mohammed Sulaimani`** (`slug` stable conservé) et `start_date` affinée au **`2012-03-02`**.
- **`onhym`** : `SSLError` remplacé par une dépêche Grade A MAP Express de décembre 2026 (note institutionnelle : dahir/loi n° `56.24` transformant l'ONHYM en **SONHYM**, SA).
- **`disway`, `loterie_nationale`, `mdjs`** : les 3 seuls MASI/EEP de `companies.csv` qui pointaient vers `kerix.net` ont été remplacés par AMMC / Le360 / Médias24.
- **`eric_gosse`** (`c3794558` purgé, **`graduation_year = 1988`**), **`tarik_ameziane_moufaddal`** (`default` purgé), **`taqa_morocco_said_el_mamouni_comex_n1`** (`start_date = 2021-12-22`), **`groupe_renault_maroc_mohamed_bachiri_ceo`** (`start_date = 2021-12-01`), **`okay_energy_mouhand_outkhouya_ceo`** (actif au `14/10/2026`, `Président-Directeur Général`).
- **`samir_jamal_ba_amer_2004_ceo`** : lien Wikipedia générique remplacé par une source profonde nominative déjà présente dans `individuals.csv`.

### 3.3 Réserve transparente : les 3 `COMEX_N1` marqués `[AUDIT_5H_UNCLEAR_COMEX]`
Aucun départ daté n'ayant été publié publiquement, ces 3 mandats restent actifs dans `mandates.csv` (zéro `end_date` inventée), détachés des PDF qui les omettent et signalés explicitement pour révision lors de la publication des RFA 2026 :
- `cih_bank_tarik_charkaoui_comex_n1`
- `lesieur_cristal_yasmine_tabet_derraz_comex_n1`
- `cfg_bank_zineb_baiz_comex_n1`

---

## 4. Nouveaux invariants vivants & quadruple validation

1. **`scripts/validate_data.py` — Contrôle `#26` (`URL_PROFONDE_STRICT` & `URL_DUPLIQUEE`)** : passage de `any(is_deep_url)` à **`all(is_deep_url)`** sur les 3 CSV (`companies.csv`, `individuals.csv`, `mandates.csv`) avec unicité intra-cellule obligatoire.
2. **`tests/test_data_invariants.py`** :
   - **`L1_ALL_URLS_VALID_DEEP` (`HARD`)** : chaque token `;` des 3 CSV doit être une URL `http(s)` profonde valide et unique dans sa cellule.
   - **`L1_NO_GENERIC_RANKING_FOR_PERSON` (`HARD`)** : interdit `les500.ma/classement/`, `maroc1000.net/Ordre-chiffre-d'affaires`, `casablanca-bourse.com/live-market/`, `finances.gov.ma/.../depp.aspx` et `wikipedia.org/wiki/Bourse_de_Casablanca` dans `individuals.csv` et `mandates.csv`.
   - **`L2_NO_DIRECTORY_ON_CORE` (`SOFT`)** : signale tout annuaire (`kerix.net`, `charika.ma`, `telecontact.ma`) sur un mandat `MASI` ou `EEP`.

### Quadruple validation finale
- `python scripts/validate_data.py` : **`STATUT : OK (0 erreur)`** (`100,0 %` liens profonds sur **tous** les tokens des 3 CSV).
- `python scripts/analysis/run_all.py` : **`exit 0`**, `26` tableaux CSV et `reports/packet5_analysis.md` resynchronisés.
- `python scripts/run_invariants.py` : **`STATUT INVARIANTS : OK (0 HARD, 0 SOFT non acquitté)`**.
- `pytest -v tests/test_data_invariants.py` : **`6 passed`**.

*Hygiène dépôt public : `data/raw/` (incluant `data/raw/audit_5h_pdfs/`) reste strictement absent de l'index et de l'historique Git.*
