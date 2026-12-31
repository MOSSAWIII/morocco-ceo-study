# Rapport — Task Packet 5M : Collecte open-web de fond et assainissement structurel

Baseline : commit **`a58aa76`** (`origin/main`).
Méthode : **5 sous-agents de collecte open-web multilingue en parallèle** (`5M-1` à `5M-5`, sources publiques Grade A/B FR/AR/EN/ES/DE/IT/TR/JA/NL + scan local des PDF AMMC `data/raw/`), fusion déterministe stricte (`0` rejet, URLs profondes obligatoires, zéro estimation), puis assainissement structurel (`D-50` à `D-52`).

---

## 1. Bilan chiffré Avant (`a58aa76`) → Après (Packet 5M)

| Indicateur | Avant (`a58aa76`) | Après (5M) | Delta |
|---|---:|---:|---:|
| Écoles `unknown` (`individuals.csv`, `n=593`) | `154` (`26,0 %`) | **`137`** (`23,1 %`) | **`-17`** |
| `birth_year` renseigné | `188` (`31,7 %`) | **`244`** (`41,1 %`) | **`+56`** |
| `graduation_year` renseigné | `116` (`19,6 %`) | **`151`** (`25,5 %`) | **`+35`** |
| Au moins un des deux (`birth_year` ou `graduation_year`) | `261` (`44,0 %`) | **`317`** (`53,5 %`) | **`+56`** |
| Entreprises actives sans revenus (`companies.csv`, `n=231`) | `47` (`20,3 %`) | **`28`** (`12,1 %`) | **`-19`** |
| Entreprises historiques sans gouvernance (`n=21`) | `20` | **`0`** | **`-20`** (`100 %` complet) |
| `start_date` manquantes — `CEO` | `38` | `38` | `0` (aucune estimation) |
| `start_date` manquantes — `COMEX_N1` | `65` | **`46`** | **`-19`** |
| `accession_mode` manquants — `CEO` | `16` | **`13`** | **`-3`** |
| `start_year` manquants — `institutional_roles.csv` | `8` | `8` | `0` (années attestées documentées) |
| `comex_n1_public_available` vides | `222` | **`0`** | **`-222`** (`not_in_n1_sample`) |
| Types distincts dans `signals.jsonl` (`208` lignes) | `126` | **`12`** | **`-114`** (taxonomie fermée) |
| Score `data_completeness_score` (recalibré `10 → 12` critères) | plafonné sur 10 critères | **moyenne `0,756`** (`60` fiches à `1,00`) | recalibré |

Bonus collectés : `+9` flags binaires de carrière, `+3` `prior_key_employers`, `+1` nationalité, `15` marqueurs `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` retirés après vérification.

---

## 2. Détail par priorité de collecte

### A. Écoles `unknown` (`154 → 137`)
| Strate | Avant | Après |
|---|---:|---:|
| `1_CEO_MASI_2026` | `11` | **`10`** (`redouan_bayed` → Paris VI via `M2M1.pdf`) |
| `2_CEO_EEP_2026` | `6` | **`5`** (`abdellah_ilhami` → École Nationale des Ingénieurs de Casablanca, `1971`/`1994`, presse arabe) |
| `3_COMEX_N1` | `40` | **`38`** (`badreddine_idrissi_sbai` → AUI `2001`, `hassan_agurich` → EMI Rabat `1990`) |
| `4_CEO_HIST_PANEL` | `51` | **`38`** (`-13` vérifiés : `jamal_ba_amer`, `bilal_benhima`, `philippe_lelarge`, `joel_sibrac`, `younes_benboujida`, `jacques_ponty`, `jaouad_kettani`, etc.) |
| `5_CEO_NONMASI_foreign_subsidiary` | `15` | `15` (opacité open-web confirmée sans LinkedIn authentifié) |
| `5_CEO_NONMASI_unlisted_family` | `25` | `25` (idem) |
| `5_CEO_NONMASI_mutual` / `mixed` / `other` | `6` | `6` |

### B. Couverture générationnelle (`birth_year` / `graduation_year`)
| Strate | `birth_year` | `graduation_year` | Au moins un des deux |
|---|---:|---:|---:|
| `1_CEO_MASI_2026` | `28 → 39` | `32 → 36` | `46 → 53` (`+7`) |
| `2_CEO_EEP_2026` | `16 → 17` | `18 → 20` | `23 → 24` (`+1`) |
| `3_COMEX_N1` | `42 → 51` | `44 → 48` | `75 → 79` (`+4`) |
| `4_CEO_HIST_PANEL` | `87 → 111` | `5 → 25` | **`89 → 123` (`+34`)** |
| `5_CEO_NONMASI_foreign_subsidiary` | `3 → 6` | `10 → 14` | `13 → 16` (`+3`) |
| `5_CEO_NONMASI_unlisted_family` | `11 → 18` | `7 → 8` | `14 → 20` (`+6`) |
| `5_CEO_NONMASI_mutual_or_cooperative` | `1 → 2` | `0 → 0` | `1 → 2` (`+1`) |

### C. Revenus d'entreprises actives (`47 → 28` manquants)
- `foreign_subsidiary` : **`4 → 0`** (`100 %` couvert)
- `mutual_or_cooperative` : **`1 → 0`** (`copag` `9 130` MDH FY2025)
- `eep_public` : **`19 → 12`** (`cnss` `36 460` et `cmr` `35 600` en nouvelle modalité `Cotisations`, `atlantic_re` `4 039` Primes, `fonds_mohammed_vi` `15 000` Actifs, `madaef` `4 206`, `srm_fes_meknes` `2 900`, `srm_souss_massa` `4 170`)
- `unlisted_family` : **`22 → 15`** (`safari_group` `10 000`, `anouar_invest` `7 000`, `azura_group` `5 500`, `la_marocaine_vie` `2 500`, `salam_gaz` `4 900`, `ingelec`, `sefamar`)
- `listed_private` : `1 → 1` (`ib_maroc`, non publié à la date de collecte).
- **Transparence millésimes** : `10` FY2025, `5` FY2024 et `4` FY2023 hors MASI (`longometal_afrique`, `salam_gaz`, `sefamar`, `timar`) enregistrés en exceptions `SOFT` dans `data/invariant_exceptions.json` (derniers comptes publics vérifiés).

