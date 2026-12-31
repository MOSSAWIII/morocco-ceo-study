# Rapport d'enrichissement multi-canaux — Task Packet 4C (`morocco-ceo-study`)

**Date de référence :** 31 décembre 2026  
**Référence Avant → Après :** commit `deed04b` → Packet 4C (`origin/main`)  
**Base cumulée après Packet 4C :** **252 entreprises** | **588 dirigeants uniques** | **644 mandats** (`229` CEO courants + `256` CEO historiques + `159` `COMEX_N1` courants) | **170 signaux faibles** (+20).

---

## 1. Bilan par groupe (Avant `deed04b` → Après Packet 4C) et cibles

| Groupe | Avant (`deed04b`) | Après (Packet 4C) | Gain (n / pp) | Complétude 10 / 8 (Avant → Après) | Cible vs Réalisé |
|---|---:|---:|---:|---:|---|
| **`CEO Top 25 MASI`** | 24/25 (96,0 %) | **25/25 (100,0 %)** | +1 (+4,0 pp) | 0,98 / 0,98 → **1,00 / 0,99** | ≥ 95 % — **Atteint (100 %)** |
| `CEO MASI 2026` (complet) | 68/79 (86,1 %) | **69/79 (87,3 %)** | +1 (+1,2 pp) | 0,92 / 0,90 → **0,92 / 0,90** | ≥ 95 % — **Non atteint (87,3 %)** |
| `EEP 2026` (`eep_public`) | 34/40 (85,0 %) | **34/40 (85,0 %)** | +0 (+0,0 pp) | 0,92 / 0,90 → **0,92 / 0,90** | ≥ 95 % — **Non atteint (85,0 %)** |
| `COMEX_N1` (Top 25 MASI) | 112/159 (70,4 %) | **119/159 (74,8 %)** | +7 (+4,4 pp) | 0,78 / 0,79 → **0,80 / 0,82** | ≥ 85 % — **Non atteint (74,8 %)** |
| `foreign_subsidiary` 2026 | 36/54 (66,7 %) | **37/54 (68,5 %)** | +1 (+1,8 pp) | 0,66 / 0,64 → **0,66 / 0,65** | — |
| `unlisted_family` 2026 | 34/59 (57,6 %) | **34/59 (57,6 %)** | +0 (+0,0 pp) | 0,68 / 0,66 → **0,68 / 0,66** | — |
| `listed_private` 2026 | 55/64 (85,9 %) | **56/64 (87,5 %)** | +1 (+1,6 pp) | 0,91 / 0,89 → **0,92 / 0,90** | — |
| `mixed_state_private` 2026 | 1/3 (33,3 %) | **1/3 (33,3 %)** | +0 (+0,0 pp) | 0,60 / 0,54 → **0,60 / 0,54** | — |
| `mutual_or_cooperative` 2026 | 2/4 (50,0 %) | **2/4 (50,0 %)** | +0 (+0,0 pp) | 0,62 / 0,62 → **0,62 / 0,62** | — |
| `CEO 2026` (tous régimes) | 159/221 (71,9 %) | **161/221 (72,9 %)** | +2 (+1,0 pp) | 0,78 / 0,76 → **0,78 / 0,76** | — |
| `CEO historiques 2000–2025` | 171/222 (77,0 %) | **174/222 (78,4 %)** | +3 (+1,4 pp) | 0,89 / 0,87 → **0,90 / 0,87** | — |
| **Ensemble base (unique)** | 428/588 (72,8 %) | **440/588 (74,8 %)** | +12 (+2,0 pp) | 0,82 / 0,80 → **0,83 / 0,81** | — |

**Indicateurs complémentaires :** `CEO courants 2026` sans `start_date` : `45` → **`42`** (`-3`) | `birth_year` renseignés : `141` → **`142`** (+1) | `[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO]` : `157` → **`145`** (**-12 levés**) | `prior_key_employers` enrichis : **+21** fiches (`0` auto-référence D-25).

