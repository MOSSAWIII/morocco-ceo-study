# Rapport d'audit forensique profond et durcissement qualité — Task Packet 5B (`morocco-ceo-study`)

**Date d'exécution :** 31 décembre 2026 | **Référence Avant → Après :** commit `15944cd` → Packet 5B (`origin/main`)  
**Dimensions finales :** **252 entreprises** | **593 dirigeants uniques** (+5) | **653 mandats** (+9) | **176 signaux faibles** (+6).

---

## 1. Bilan Avant (`15944cd`) → Après (Packet 5B) sur les 5 chantiers

| Chantier qualité | Avant (`15944cd`) | Après (Packet 5B) | Delta |
|---|---:|---:|---:|
| **1a. Liens profonds `individuals.csv`** | 233/588 (39,6 %) | **592/593 (99,8 %)** | +359 |
| **1b. Liens profonds `mandates.csv`** | 157/644 (24,4 %) | **550/653 (84,2 %)** | +393 |
| **1c. Liens profonds `companies.csv`** | 139/252 (55,2 %) | **238/252 (94,4 %)** | +99 |
| **2. Trous chronologiques ≥ 2 ans (non documentés)** | 7 | **0** (3 documentés) | -7 |
| **3a. Anomalies école / catégorie / pays** | 16 | **0 erreur** (+2 `[ECOLE_NON_CATEGORISEE]` explicites) | -16 |
| **3b. Variantes orthographiques d'écoles unifiées** | 7 familles | **0** | **15 fiches unifiées** |
| **4a. `general_management` CEO 2026 (mandats)** | 74 | **62** | -12 |
| **4b. `general_management` CEO hist. (mandats)** | 96 | **83** | -13 |
| **5a. `CEO courants` sans `start_date`** | 42 | **40** | -2 |
| **5b. Panel `start_date` / `end_date` YYYY-only** | 95 / 15 | **94 / 14** | -1 / -1 |
| **5c. MASI actifs sans CA** | 2 | **1** (`ib_maroc`, suspendue) | -1 (`ennakl_automobiles` `2 120,2` MDH) |

**Vérification HTTP parallèle (`590` nouvelles URLs profondes) :** `544` HTTP 200 OK | `30` WAF/auth (403/405/429) | `9` timeouts | `2` HTTP 406 | **`0` erreur DNS** | **`5` liens `404` détectés et intégralement remplacés/nettoyés**.

**Matrice de reclassement `general_management` (`155` CEO uniques ré-audités) :**

| Nouvelle filière (`dominant_function_pre_ceo`) | Nombre |
|---|---:|
| `KEEP` | **125** |
| `operations_engineering` | **11** |
| `finance_audit` | **5** |
| `strategy_consulting` | **4** |
| `entrepreneur_founder` | **4** |
| `commercial_marketing` | **3** |
| `public_administration` | **2** |
| `legal_hr` | **1** |

---

## 2. Inventaire des problèmes cachés découverts et corrigés