### D. Contrôles anti-homonymie et corrections de fond
- **`ali_berbich` (`zalar_holding`)** : correction majeure Grade A (`NI_EO_Zalagh_035_2014.pdf` p. 66) — **`ESTP Paris`** (`fr_grande_ecole_ing`, `FR`) + `MBA Finance, Columbia University`, remplaçant `IAV Hassan II` non sourcé (`birth_year = 1972`).
- **`aziz_cherkaoui` (`salafin`)** : `birth_year = 1969` rejeté par notre invariant `L1_GRAD_MINUS_BIRTH` (incompatible avec `DEUG Reims 1984` / `Maîtrise Grenoble 1987`), remis à `""`.
- **Symétrie `D-42`** : `bilal_benhima` et `mohammed_koutit` basculés à `international_career = false` (études en France sans travail à l'étranger attesté).
- **Rejets homonymes documentés** : `kenza_tazi`, `youssef_hbabi` (ISCAE = `Tariq Makram` p. 46 du RFA Sonasid), `omar_el_harti`, `redouane_lachgar`, `mohamed_wakrim`, `mohamed_lahlou`, `olivier_puech`, `abdelouahed_el_alami`.

---

## 3. Assainissement structurel (Cible 6)
1. **`data/institutional_roles.csv`** : nouvelle colonne `timing_vs_ceo` (`post_ceo=19`, `pre_ceo=17`, `unknown=7`, `n1_only=5`, `same_year=3`), validée dans `validate_data.py` et `tests/test_data_invariants.py`.
2. **`data/signals.jsonl`** : `126` `signal_type` libres canonisés vers **12 types fermés** (`ownership_ma_change=42`, `leadership_transition=42`, `data_quality_fix=41`, `governance_change=29`, `n1_pipeline_event=26`, `data_gap_opacity=11`, `methodology_note=6`, `short_interim_excluded=4`, `revolving_door=4`, `sector_macro_trend=1`, `institutional_role=1`, `board_interlock=1`).
3. **`data_completeness_score`** : recalibré sur **`12` critères** (incluant `birth_year` et `graduation_year`).
4. **`comex_n1_public_available`** : `222` cellules vides remplacées par `not_in_n1_sample`.
5. **Modalité `Cotisations`** ajoutée à `VALID_REVENUE_METRICS` et exclue des quartiles industriels `m5_size_effects.csv` au même titre que `Actifs`.

---

## 4. Impact sur les résultats clés (recalcul `run_all.py`)

### 1. Découverte majeure — Le surcoût d'âge féminin s'atténue nettement
Avec **`+38` managers supplémentaires dans l'échantillon M3** (`n = 143 → 181`, `+26,6 %`), le coefficient `is_female` dans `m7_women_age_premium_decomposition.csv` passe de **`+4,82` ans (`p = 0,033`)** à **`+2,80` ans (`p = 0,183`, non significatif à 5 %)**. C'est l'apport scientifique le plus fort de cette collecte open-web.

### 2. Vieillissement managérial (`m6_ipw_aging_robustness.csv`, `n = 181 / 290`)
- Couverture générationnelle par cohorte : `2000-2007` **`71,4 %`** (`60/84`), `2008-2015` **`74,0 %`** (`57/77`), `2016-2020` **`53,1 %`** (`26/49`), `2021-2026` **`47,5 %`** (`38/80`).
- **Non pondéré (`n = 181`)** : `M1 = +1,834` ans/déc. (`p = 0,019`), `M2 = +1,762` (`p = 0,026`), `M3 = +1,978` (`p = 0,021`).
- **IPW stabilisé** : `M1 = +1,563` (`p = 0,061`), `M2 = +1,466` (`p = 0,080`), `M3 = +1,568` (`p = 0,084`).
- **Point de bascule MNAR** : **`δ* = -6,00` ans** (au lieu de `-6,75`).

### 3. Passage `COMEX_N1 → CEO` (`m3_firth_and_lpm_models.csv`, `specA_top25_matched`, `n = 124`)
Les trois filtres structurels demeurent **hautement significatifs** :
- `ma_ge` : **`OR = 0,13`** (`p PLRT = 0,0051`)
- `cons_stint` : **`OR = 0,15`** (`p PLRT = 0,0012`)
- `fn_legal_hr` : **`OR = 0,10`** (`p PLRT = 0,0227`)
- `female_f` : `OR = 0,40` (`p PLRT = 0,1113`)

---

## 5. Validations finales et notebooks
- `python scripts/validate_data.py` : **`OK (0 erreur)`** (`100,0 %` liens profonds sur les 3 tables, `signals.jsonl` verrouillé sur 12 types).
- `python scripts/analysis/run_all.py` : **`34` CSV + `reports/packet5_analysis.md` (`787` lignes)**.
- `python scripts/run_invariants.py` : **`OK (0 HARD, 0 SOFT non acquitté)`**.
- `pytest -v tests/test_data_invariants.py` : **`6 passed`**.
- **7 notebooks (`00_` à `06_`) ré-exécutés** de bout en bout via `nbclient` (`0` erreur, `0` `stderr`, **23 PNG**, correction du chevauchement du label genre `529 (89.2%)` dans `00_eda_brut_exploration.ipynb`).