---

## 2. Rendement par canal de découverte (nouveaux canaux Packet 4C)

| Canal (`discovery_channel`) | Écoles débloquées | `birth_year` | `start_date` | `end_date` | `prior_key_employers` enrichis | Tags `[NEGATIVE_CONFIRMATION]` levés |
|---|---:|---:|---:|---:|---:|---:|
| `pdf_ammc` | **7** | 0 | 8 | 0 | 6 | 7 |
| `public_profiles_alumni` | **5** | 0 | 3 | 1 | 10 | 5 |
| `arabic_press` | **0** | 1 | 2 | 0 | 4 | 0 |
| `european_registries_wayback` | **0** | 0 | 0 | 0 | 1 | 0 |

**Liste des 12 nouvelles écoles vérifiées (Grades A/B uniquement) :**

| Dirigeant | Entreprise | Grade | Canal | École normalisée | Catégorie |
|---|---|---:|---|---|---|
| **M'hamed Kabbaj** (`m_hamed_kabbaj`) | `sgtm` | **A** | `pdf_ammc` | `ESTP Paris` | `fr_grande_ecole_ing` |
| **Lorraine Laabi** (`lorraine_laabi`) | `alliances` | **A** | `pdf_ammc` | `ESSEC Business School` | `fr_grande_ecole_com` |
| **Mohamed Lahlou** (`mohamed_lahlou_alliances`) | `alliances` | **A** | `pdf_ammc` | `ISCAE` | `ma_grande_ecole_com` |
| **Noreddine Belkhati** (`noreddine_belkhati`) | `alliances` | **A** | `pdf_ammc` | `Université Paris XII` | `fr_university` |
| **Abdelhamid Chafai El Alaoui** (`abdelhamid_chafai_el_alaoui`) | `cosumar` | **A** | `pdf_ammc` | `EMI Rabat` | `ma_grande_ecole_ing` |
| **Issam Mghabbar** (`issam_mghabbar`) | `cfg_bank` | **B** | `public_profiles_alumni` | `ENSIIE (ex-IIE Évry)` | `fr_grande_ecole_ing` |
| **Mounir Lahlou** (`mounir_lahlou`) | `cih_bank` | **A** | `pdf_ammc` | `ISEN Lille` | `fr_grande_ecole_ing` |
| **Tobias Ostermann** (`tobias_ostermann`) | `ciments_du_maroc` | **B** | `public_profiles_alumni` | `Hochschule für Wirtschaft und Recht Berlin` | `intl_europe_other` |
| **Ahmed Zinoun** (`ahmed_zinoun`) | `atlantic_re` | **A** | `public_profiles_alumni` | `IAE Lille (Université de Lille)` | `fr_university` |
| **Nabil Kerdoudi** (`nabil_kerdoudi`) | `cgi` | **A** | `pdf_ammc` | `ISCAE` | `ma_grande_ecole_com` |
| **Mustapha Benali** (`mustapha_benali`) | `soread_2m` | **B** | `public_profiles_alumni` | `Mines Paris` | `fr_grande_ecole_ing` |
| **Med Yacine Menjili** (`med_yacine_menjili`) | `bb_energy_morocco` | **B** | `public_profiles_alumni` | `CNAM` | `fr_university` |

**Inventaire des PDF locaux (`data/raw/ammc_pdfs/`, strictement ignoré par Git) :** **46** documents suivis, dont **35** PDF complets et parsés localement via PyMuPDF (`fitz`).