### 2.1 Résolutions des 8 trous chronologiques et des entreprises à début tardif
- **`colorado`** (2013-01-05 -> 2024-03 (farid_berrada -> abed_chagar)) → **`date_fix`** : Following Farid Berrada's death in a plane crash (2013-01-05), Colorado's Board of Directors met on 2013-03-26 and appointed Soleiman Berrada as PCA and Abed Chagar as Directeur Général (moniste_dissocie). Abed Chagar was promoted to Président-Directeur Général in March 2024 following Soleiman Berrada's departure. Thus Abed Chagar's CEO/DG start_date should be 2013-03-26 (not 2024-03), closing the 11-year gap completely. ([source](https://www.colorado.ma/corporate/fr/communiques/communique-de-presse))
- **`marsa_maroc`** (2021-10-07 -> 2023-05-19 (mohammed_abdeljalil -> tarik_el_aroussi)) → **`missing_ceo_found`** : After Mohammed Abdeljalil became Minister of Transport & Logistics (2021-10-07), Saïd Asbaai served as Président du Directoire of Marsa Maroc during the transition (signing both FY2021 accounts in March 2022 and FY2022 accounts in March 2023) until Tarik El Aroussi was appointed by Council of Ministers in May 2023 (Asbaai later became HR Director). ([source](https://www.maritimenews.ma/portuaire-2/10172-un-dividende-de-7-2-mad-pour-action-pour-les-porteurs-du-titre-de-marsa-maroc))
- **`oncf`** (2001-11 -> 2004-07-21 (karim_ghellab -> mohamed_rabie_khlie)) → **`date_fix`** : Karim Ghellab was appointed DG of ONCF in May 2001 and served until November 2002 (when appointed Minister of Equipment & Transport). Mohamed Rabie Khlie served as DG par intérim before being officially confirmed substantive DG by Royal decree on 2004-07-21. Note: lereporter.ma cites 'nov. 2001' as interim start, whereas Wikipedia/massirinvest place Ghellab's exit at Nov 2002 — likely a 1-year typo in the secondary profile or pre-appointment transition. Fixing Ghellab end_date to 2002-11 and adding Khlie interim start 2002-11 closes the gap. ([source](https://www.lereporter.ma/mohamed-rabie-khlie-directeur-general-de-loncf/))
- **`snrt`** (2002-12-11 -> 2005-04 (mohamed_tricha -> faical_laraichi)) → **`missing_ceo_found`** : Mohamed Tricha left RTM in December 2002 upon his appointment as Wali of Oued Ed-Dahab-Lagouira. Faïçal Laraïchi (already Director of TVM since 1999) was appointed Director General of RTM in 2003, before becoming PDG of the newly incorporated SNRT in April 2005. Thus the 2003-2005 period was covered by Laraïchi as DG of RTM (predecessor legal entity to SNRT). ([source](https://lematin.ma/journal/2010/Biographies-des-walis-et-gouverneurs_Noureddine-Boutayeb-wali-nouveau-secretaire-general-du-ministere-de-l-Interieur/129536.html))
- **`sonarges`** (2013 -> 2016-06 (khalil_amine_benabdellah -> abdelkader_roboa)) → **`missing_ceo_found`** : Khalil Amine Benabdellah departed as Président du Directoire of SONARGES in September 2013 amid financial deficits. Karim Aqary (then Secretary General of the Ministry of Youth & Sports) was appointed PDG par intérim in late 2013 and managed the transitional restructuring period until Abdelkader Roboa became Président du Directoire in June 2016. ([source](https://www.lavieeco.com/affaires/la-sonarges-croule-sous-les-difficultes-financieres-27627/))
- **`tanger_med_group`** (2010-06-30 -> 2012-11 (said_elhadi -> ahmed_ammor)) → **`documented_transition`** : Saïd Elhadi transitioned from Président du Directoire to Président du Conseil de Surveillance of TMSA in June 2010 (until Mohamed Hassad succeeded him in May 2012), coinciding with the 2010 decree-law spin-off of TMPA. Ahmed Ammor was officially appointed Président du Directoire of TMSA in November 2012. No distinct interim Président du Directoire name was surfaced in public reporting for 2010-07 to 2012-10; verify against TMSA 2010-2012 annual reports. ([source](https://archive.challenge.ma/ahmed-ammor-a-la-tmsa-2393/))
- **`tanger_med_group`** (2015 -> 2018-04 (ahmed_ammor -> mehdi_tazi_riffi)) → **`date_fix`** : Ahmed Ammor departed TMSA at end-December 2015 to become DG of Groupe Alliances in January 2016. Mehdi Tazi Riffi already appears in official TMSA governance/press reporting as Président du Directoire prior to April 2018 (including 2017 maritime press coverage alongside Fouad Brini, Président du Conseil de Surveillance since January 2014). Mehdi Tazi Riffi's start_date (currently 2018-04) likely understates his actual start between 2016 and late 2017; exact appointment decree/CS date remains to verify in TMSA 2016-2017 annual reports. ([source](https://ledesk.ma/enoff/ahmed-ammor-au-chevet-dalliances-en-janvier-prochain/))
- **`fenie_brossette`** (2019 -> 2022 history) → **`missing_ceo_found`** : Full verified chain from AMMC official communiqués: (1) Abdelmjid Tazlaoui appointed PDG on 2019-01-28 (replacing Tarafa Marouane; 6-month transition mandate; Brahim Chamar confirmed DGD). (2) Abdelmounaim Faouzi appointed PDG on 2019-08-27. (3) Jamal Benyahia appointed PDG on 2022-06-21 upon Faouzi's departure (Faouzi remained board member). ([source](https://www.ammc.ma/sites/default/files/CP_Fenie_brossette_nomination_PDG_0.pdf))

### 2.2 Arbitrages sur les paires de doublons subtils
- **`abdelhak_bennani` vs `abdeslam_bennani`** → **`DISTINCT`** : Abdelhak Bennani (b. 1945, d. 2014-06-05, ESC France) was historic PDG of Wafabank (1976-2004). Abdeslam Bennani (ISCAE) is an active executive at BCP appointed DG Corporate & Investment Banking on 2025-02-27. ([source](https://www.ammc.ma/sites/default/files/CP_BCP_nomination_nouveaux%20directeurs.pdf))
- **`hassan_mounir` vs `moulay_hassan_debbarh_mounir`** → **`DISTINCT`** : Hassan Mounir (EMI Rabat) was DG of Cosumar (2022-04-06 to 2025-09-23, succeeded by Imad Ghammad). Moulay Hassan Debbarh Mounir was longtime DG of Cartier Saada for 31 years (1994 to 2025-12-10, succeeded by Hicham Meziane). ([source](https://fr.hespress.com/442606-imad-ghammad-succede-hassan-mounir-a-la-tete-de-cosumar.html))

### 2.3 Alertes ouvertes résolues (`signals.jsonl`)
- **`vincent_daniault`** (`totalenergies_marketing_maroc`) → **`EXITED_TO_JAMAICA`** : Multiple 2025-2026 Jamaican press and diplomatic reports identify Vincent Daniault as MD/CEO of TotalEnergies Marketing Jamaica. ([source](https://nationwideradiojm.com/fuel-dealers-accuse-totalenergies-jamaica-of-unfair-pricing-practices/))
- **`youssef_chentouf`** (`ficosa_international_maroc`) → **`EXITED_TO_FLUIDRA`** : Presented as Director of Fluidra Manufacturing Morocco at the Official Spanish Chamber of Commerce meeting on 2026-04-22/23. ([source](https://barlamane.com/fr/lequipementier-espagnol-fluidra-demarre-ses-lignes-a-tanger-et-prepare-la-fermeture-dun-site-chinois/))
- **`olla_saleh_mohammad`** (`bgn_energy_maroc`) → **`SUSPECTED_MISATTRIBUTION_NOVO_NORDISK`** : Dr. Olla Saleh Mohammad Alrefai is confirmed General Manager of Novo Nordisk Maroc (Pharma SAS, Casablanca). Zero public web link found between her (or Andrzej Pawel Popkowski) and BGN Energy Maroc. ([source](https://medecinepratique.ma/une-journee-scientifique-denvergure-pour-lancer-le-semaglutide-au-maroc/))
- **`abdelkader_benbekhaled`** (`salam_gaz`) → **`STILL_ACTIVE_NO_EXIT`** : Confirmed active DG of Salam Gaz in recent coverage (HQ relocation to Blvd Ghandi, Nador West Med terminal) and CGEM RSK regional president. ([source](https://www.challenge.ma/salam-gaz-soffre-un-nouveau-siege-a-120-millions-de-dh-321222/))
- **`moulay_mhamed_dounia`** (`cih_bank`) → **`ACTIVE_ORGANIGRAMME_NOT_CODG`** : Listed directly on CIH Bank's official September 2025 organigramme PDF. ([source](https://cihbank.ma/themes/ciht/pdf/organigramme-Sep-2025-vf.pdf))
- **`tarik_charkaoui`** (`cih_bank`) → **`ACTIVE_ORGANIGRAMME_NOT_CODG`** : Listed directly on CIH Bank's official September 2025 organigramme PDF. ([source](https://cihbank.ma/themes/ciht/pdf/organigramme-Sep-2025-vf.pdf))
- **`abdelhakim_agoumi`** (`cih_bank`) → **`TITLE_CHANGED`** : CIH Bank 2025-2026 official ESG and financial disclosures show portfolio shift from Services à la Clientèle et Canaux Alternatifs to DGA Capital Humain. ([source](https://cihbank.ma/sites/default/files/2026-04/Rapport_ESG_CIH_2025.pdf))
- **`abdelaziz_mesnouni`** (`cartier_saada`) → **`DATE_RESOLVED`** : Official AMMC communiqué confirms Board met 2026-10-22, appointment effective 2026-10-23, ratified by AGO 2026-12-07. ([source](https://www.ammc.ma/sites/default/files/CP_Cartier%20Saada_Gouvernance.pdf))
- **`fabrice_bonatti`** (`sbm`) → **`DUPLICATE_EMPLOYER_STRING`** : Confirmed directly in input dataset; no additional SOBRAGA entity distinct from SOBRAGA (Gabon). ([source](https://www.boissons-maroc.com/wp-content/uploads/2025/06/SBM-CA-2025.06.25-CP-post-CA.pdf))

### 2.4 Autres corrections structurelles appliquées (journal complet)

- ADDED mandate marsa_maroc_said_asbaai_2021_ceo (marsa_maroc, said_asbaai, 2021-10..2023-05-19)
- ADDED mandate sonarges_karim_aqary_2013_ceo (sonarges, karim_aqary, 2013-09..2016-06)
- ADDED mandate auto_nejma_zakaria_hakam_1999_ceo (auto_nejma, zakaria_hakam, 1999..2006)
- ADDED mandate sonasid_said_elhadi_1998_ceo (sonasid, said_elhadi, 1998..2003)
- ADDED mandate sonasid_abdelouahab_ben_sari_2003_ceo (sonasid, abdelouahab_ben_sari, 2003..2006)
- ADDED mandate maroc_leasing_ali_harraj_2002_ceo (maroc_leasing, ali_harraj, 2002-02..2009-05)
- ADDED mandate cmt_driss_traki_2004_ceo (cmt, driss_traki, 2004..2008)
- ADDED mandate risma_jean_robert_reznik_2000_ceo (risma, jean_robert_reznik, 2000..2006-04-06)
- ADDED mandate risma_jean_luc_motot_2006_ceo (risma, jean_luc_motot, 2006-04-06..2010-04)
- SKIPPED external mandate fluidra_manufacturing_morocco_youssef_chentouf_ceo (company fluidra_manufacturing_morocco not in universe)
- FIXED colorado_abed_chagar_ceo start_date: '2024-03' -> '2013-03-26'
- FIXED oncf_karim_ghellab_1999_ceo end_date: '2001-11' -> '2002-11'
- FIXED snrt_faical_laraichi_ceo start_date: '2005-04' -> '2003'
- FIXED tanger_med_group_ahmed_ammor_2012_ceo end_date: '2015' -> '2015-12'
- FIXED centrale_danone_imad_bakkali_ceo exact_title: 'Directeur Général' -> 'Président-Directeur Général'
- FIXED cih_bank_abdelhakim_agoumi_comex_n1 exact_title: 'Directeur Général Adjoint, Services à la Clientèle et Canaux Alternatifs' -> 'Directeur Général Adjoint en charge du Capital Humain'
- CLOSED vincent_daniault at totalenergies_marketing_maroc (moved to Jamaica 2025-2026)
- CLOSED youssef_chentouf at ficosa_international_maroc (moved to Fluidra 2026; [DIRIGEANT_NON_PUBLIC])
- COMPANY ib_maroc governance_structure: 'moniste_dissocie' -> 'moniste_cumule'
- COMPANY richbond_group governance_structure: 'moniste_cumule' -> 'moniste_dissocie'
- COMPANY ennakl_automobiles revenue_mad_millions: '' -> '2120.2'
- COMPANY ennakl_automobiles revenue_metric_type: '' -> 'CA'
- COMPANY ennakl_automobiles revenue_year: '' -> '2025'
- COMPANY ib_maroc notes: 'Ticker IBC ; cap 0,02 Md MAD ; Aucun CA officiel publié pour 2024 et 2025 (difficultés financières, procédures judiciaires et suspension de communication financière depuis le S1 2023).' -> 'Ticker IBC ; cap 0,02 Md MAD ; Aucun CA officiel publié pour 2024 et 2025 (activité et communication financière suspendues depuis S1 2023 ; CA = 0,0 MDH en FY2022 et S1 2023 selon les derniers états financiers publiés fin oct. 2023 dans l'attente des procédures judiciaires / BOA).'
- INDIVIDUAL fabrice_bonatti prior_key_employers updated: Remove duplicate 'SOBRAGA' entry (previously 'Groupe Castel;SOBRAGA (Gabon);SOBR
- INDIVIDUAL youssef_chentouf prior_key_employers updated: Former GM of Ficosa International Maroc; now Director of Fluidra Manufacturing M
- INDIVIDUAL olla_saleh_mohammad notes updated: Flag probable cross-row attribution error between Novo Nordisk Pharma SAS and BG
- SCHOOL anas_sefrioui -> Autodidacte | other_or_self_taught | MA
- SCHOOL badr_lahmoudi -> ENSMR (ex-ENIM) | ma_grande_ecole_ing | MA
- SCHOOL el_hachmi_boutgueray -> Autodidacte | other_or_self_taught | MA
- SCHOOL francis_savoye -> Université française non précisée (Maîtrise sciences économiques) | fr_university | FR
- SCHOOL hadj_fahim -> École du Génie Rural | unknown | unknown
- SCHOOL karima_melouane -> Université de Perpignan | fr_university | FR
- SCHOOL laurent_dupuch -> Télécom SudParis (ex-INT) | fr_grande_ecole_ing | FR
- SCHOOL mohamed_amine -> Institut supérieur industriel de Charleroi | intl_europe_other | BE
- SCHOOL mohammed_yousfi -> EMI Rabat | ma_grande_ecole_ing | MA
- SCHOOL philippe_dumel -> Mines Saint-Étienne | fr_grande_ecole_ing | FR
- SCHOOL rachid_mohammadi -> École américaine non précisée (diplôme ingénieur) | intl_north_america | US
- SCHOOL rita_maria_zniber -> Autodidacte | other_or_self_taught | MA
- SCHOOL robert_engel -> RWTH Aachen (École Polytechnique de Aachen) | intl_europe_other | DE
- SCHOOL younes_el_aouad -> BTS public (MA) + Master commerce & marketing (école non précisée) | unknown | MA
- START_DATE sofa_rachid_assakour_ceo -> 2024-11-07

---

## 3. Test d'impact sur les résultats du Packet 5 (`15944cd` → Packet 5B)

*(Recalcul complet via `python scripts/analysis/run_all.py` après durcissement.)*

### 3.1 Duel actionnariat vs secteur & tendances longitudinales 2000–2026

| Indicateur | Avant (`15944cd`) | Après (Packet 5B) | Conclusion |
|---|---:|---:|---|
| Actionnariat domine (nb / 9 variables) | 5/9 | **5/9** | Stable |
| `ma_ge` trend plein (OR/déc., `p cluster`) | 1,69 (`0,00309`) | **1,71 (`0,00172`)** | Robuste |
| `ma_ge` trend périm. const. (OR/déc., `p cluster`) | 1,5 (`0,02735`) | **1,5 (`0,02142`)** | Robuste |
| `cons_ib` trend plein (OR/déc., `p cluster`) | 1,49 (`0,00247`) | **1,48 (`0,0024`)** | Robuste |
| `fr_ge` trend plein (CA `p`, `p cluster`) | 0,01153 / `0,08178` | **0,00612 / `0,06091`** | Fragile confirmé |

### 3.2 Survie Kaplan-Meier & log-rank (médiane en années)

| Segment (`entrants_2000_plus` / `all_dated_panel`) | Avant (`15944cd`) | Après (Packet 5B) |
|---|---:|---:|
| `ALL` (tous datés) | 7,09 | **7,07** |
| `listed_private` (entrants ≥ 2000) | 7,09 | **7,09** |
| `eep_public` (entrants ≥ 2000) | 6,63 | **6,61** |
| `foreign_subsidiary` (entrants ≥ 2000) | 3,75 | **3,96** |
| Log-rank 4 modes accession (entrants ≥ 2000, `chi2` / `p`) | 42,483 / `0,0` | **41,818 / `0,0`** |
| Log-rank `listed_private` vs `eep_public` (≥ 2000, `p`) | `0,75145` | **`0,61341`** |

### 3.3 Dernière marche N-1 → CEO (Firth Spec A, genre, HHI écoles)

| Paramètre | Avant (`15944cd`) | Après (Packet 5B) |
|---|---:|---:|
| Firth `ma_ge` (OR, `p PLRT`) | 0,14 (`0,00763`) | **0,14 (`0,00763`)** |
| Firth `cons_stint` (OR, `p PLRT`) | 0,22 (`0,00371`) | **0,22 (`0,00371`)** |
| Firth `fn_legal_hr` (OR, `p PLRT`) | 0,11 (`0,03088`) | **0,11 (`0,03088`)** |
| Contrefactuel genre MASI (part attendue %) | 12,3 % | **13,7 %** |
| HHI écoles `Panel_2000_2007` → `Panel_2021_2026` | 511,0 → 718,0 | **530,0 → 679,0** |

---

## 4. Validation finale (19 contrôles durcis)

```text
=== VALIDATION MOROCCO-CEO-STUDY ===
companies.csv   : 252 lignes (panel 2000-2026 : 146, échantillon N-1 : 25)
individuals.csv : 593 dirigeants uniques
mandates.csv    : 653 mandats (228 CEO courants 2026 + 266 CEO historiques 2000-2025 + 158 COMEX_N1 courants)
signals.jsonl   : 176 signaux
Liens profonds  : companies=238/252 (94.4%) | individuals=592/593 (99.8%) | mandates=550/653 (84.2%)

AVERTISSEMENTS (10) :
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'adil_boutaleb' vs 'aziz_boutaleb'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'amine_lahbichi' vs 'amine_lahrichi'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_amimi' vs 'mohamed_amine'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chafiq' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chami' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'noureddine_rais' vs 'noureddine_sail'
  [WARN] [COUVERTURE CEO] (agence_bouregreg) sans mandat courant — documenté dans notes
  [WARN] [COUVERTURE CEO] (ficosa_international_maroc) sans mandat courant — documenté dans notes

STATUT : OK (0 erreur)
```

- `git ls-files data/raw/` et `git log --all --stat -- data/raw` : **vides**.