| Société | Fichier local | Pages | Statut |
|---|---|---:|---|
| `` | `akdital_rfa_2024.pdf (86p, complete — dirigeants p.36)` | 0 | `parsed` |
| `` | `alm_rfa_2025.pdf (56p, complete — checked for Hind Dinia)` | 0 | `parsed` |
| `` | `auto_nejma_rfa_2024.pdf (complete — ComDir p.38)` | 0 | `parsed` |
| `` | `auto_nejma_rfa_2025.pdf (122p, complete — ComDir p.38)` | 0 | `parsed` |
| `` | `bcp_rfa_2024.pdf (128p, complete — no hit for Othmane Tajeddine)` | 0 | `parsed` |
| `` | `cfg_bank_dr_2023.pdf (269p, complete — ComCo p.66)` | 0 | `parsed` |
| `` | `cfg_bank_dr_2024_v2.pdf (260p, complete — ComCo p.61)` | 0 | `parsed` |
| `` | `cfg_bank_dr_2025_aug2026.pdf (263p, complete — ComCo p.62)` | 0 | `parsed` |
| `` | `cih_bank_dr_2025_2026.pdf (235p, complete — DR_CIH_011_2026.pdf, dirigeants p.63 & bio Mounir Lahlou p.68)` | 0 | `parsed` |
| `` | `cih_bank_rfa_2025.pdf (182p, complete — CODG p.121)` | 0 | `parsed` |
| `` | `cimar_rfa_2025.pdf (80p, complete — ComDir p.34)` | 0 | `parsed` |
| `` | `holcim_rfa_2025.pdf (100p, complete — COMDIR p.51)` | 0 | `parsed` |
| `` | `lesieur_cristal_rfa_2025.pdf (92p, complete — p.47 & CP p.60)` | 0 | `parsed` |
| `` | `taqa_morocco_rfa_2024.pdf (112p, complete — directoire p.70)` | 0 | `parsed` |
| `` | `wafa_assurance_rfa_2025.pdf (154p, complete — nominations p.62 & p.82)` | 0 | `parsed` |
| `afric_industries` | `afric_rfa_2025_wp.pdf` | 46 | `parsed` |
| `agma` | `agma_rfa_2025.pdf` | 17 | `parsed` |
| `aluminium_du_maroc` | `alm_rfa_2025.pdf` | 56 | `parsed` |
| `anp_for_amdl_mohammed_yousfi` | `anp_ni_eo_2017.pdf` | 244 | `parsed` |
| `balima` | `balima_ra_2024.pdf` | 40 | `parsed` |
| `balima` | `balima_rfa_2025_wp.pdf` | 97 | `parsed` |
| `cgi` | `cgi_ni_opr_2015.pdf` | 398 | `parsed` |
| `involys` | `involys_gov_2024.pdf` | 1 | `parsed` |
| `involys` | `involys_gov_2025.pdf` | 1 | `parsed` |
| `involys` | `involys_rfa_2024.pdf` | 76 | `parsed` |
| `involys` | `involys_rfa_2025.pdf` | 78 | `parsed` |
| `newrest_maroc_services` | `newrest_rapport_2024_25.pdf` | 48 | `parsed` |
| `promopharm` | `promopharm_rfa_2025.pdf` | 27 | `parsed` |
| `sbm` | `sbm_rfa_2024.pdf` | 74 | `parsed` |
| `sbm` | `sbm_rfa_2025.pdf` | 83 | `parsed` |
| `sgtm` | `sgtm_dr_2025.pdf` | 323 | `parsed` |
| `sgtm` | `sgtm_no_ipo_2025.pdf` | 65 | `parsed` |
| `stokvis_nord_afrique` | `stokvis_cp_ca_2026_07.pdf` | 1 | `parsed` |
| `stokvis_nord_afrique` | `stokvis_rfa_2025.pdf` | 62 | `parsed` |
| `timar` | `timar_cp_deces_ptca.pdf` | 1 | `parsed` |

---

## 3. Détail `COMEX_N1` par émetteur du Top 25 MASI (Avant `deed04b` → Après Packet 4C)

*(Les 8 émetteurs initialement `< 70 %` sont marqués d'un astérisque `*`.)*

| Société | Écoles connues (Avant → Après) | % Avant → Après | Score 10 / 8 (Avant → Après) |
|---|---:|---:|---:|
| `addoha` | 5/5 → **5/5** | 100,0 % → **100,0 %** | 0,90 / 0,93 → **0,90 / 0,93** |
| `akdital` | 3/4 → **3/4** | 75,0 % → **75,0 %** | 0,90 / 0,91 → **0,90 / 0,91** |
| `alliances` * | 3/7 → **6/7** | 42,9 % → **85,7 %** | 0,54 / 0,55 → **0,87 / 0,88** |
| `attijariwafa_bank` | 7/7 → **7/7** | 100,0 % → **100,0 %** | 0,89 / 0,86 → **0,89 / 0,86** |
| `auto_nejma` * | 5/8 → **5/8** | 62,5 % → **62,5 %** | 0,72 / 0,77 → **0,74 / 0,77** |
| `bank_of_africa` | 3/3 → **3/3** | 100,0 % → **100,0 %** | 1,00 / 1,00 → **1,00 / 1,00** |
| `bcp` | 3/4 → **3/4** | 75,0 % → **75,0 %** | 0,85 / 0,81 → **0,85 / 0,81** |
| `bmci` | 2/2 → **2/2** | 100,0 % → **100,0 %** | 1,00 / 1,00 → **1,00 / 1,00** |
| `cfg_bank` * | 10/15 → **11/15** | 66,7 % → **73,3 %** | 0,81 / 0,82 → **0,84 / 0,85** |
| `cih_bank` * | 7/11 → **8/11** | 63,6 % → **72,7 %** | 0,70 / 0,70 → **0,73 / 0,74** |
| `ciments_du_maroc` | 5/6 → **6/6** | 83,3 % → **100,0 %** | 0,95 / 0,94 → **1,00 / 1,00** |
| `cosumar` * | 1/11 → **2/11** | 9,1 % → **18,2 %** | 0,35 / 0,35 → **0,40 / 0,40** |
| `credit_du_maroc` | 3/3 → **3/3** | 100,0 % → **100,0 %** | 0,97 / 0,96 → **0,97 / 0,96** |
| `holcim_maroc` | 5/6 → **5/6** | 83,3 % → **83,3 %** | 0,67 / 0,67 → **0,67 / 0,67** |
| `lesieur_cristal` * | 4/7 → **4/7** | 57,1 % → **57,1 %** | 0,80 / 0,79 → **0,80 / 0,79** |
| `managem` | 7/7 → **7/7** | 100,0 % → **100,0 %** | 0,93 / 1,00 → **0,93 / 1,00** |
| `maroc_telecom` | 5/5 → **5/5** | 100,0 % → **100,0 %** | 0,86 / 0,93 → **0,86 / 0,93** |
| `marsa_maroc` | 6/7 → **6/7** | 85,7 % → **85,7 %** | 0,86 / 0,95 → **0,86 / 0,95** |
| `sgtm` | 3/3 → **3/3** | 100,0 % → **100,0 %** | 1,00 / 1,00 → **1,00 / 1,00** |
| `sonasid` * | 1/7 → **1/7** | 14,3 % → **14,3 %** | 0,30 / 0,36 → **0,30 / 0,36** |
| `sothema` | 4/4 → **4/4** | 100,0 % → **100,0 %** | 1,00 / 1,00 → **1,00 / 1,00** |
| `taqa_morocco` | 3/4 → **3/4** | 75,0 % → **75,0 %** | 0,95 / 0,94 → **0,95 / 0,94** |
| `tgcc` | 6/6 → **6/6** | 100,0 % → **100,0 %** | 0,98 / 1,00 → **0,98 / 1,00** |
| `totalenergies_marketing_maroc` * | 4/8 → **4/8** | 50,0 % → **50,0 %** | 0,75 / 0,75 → **0,75 / 0,75** |
| `wafa_assurance` | 7/9 → **7/9** | 77,8 % → **77,8 %** | 0,88 / 0,90 → **0,88 / 0,90** |

---

## 4. Stabilité des grands ordres de grandeur et plancher d'opacité

| Indicateur *(sur profils renseignés)* | `COMEX_N1` (Avant → Après) | `CEO Top 25` (Avant → Après) | `CEO MASI` (Avant → Après) |
|---|---:|---:|---:|
| `fr_grande_ecole_*` | 30,4 % (`34/112`) → **31,1 % (`37/119`)** | 50,0 % (`12/24`) → **52,0 % (`13/25`)** | 42,6 % (`29/68`) → **43,5 % (`30/69`)** |
| `ma_grande_ecole_*` | 30,4 % (`34/112`) → **30,3 % (`36/119`)** | 4,2 % (`1/24`) → **4,0 % (`1/25`)** | 14,7 % (`10/68`) → **14,5 % (`10/69`)** |
| `intl_*` | 11,6 % (`13/112`) → **11,8 % (`14/119`)** | 25,0 % (`6/24`) → **24,0 % (`6/25`)** | 16,2 % (`11/68`) → **15,9 % (`11/69`)** |
| `consulting_or_ib_stint = true` | 31,9 % (`38/119`) → **32,5 % (`40/123`)** | 12,0 % (`3/25`) → **12,0 % (`3/25`)** | 12,5 % (`9/72`) → **12,5 % (`9/72`)** |
| `public_sector_stint = true` | 16,5 % (`19/115`) → **17,8 % (`21/118`)** | 16,0 % (`4/25`) → **16,0 % (`4/25`)** | 18,9 % (`14/74`) → **18,9 % (`14/74`)** |
| `international_career = true` | 51,3 % (`61/119`) → **51,6 % (`63/122`)** | 56,0 % (`14/25`) → **56,0 % (`14/25`)** | 62,3 % (`38/61`) → **62,3 % (`38/61`)** |

**Tendance longitudinale 2000–2026 (panel `n = 146` entités) :**

| Cohorte | Couverture écoles (Avant → Après) | `fr_grande_ecole_*` (Avant → Après) | `ma_grande_ecole_*` (Avant → Après) |
|---|---:|---:|---:|
| `<2000` | 49/63 (77,8 %) → **51/63 (81,0 %)** | 57,1 % → **56,9 %** | 8,2 % → **7,8 %** |
| `2000-2007` | 75/87 (86,2 %) → **76/87 (87,4 %)** | 68,0 % → **68,4 %** | 9,3 % → **9,2 %** |
| `2008-2015` | 73/85 (85,9 %) → **74/85 (87,1 %)** | 56,2 % → **55,4 %** | 15,1 % → **16,2 %** |
| `2016-2020` | 47/58 (81,0 %) → **47/58 (81,0 %)** | 42,6 % → **42,6 %** | 23,4 % → **23,4 %** |
| `2021-2026` | 64/85 (75,3 %) → **64/85 (75,3 %)** | 45,3 % → **45,3 %** | 29,7 % → **29,7 %** |

### Constat méthodologique : le plancher réel d'opacité
- **Succès du Canal 1 (`pdf_ammc`)** : le téléchargement et parsing local de **35 PDF officiels complets** a permis d'atteindre **100 % sur le `CEO Top 25 MASI`** (`m_hamed_kabbaj` / SGTM → `ESTP Paris`), de doubler la couverture COMEX d'`alliances` (**`3/7` → `6/7`**), et de débloquer `cih_bank` (`mounir_lahlou`) et `cosumar` (`abdelhamid_chafai_el_alaoui`).
- **Plancher structurel des RFA marocains** : plusieurs émetteurs (`sonasid`, `cosumar`, `totalenergies_marketing_maroc`, `sbm`, `afric_industries`, `balima`, `stokvis`, `agma`) ne publient **aucune biographie académique** de leurs directeurs N-1 (ni parfois de leur DG) dans leurs RFA 2024–2025.
- **Plancher des groupes familiaux et EEP régionaux** : les requêtes en arabe et registres européens apportent surtout des dates de nomination (`winxo`, `srm_tta`, `sonarges`), des `birth_year` (`srm_marrakech_safi`) et des employeurs antérieurs, confirmant une opacité académique réelle de l'ordre de **~42 %** chez `unlisted_family` et **~31 %** chez `foreign_subsidiary`.

---

## 5. Nouveaux signaux faibles et points de suivi (`data/signals.jsonl` : 170 signaux)

- `2025-11-17` | `sgtm` | `education_verified_ammc_dr` : Document de référence SGTM 2024–S1 2025 (EN/EM/032/2025, p. 26) confirme que M'hammed Kabbaj est ingénieur génie civil diplômé de l'ESTP Paris (fr_grande_ecole_ing, FR) ; entrée à SGTM datée du 04/01/1972 (p. 69, constitution 03/01/1972 p. 17) vs '1971' dans la base antérieure ; âge 81 ans au 30/06/2025. ([source](https://www.ammc.ma/))
- `2025-03-18` | `involys` | `governance_cumul_pdg` : Conseil d'administration Involys du 18/03/2025 prend acte de la démission de Mountasser Fassi-Fihri (PCA) et nomme Mohamed El Garti (DG depuis le 01/04/2024) administrateur et Président du CA (retour au cumul PDG). ([source](https://involys.com/wp-content/uploads/2025/03/Communique-Gouverance-19-Mars-2025.pdf))
- `2026-06-30` | `stokvis_nord_afrique` | `governance_dissociation` : CA de Stokvis Nord Afrique du 30/06/2026 acte le départ d'Abdelkrim Raghni du PDG (reste représentant SANAM Holding) et dissocie les fonctions : Ismail Farih PCA, Mostafa Chenbout DG, Fayçal Alj Hakim DGD. ([source](https://www.stokvis.ma/wp-content/uploads/2026/07/Communique-de-presse-Conseil-dAdministration.pdf))
- `2026-10-22` | `cartier_saada` | `date_check_appointment` : La presse/AMMC rapporte que le CA de Cartier Saada du 22/10/2026 a nommé Abdelaziz Mesnouni PDG (start_date actuel 2026-10-23 probablement date de publication du communiqué) ; cooptation ratifiée en AG déc. 2026. ([source](https://www.ammc.ma/))
- `2025-09-03` | `srm_tanger_tetouan_al_hoceima` | `appointment_date_and_degree_update` : tangerpress.com et radiotetouan.ma datent l'annonce/nomination de Bouchra Drissi Kamili (ingénieure électricité) à sept. 2025 et précisent ses mandats antérieurs (directrice adjointe RAID Tanger, présidente SPC Tanger 2003-2023, détachée Ministère de l'Intérieur 2023). ([source](https://radiotetouan.ma/%D8%AA%D8%B9%D9%8A%D9%8A%D9%86-%D8%A7%D9%84%D9%85%D9%87%D9%86%D8%AF%D8%B3%D8%A9-%D8%A8%D8%B4%D8%B1%D9%89-%D8%A7%D9%84%D8%AF%D8%B1%D9%8A%D8%B3%D9%8A-%D9%85%D8%AF%D9%8A%D8%B1%D8%A9-%D8%B9%D8%A7%D9%85/%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/))
- `2021-03-10` | `srm_souss_massa` | `prior_employer_and_date_correction` : meknespress.com (10/03/2021) établit un passage antérieur chez Redal (Rabat-Salé) et corrige sa prise de fonction à la RADEM Meknès de 'autour d'oct. 2021' à mars 2021. ([source](http://www.meknespress.com/articles/details/17712/))
- `2017-10-12` | `amdl` | `education_verified_with_school_anomaly` : anp_ni_eo_2017.pdf (visa AMMC VI/EM/024/2017/D, p. 51) déclare Mohammed Yousfi (46 ans, début carrière MET 1992) 'Ingénieur d'État en Génie Civil obtenu à l'université de Mohammedia'. Anomalie à vérifier : FST Mohammedia a été créée en 1994, et un annuaire AIEM/EMI 2009 (Scribd) cite un Mohammed Yousfi Génie Civil — confusion possible entre 'Mohammadia' (EMI) et 'Mohammedia'. ([source](https://www.ammc.ma/sites/default/files/NI_EO_ANP_024_2017_D_0.pdf))
- `2015-06-04` | `cgi` | `education_verified_ammc_ni` : cgi_ni_opr_2015.pdf (visa CDVM VI/EM/012/2015, p. 139) confirme Nabil El Kerdoudi (54 ans en juin 2015) diplômé ISCAE + MBA Marketing Management (Pace University, New York) et détaille son parcours complet avant CGI (Interlames, SNEC, TMSA, Min. Habitat, Al Omrane). ([source](https://www.ammc.ma/sites/default/files/NI_CGI_OPR_012_2015.pdf))
- `2003-10-19` | `soread_2m` | `namesake_rejected_and_cmm_link` : Confirme rejet de l'homonyme Mustapha Benali (né 01/05/1973, SG du FFD, docteur en droit Tanger). Le DG SOREAD-2M (2003-2008), docteur en morphologie mathématique déjà membre de l'équipe de lancement de 2M en 1987, correspond à la note CMM École des Mines de Paris (Fontainebleau, janv. 1986). ([source](https://lematin.ma/journal/2003/Mustapha-Benali-Directeur-general-de-2M--la-qualite-et-une-plus-grande-selectivite/33856.html))
- `2023-12-14` | `bgn_energy_maroc` | `anti_collision_alert` : L'annonce légale Al Bayane (14/12/2023) rattache 'Olla Saleh Mohammad Alrefai' à NOVO NORDISK PHARMA SAS (DG, PV du 21/09/2023). Aucune preuve publique ouverte trouvée pour un mandat chez BGN Energy Maroc SA (Charika ID 1050639) — vérification OMPIC/RC recommandée. ([source](https://albayane.press.ma/pdffr/today/DU%2014-12-2023FR.pdf))
- `2026-12-31` | `ficosa_international_maroc` | `governance_check_current_ceo` : Youssef Chentouf est cité chez TE Connectivity (Tanger Med) puis Fluidra Manufacturing Morocco (Tanger) après Ficosa International Morocco (lancé vers 2018). Vérifier s'il est toujours DG de Ficosa International Morocco en 2026. ([source](https://barlamane.com/fr/lequipementier-espagnol-fluidra-demarre-ses-lignes-a-tanger-et-prepare-la-fermeture-dun-site-chinois/))
- `2022-11-28` | `nestle_maroc` | `prior_mandate_end_registry` : Registre suisse CHE-274.871.974 (Pharmalys Laboratories SA) indique la fin du mandat de Managing Director de Jeries Alghawaly le 28/11/2022 (borne inférieure probable pour sa prise de fonction chez Nestlé Maroc). ([source](https://www.northdata.com/Pharmalys%20Laboratories%20SA,%20Hochdorf/CHE-274.871.974))
- `2026-02-01` | `samsung_electronics_maghreb` | `leadership_name_check` : Hong Seok Lee est confirmé Président de Samsung Electronics Maghreb Arab (SEMAG) sur maroc.ma ; certains contenus Samsung mentionnent également 'Hee Young Hong' selon les périodes. Vérifier la succession 2026. ([source](https://maroc.ma/fr/actualites/signature-dun-avenant-de-la-convention-de-partenariat-entre-le-ministere-de-leducation-nationale-et))
- `2016-12-21` | `timar` | `anti_collision_and_tenure` : CP Timar AMMC (21/12/2016) confirme Olivier Puech fils du fondateur Jean Puech, DG depuis plus de 20 ans avant fin 2016 (mi-1990s). Homonyme écarté : Olivier Puech (American Tower / KEDGE 1990). ([source](https://www.ammc.ma/sites/default/files/CP_TIMAR_d%C3%A9c%C3%A9s_PtCA.PDF))
- `2022-12-01` | `sews_maroc` | `entity_scope_check` : Les sources officielles (MCINET, Le Matin déc. 2022) présentent Adil Semrich comme PDG de Sumitomo-SEBN Maroc (SEBN-MA) et Executive Officer North Africa du groupe Sumitomo (qui opère également SEWS Maroc). Confirmer le mandat légal précis chez SEWS Maroc. ([source](https://www.mcinet.gov.ma/fr/actualites/signature-dun-accord-cadre-avec-le-groupe-sumitomo-et-dune-convention-dinvestissement))
- `2023-01-26` | `cegelec_maroc` | `age_at_appointment` : Abdellah Sabri avait 54 ans le 26/01/2023 (né entre 1968-01-27 et 1969-01-26) lors de sa nomination comme DG Pôle Afrique de l'Ouest de VINCI Energies. ([source](https://lematin.ma/express/2023/abdellah-sabri-nomme-dg-pole-afrique-louest-vinci-energies/385976.html))
- `2022-04-04` | `varun_beverages_morocco` | `age_and_tenure_at_interview` : Salahaddine Mouaddib avait 51 ans et dirigeait Pepsi-Varun Beverages Morocco 'depuis 8 ans' au 04/04/2022 (né entre 1970-04-05 et 1971-04-04 ; start_date ~2014). ([source](https://leseco.ma/business/linvite-des-eco-la-resilience-du-secteur-des-boissons-face-a-la-crise-vue-par-salaheddine-mouaddib.html))
- `2024-03-11` | `redal` | `age_at_appointment` : Othmane Hamouda avait 43 ans lors de sa nomination comme DG de Redal en mars 2024 (né vers 1980–1981). ([source](https://medias24.com/2024/03/11/othmane-hamouda-nouveau-directeur-general-de-redal/))
- `2020-12-31` | `salam_gaz` | `ceo_exit_verify_successor` : La biographie institutionnelle sur tropheeslittoral.ma indique qu'Abdelkader Benbekhaled a été Administrateur-Directeur Général de Salam Gaz de 2002 à fin 2020, puis uniquement Administrateur à partir de 2021 (alors que Kerix/Bizafrix le listent encore DG). Vérifier via Bulletin Officiel / rapport annuel l'identité du DG actuel en 2026. ([source](https://www.tropheeslittoral.ma))
- `2026-12-31` | `gazafric` | `title_nuance_gazafric` : Les sources publiques (decypha.com, fondationsud.org) mentionnent Najem Idhali comme administrateur/vice-président de Gazafric et PDG/DG d'Idnafood (société sœur). Vérifier la répartition exacte des mandats PDG/DG entre Najem Idhali et les autres membres familiaux au sein de Gazafric. ([source](https://www.decypha.com))

---

## 6. Validation finale (`scripts/validate_data.py`)

```text
=== VALIDATION MOROCCO-CEO-STUDY ===
companies.csv   : 252 lignes (panel 2000-2026 : 146, échantillon N-1 : 25)
individuals.csv : 588 dirigeants uniques
mandates.csv    : 644 mandats (229 CEO courants 2026 + 256 CEO historiques 2000-2025 + 159 COMEX_N1 courants)
signals.jsonl   : 170 signaux

AVERTISSEMENTS (9) :
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'adil_boutaleb' vs 'aziz_boutaleb'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'amine_lahbichi' vs 'amine_lahrichi'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_amimi' vs 'mohamed_amine'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chafiq' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chami'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chaibi' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'mohamed_chami' vs 'mohamed_chaoui'
  [WARN] [PROXIMITÉ NOM] Vérifier doublon potentiel : 'noureddine_rais' vs 'noureddine_sail'
  [WARN] [COUVERTURE CEO] (agence_bouregreg) sans mandat courant — documenté dans notes

STATUT : OK (0 erreur)
```

- `git ls-files data/raw/` et `git log --all --stat -- data/raw` : **vides** (aucun PDF local suivi dans Git).
