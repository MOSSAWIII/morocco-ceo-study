# Audit symétrique, assainissement non-MASI, mécanisme du vieillissement et invariants vivants — Task Packet 5G

**Date :** 31 décembre 2026 | **Baseline comparée :** commit `9dd59a5` (fin Packet 5F)  
**État de la base :** `companies.csv` = `252` lignes (`231` actives, `146` panel longitudinal, `25` N-1) | `individuals.csv` = `593` dirigeants uniques | `mandates.csv` = `653` mandats (`226` CEO actifs, `268` CEO historiques, `158` `COMEX_N1` actifs) | `signals.jsonl` = `201` signaux.  
**Traçabilité HTTP des nouvelles URLs (5G) :** `91` URLs testées | `79` HTTP 200 direct | `0` erreur `404`/`410` (`escadrille.org/` retirée car non profonde ; 2 URLs BVC/Holmarcom vérifiées HTTP 200 derrière chaîne CA Windows).

---

## 1. Symétrisation stricte de `consulting_or_ib_stint` et autres flags binaires (`D-42`)

Conformément à la décision `D-42`, la même règle stricte a été appliquée à **100 % des 51 CEO** et des **31 `COMEX_N1` exclusifs** codés `consulting_or_ib_stint = true` en baseline `9dd59a5` :
- **`true` uniquement** si passage pré-mandat vérifié dans un cabinet de conseil en stratégie/management (MBB, Tier-2 stratégie, Valyans, Southbridge, Finactu, etc.), un Big Four / audit international Tier-1 (PwC, EY, Deloitte, KPMG, Arthur Andersen, Mazars, Grant Thornton, BDO, Fidaroc) ou une banque d'affaires / M&A / CIB (Lazard, Rothschild, Dresdner, Sal. Oppenheim, Calyon/Natixis CIB, CFG Bank IB, BMCE Capital, Attijari Finances Corp, etc.).
- **`false` systématique** pour la banque commerciale/détail, les fonds souverains/DFI (`FMDT`/`Ithmar`, `IFC`, `Banque Mondiale`), la direction financière/M&A interne en groupe opérationnel, les fonds PE/VC purs (`Atlamed`, `MedCap`, `Truffle Capital`, `ABN Amro Capital`), les cabinets locaux CPA non affiliés, les SSII/IT (`IMEG`, `Sema Group`), le recrutement RH, le conseil eau/énergie (`WECEN`) ou gouvernance, et les structures fondées **après** la fin du mandat (`tarik_sijilmassi` / Tessera Capital 2026).
- **`unknown`** lorsque la presse mentionne un passage conseil sans nom de cabinet vérifiable publiquement (traitement symétrique : `ahmed_rahhou` côté CEO et `zineb_baiz` côté `COMEX_N1`).

### 1.1 Évolution des effectifs `consulting_or_ib_stint` (Avant `9dd59a5` → Après 5G)
| Strate | Avant (true/connus) | Avant unk. | Après (true/connus) | Après unk. | Δ true |
|---|---|---|---|---|---|
| `CEO_Top25` | 3/25 (12,0 %) | 0 | 2/25 (8,0 %) | 0 | -1 |
| `COMEX_N1` | 34/123 (27,6 %) | 35 | 32/121 (26,4 %) | 37 | -2 |
| `CEO_MASI` | 8/72 (11,1 %) | 7 | 7/72 (9,7 %) | 7 | -1 |
| `CEO_2026_all` | 21/144 (14,6 %) | 75 | 20/145 (13,8 %) | 74 | -1 |
| `CEO_hist_only` | 30/190 (15,8 %) | 29 | 19/189 (10,1 %) | 31 | -11 |
| `CEO_all` | 51/334 (15,3 %) | 104 | 39/334 (11,7 %) | 105 | -12 |

### 1.2 Liste exhaustive des `16` bascules `consulting_or_ib_stint`
| `individual_id` | Transition | Motif (`D-42`) | Groupe |
|---|---|---|---|
| `abderrahmane_saaidi` | `true` → `false` | `local_cpa` | CEO |
| `ali_harraj` | `true` → `false` | `niche_consulting_non_mgmt` | CEO |
| `ayoub_azami` | `true` → `false` | `it_ssii` | CEO |
| `christophe_buso` | `true` → `false` | `niche_consulting_non_mgmt` | CEO |
| `jauad_el_kharraz` | `true` → `false` | `niche_consulting_non_mgmt` | CEO |
| `jean_francois_fourt` | `true` → `false` | `pe_vc_only` | CEO |
| `naziha_belkeziz` | `true` → `false` | `niche_consulting_non_mgmt` | Top 25 |
| `saad_bendidi` | `true` → `false` | `pe_vc_only` | CEO |
| `said_ibrahimi` | `true` → `false` | `commercial_bank` | CEO |
| `tarik_bennouna` | `true` → `false` | `niche_consulting_non_mgmt` | CEO |
| `tarik_sijilmassi` | `true` → `false` | `post_mandate_only` | CEO |
| `younes_maamar` | `true` → `false` | `public_fund_dfi` | CEO |
| `aymane_taud` | `unknown` → `true` | `big4_and_ib_verified_5g` | CEO |
| `ahmed_rahhou` | `true` → `unknown` | `unnamed_firm` | CEO |
| `brahim_kahfy` | `true` → `unknown` | `unverified_school_and_big4` | COMEX_N1 |
| `zineb_baiz` | `true` → `unknown` | `unnamed_firm` | COMEX_N1 |

*Autres enrichissements clés issus de l'audit symétrique :* `severin_weig` (`CEO_Top25`) et `tarik_senhaji` confirmés `keep_true` après vérification de leurs employeurs IB (`Dresdner Bank AG;Sal. Oppenheim` et `Société Générale;Dresdner Kleinwort Benson;Calyon CIB;Natixis CIB`), `aymane_taud` (`nareva`) basculé en `true` (`BDO Paris;CFG Bank;Financia;BMCE Capital Conseil`), et **7 exceptions consulting obsolètes retirées** de `data/invariant_exceptions.json`. Par ailleurs, `lorraine_laabi` (`alliances`, `COMEX_N1`) est **authentifiée** via l'AMMC `DR_ADI_034_2025.pdf` pp. 41–42 (nettoyage de la mention obsolète de confirmation négative), tandis que `brahim_kahfy` (`totalenergies_marketing_maroc`, `COMEX_N1`) a été rétrogradé en `unknown` (aucune preuve Grade A/B d'`ENCG Kénitra` ni de passage Big Four).

### 1.3 Audit symétrique `international_career` (études à l'étranger vs travail à l'étranger)
- **6 suspects initiaux (`5G-S1`)** : 6/6 confirmés `keep_true` (travail effectif à l'étranger documenté : `abderraouf_sordo`, `hassan_khalil`, `hassane_el_bedraoui`, `ilyas_el_harti`, `mostafa_terrab`, `younes_el_himdy`).
- **6 nouveaux cas détectés par l'invariant vivant `L1_INTL_WORK_VS_STUDY`** (qui ferme la faille où des études à l'étranger suffisaient à masquer l'absence de preuve de travail à l'étranger) :
  - **`abdelaziz_abarro`** → `false` (Mines Paris 1976–1979 uniquement ; carrière immédiatement débutée à l'ONA au Maroc en oct. 1979).
  - **`tarik_sijilmassi`** → `false` (HEC Paris 1986 uniquement ; carrière au Maroc : BCM 1986–1993, groupe industriel, CNCA/CAM 2001–2022).
  - **`anouar_benazzouz`** → `true` confirmé (Londres/Singapour Unilever 2000–2002, Alexandrie 2003–2007, Riyad Almutlaq Group 2010–2012).
  - **`youssef_fassi_fihri`** → `true` confirmé (direction de Texa en France avant retour au Maroc en 2005).
  - **`mohamed_khalil`** (`Mauritanie 1985–1995`) et **`mohamed_larbi_nali`** (`Africa Re`) → `true` confirmés (mots-clés ajoutés à `INTL_KW_RE`).
- **0 suspect `public_sector_stint`** sur `CEO_2026` et `COMEX_N1` ; **2 reclassements `dominant_function_pre_ceo`** (`jauad_el_kharraz` → `public_administration`, `younes_maamar` → `finance_audit`, et `aymane_taud` → `finance_audit`).

### 1.4 Sensibilité économétrique : Avant (`9dd59a5`) → Après (Packet 5G)
**Tests exacts de Fisher (`m3_n1_vs_ceo_bivariate.csv`, `cons_stint`) :**
| Spécification | Avant (CEO vs N-1) | p Avant | Après (CEO vs N-1) | p Après |
|---|---|---|---|---|
| `specA_top25_matched` | 3/25 (12,0 %) vs 34/123 (27,6 %) | 0,130 | 2/25 (8,0 %) vs 32/121 (26,4 %) | 0,066 |
| `specB_all_masi` | 8/74 (10,8 %) vs 34/123 (27,6 %) | 0,007 | 7/74 (9,5 %) vs 32/121 (26,4 %) | 0,005 |
| `specC_excl_sonasid_cosumar` | 3/23 (13,0 %) vs 34/120 (28,3 %) | 0,192 | 2/23 (8,7 %) vs 32/118 (27,1 %) | 0,066 |

**Modèles Firth pénalisés & LPM à effets fixes entreprise (`m3_firth_and_lpm_models.csv`, Spec A) :**
| Modèle | Terme | Avant (`9dd59a5`) | Après (5G) | Converged |
|---|---|---|---|---|
| `firth_logit_cc` | `cons_stint` | OR=0,24 (`p=0,006`) | OR=0,16 (`p=0,001`) | True |
| `firth_logit_cc` | `ma_ge` | OR=0,12 (`p=0,004`) | OR=0,12 (`p=0,004`) | True |
| `lpm_firm_fe` | `cons_stint` | b=-0,227 (`p=0,061`) | b=-0,272 (`p=0,038`) | True |
| `lpm_firm_fe` | `ma_ge` | b=-0,177 (`p=0,065`) | b=-0,174 (`p=0,076`) | True |
| `firth_logit_full` | `legal_hr_obs` | OR=0,17 (`p=0,089`) | OR=0,17 (`p=0,089`) | True |

**Contrôle générationnel à échantillon constant (`m3_generational_firth.csv`, Spec A) :**
| Modèle | Terme | Avant (`9dd59a5`) | Après (5G) |
|---|---|---|---|
| `firth_gen_sub_no_age` | `cons_stint` | n=70 | OR=0,22 (`p=0,010`) | n=69 | OR=0,14 (`p=0,002`) |
| `firth_gen_sub_with_age` | `cons_stint` | n=70 | OR=0,46 (`p=0,172`) | n=69 | OR=0,30 (`p=0,093`) |
| `firth_gen_sub_with_age` | `ma_ge` | n=70 | OR=0,24 (`p=0,125`) | n=69 | OR=0,24 (`p=0,131`) |
| `firth_gen_sub_with_age` | `cohort_grad_dec` | n=70 | OR=0,24 (`p=<0,001`) | n=69 | OR=0,26 (`p=<0,001`) |

> **Constat clé :** la symétrisation stricte **renforce** la robustesse du paradoxe du conseil/banque d'affaires. Chez les `CEO Top 25`, le taux passe de `12,0 %` (`3/25`) à **`8,0 %` (`2/25`)**, et l'effet négatif multivarié reste fortement significatif dans Firth (`OR = 0,16`, `p PLRT = 0,00126`) comme dans le LPM à effets fixes entreprise (`b = -0,272`, `p = 0,038`).

---

## 2. Assainissement de la strate non-MASI (`unlisted_family` + `foreign_subsidiary`, `n = 102`)

Audit individuel complet sur sources publiques Grade A/B (français et arabe) des **43 `foreign_subsidiary`** et **59 `unlisted_family`** non cotées au MASI (total `102` mandats au baseline).

### 2.1 Découvertes factuelles majeures et corrections
- **`alf_sahel` (erreur d'incumbent majeure corrigée — décès en 2019)** : la presse arabe (*BerrechidNews*, *Dawajine Info* n°44) confirme le décès du fondateur **Haj Ahmed Mohemmane en avril 2019**, resté à tort dans les annuaires Kerix/Charika pendant 7,5 ans. Mandat clos à `2019-04` ; succession familiale provisoire enregistrée (**Mohamed Mohemmane**, Administrateur Délégué / DGD).
- **`safi_energy_company` (SAFIEC — bascule actionnariale majeure janv. 2025)** : Engie a cédé `15,66 %` à **Nareva (Al Mada)** le `21/01/2025` (majorité marocaine `~49–51 %`, Mitsui `30 %`, Engie `17,67 %`). Reclassée de `foreign_subsidiary` vers `unlisted_family` (`parent_group_id=al_mada`, `is_joint_venture=true`, `is_consolidated_top_level=false`).
- **`stam` (rachat à 60 % par TGCC)** : clôture le `30/05/2025` de l'acquisition par TGCC (cotée MASI) de `60 %` de STAM (`~2,5 Md MAD`). Conservée en `unlisted_family` (non cotée directement, règle `REGIME_COTATION`) avec `parent_group_id=tgcc` et `board_control_type=institutional_private`.
- **Passations effectives au `01/01/2027` (incumbents maintenus au cutoff `30/12/2026`, tracées dans `notes` et `signals.jsonl`)** :
  - **`stellantis_maroc` & `sopriam`** : Yves Peyrot des Gachons quitte au `31/12/2026` → **Matthieu Tenenbaum** (ex-Renault) au `01/01/2027`.
  - **`amendis`** : fin de la gestion déléguée Veolia au `31/12/2026` → transfert intégral à **SRM-TTA** au `01/01/2027`.
  - **`saham_bank`** : Ahmed El Yacoubi actif au `30/12/2026` → transition annoncée vers **Moulay Mhamed Elalamy** au `01/01/2027` (sous réserve BAM).
- **Opérations M&A en cours / clôturées (2026)** : **`la_marocaine_vie`** (accord du `11/11/2026` de cession de `99,98 %` à Wafa Assurance, en attente ACAPS/Concurrence), **`smt_tabacs`** (offre conjointe Altria/JTI sur Imperial Brands non conclue au `30/12/2026`), **`intelcia`** (MBO finalisé fin avril 2026, rachat des `65 %` d'Altice par le management), **`snce`** (notification Conseil de la concurrence du `28/08/2026` pour entrée conjointe CDG Invest Growth & Mediterrania Capital Partners).
- **Corrections de gouvernance / d'attributions** : `thibault_rochette` (`newrest_maroc_services` : rétrogradation de `SKEMA Business School` et employeurs non vérifiables — le lien *ESCadrille* était un témoignage client), `salam_gaz` (actionnariat JV corrigé : `50 %` SAMIR, `20 %` Afriquia Gaz, `20 %` TotalEnergies, `10 %` Ziz), `natc_tobacco` (contrôle espagnol **Cobega, S.A.**, distributeur exclusif JTI — maintenue `foreign_subsidiary`), `safran_aircraft_engine_services_morocco` (`is_joint_venture=true`), `smm_socodam_davum` (`parent_group_id=safari_group`, titre `Directeur Général Délégué`), `winxo` (suppression de l'auto-alias `CMH` dans `prior_key_employers`), réserves documentées sur `yazaki_morocco` (`El Azzouzi` vs `Kharibach`) et `sews_maroc` (`Adil Semrich` = PDG de la société sœur `SEBN-MA`).

### 2.2 Évolution de la complétude non-MASI (Avant `9dd59a5` → Après 5G)
| Strate | Mandats | `start_date` manq. | École manq. | `birth_year` renseigné | `graduation_year` renseigné | `NEG_CONF` |
|---|---|---|---|---|---|---|
| Total non-MASI (fam.+étr.) | 102 → 102 | 34 → 35 | 40 → 41 | 18 → 20 | 7 → 21 | 39 → 39 |
| `foreign_subsidiary` | 43 → 42 | 16 → 16 | 14 → 15 | 4 → 4 | 4 → 11 | 14 → 14 |
| `unlisted_family` | 59 → 60 | 18 → 19 | 26 → 26 | 14 → 16 | 3 → 10 | 25 → 25 |

> **Bilan d'erreur réelle sur la strate non-MASI (`n = 102`) :** sur la coupe active au `30/12/2026`, **1 remplacement/décès majeur manqué** (`alf_sahel`, soit `1,0 %` d'incumbent faux — loin des `25 %` observés sur le petit tirage `n = 8` du Packet 5D), **1 bascule actionnariale majeure** (`safi_energy_company`), **1 prise de contrôle par un groupe coté** (`stam`/TGCC), **1 école non vérifiée rétrogradée** (`newrest_maroc_services`) et **3 passations imminentes au `01/01/2027`** documentées.

---

## 3. Mécanisme du vieillissement managérial (`>= 2000`, hors fondateurs/héritiers)

Tableau complet exporté dans [m5_aging_mechanism.csv](tables/m5_aging_mechanism.csv) (intégré dans [packet5_analysis.md](packet5_analysis.md) section 5.7).

### 3.1 Décomposition descriptive et tests de Spearman (10 blocs)
| Bloc | Métrique | `n` | 2000–07 | 2008–15 | 2016–20 | 2021–26 | Δ 21–26/00–07 | ρ | p |
|---|---|---|---|---|---|---|---|---|---|
| `obs_vs_grad` | `ALL_2000_plus_non_founder` | 149 | 46,5 | 47,0 | 52,0 | 52,0 | 5,5 | 0,191 | 0,019 |
| `obs_vs_grad` | `birth_only_obs` | 122 | 47,0 | 47,0 | 52,5 | 54,0 | 7,0 | 0,259 | 0,004 |
| `obs_vs_grad` | `grad_only_proxy23` | 52 | 47,5 | 47,0 | 43,0 | 51,0 | 3,5 | 0,221 | 0,115 |
| `career_length_grad` | `years_since_graduation` | 52 | 24,5 | 24,0 | 20,0 | 28,0 | 3,5 | 0,221 | 0,115 |
| `by_regime` | `listed_private` | 50 | 46,0 | 45,5 | 52,0 | 51,0 | 5,0 | 0,231 | 0,107 |
| `by_regime` | `eep_public` | 61 | 48,0 | 46,0 | 53,0 | 53,0 | 5,0 | 0,246 | 0,056 |
| `by_regime` | `foreign_subsidiary` | 32 | 52,0 | 47,0 | 57,0 | 48,0 | -4,0 | -0,046 | 0,803 |
| `by_regime` | `MASI_top25` | 43 | 49,0 | 49,0 | 52,5 | 54,0 | 5,0 | 0,334 | 0,029 |
| `by_regime` | `MASI_other` | 31 | 45,0 | 43,0 | 48,5 | 47,5 | 2,5 | 0,089 | 0,635 |
| `by_accession` | `internal_promotion` | 39 | 45,0 | 47,0 | 52,0 | 50,0 | 5,0 | 0,361 | 0,024 |
| `by_accession` | `external_private_hire` | 26 | 46,0 | 50,0 | 53,0 | 49,0 | 3,0 | 0,147 | 0,473 |
| `by_accession` | `state_appointment` | 63 | 48,0 | 47,0 | 53,0 | 53,0 | 5,0 | 0,265 | 0,036 |
| `by_accession` | `foreign_parent_transfer` | 20 | 56,5 | 47,0 | 50,5 | 52,0 | -4,5 | -0,284 | 0,225 |
| `by_sector` | `Banque_Assurance` | 45 | 46,0 | 47,5 | 52,0 | 54,0 | 8,0 | 0,342 | 0,021 |
| `by_sector` | `Industrie_BTP_Auto` | 15 | 49,0 | 47,0 | 53,0 | 43,0 | -6,0 | -0,187 | 0,505 |
| `by_sector` | `Energie_Mines_Telecoms` | 34 | 49,0 | 45,0 | 53,0 | 51,0 | 2,0 | 0,000 | 0,999 |
| `by_sector` | `Services_Dist_Transport_Holding` | 55 | 45,0 | 47,0 | 47,0 | 52,0 | 7,0 | 0,303 | 0,025 |
| `first_vs_serial` | `first_time_ceo` | 126 | 46,0 | 46,5 | 52,0 | 52,0 | 6,0 | 0,209 | 0,019 |
| `first_vs_serial` | `serial_ceo` | 23 | 50,5 | 52,0 | 52,0 | 57,5 | 7,0 | 0,165 | 0,451 |
| `first_vs_serial` | `serial_share_pct` | 29 | 9,2 | 12,3 | 5,8 | 9,8 | 0,6 | — | — |
| `predecessor_links` | `pred_duration_vs_incoming_age` | 112 | 4,2 | 5,8 | 5,1 | 4,7 | 0,5 | -0,086 | 0,366 |
| `predecessor_links` | `pred_exit_age_vs_incoming_age` | 62 | 56,5 | 52,0 | 59,0 | 58,0 | 1,5 | 0,105 | 0,416 |
| `cohort_birth_year` | `implied_birth_year_median` | 149 | 1957,0 | 1965,0 | 1965,5 | 1972,0 | 15,0 | 0,659 | <0,001 |
| `stock_vs_flow` | `active_2026` | 52 | 49,0 | 46,0 | 51,0 | 52,0 | 3,0 | 0,199 | 0,158 |
| `stock_vs_flow` | `ended_mandates` | 97 | 46,0 | 47,0 | 52,0 | 56,5 | 10,5 | 0,208 | 0,041 |
| `stock_vs_flow` | `constant_perimeter_pre2008` | 123 | 46,5 | 47,0 | 52,0 | 52,0 | 5,5 | 0,201 | 0,026 |

### 3.2 Décomposition OLS multivariée (`age_at_start_imp ~ start_year_dec + contrôles`, années/décennie)
| Modèle : Terme | `n` | β (ans/déc.) | SE HC3 | p HC3 | R² | R² ajusté | Détail SE |
|---|---|---|---|---|---|---|---|
| `M1_unadjusted:const` | 143 | 46,169 | 1,146 | <0,001 | 0,043 | 0,036 | HC3 p=0.00000 | cluster_firm p=0.00000 |
| `M1_unadjusted:start_year_dec` | 143 | 1,957 | 0,800 | 0,014 | 0,043 | 0,036 | HC3 p=0.01445 | cluster_firm p=0.02359 |
| `M2_regime_accession:const` | 143 | 43,589 | 1,383 | <0,001 | 0,104 | 0,065 | HC3 p=0.00000 | cluster_firm p=0.00000 |
| `M2_regime_accession:start_year_dec` | 143 | 1,787 | 0,798 | 0,025 | 0,104 | 0,065 | HC3 p=0.02519 | cluster_firm p=0.03873 |
| `M2_regime_accession:is_eep` | 143 | -4,074 | 4,928 | 0,408 | 0,104 | 0,065 | HC3 p=0.40841 | cluster_firm p=0.22346 |
| `M2_regime_accession:is_for` | 143 | 1,172 | 2,212 | 0,596 | 0,104 | 0,065 | HC3 p=0.59631 | cluster_firm p=0.61248 |
| `M2_regime_accession:is_ext` | 143 | 3,384 | 1,927 | 0,079 | 0,104 | 0,065 | HC3 p=0.07901 | cluster_firm p=0.03094 |
| `M2_regime_accession:is_state` | 143 | 7,448 | 4,845 | 0,124 | 0,104 | 0,065 | HC3 p=0.12422 | cluster_firm p=0.02302 |
| `M2_regime_accession:is_fpt` | 143 | 3,760 | 2,702 | 0,164 | 0,104 | 0,065 | HC3 p=0.16406 | cluster_firm p=0.20193 |
| `M3_full_controls:const` | 143 | 41,604 | 2,272 | <0,001 | 0,204 | 0,143 | HC3 p=0.00000 | cluster_firm p=0.00000 |
| `M3_full_controls:start_year_dec` | 143 | 2,204 | 0,865 | 0,011 | 0,204 | 0,143 | HC3 p=0.01081 | cluster_firm p=0.01083 |
| `M3_full_controls:is_serial` | 143 | 4,545 | 1,674 | 0,007 | 0,204 | 0,143 | HC3 p=0.00662 | cluster_firm p=0.00254 |
| `M3_full_controls:is_ma_ge_f` | 143 | -3,552 | 1,624 | 0,029 | 0,204 | 0,143 | HC3 p=0.02872 | cluster_firm p=0.01812 |
| `M3_full_controls:is_fem_f` | 143 | 4,612 | 2,084 | 0,027 | 0,204 | 0,143 | HC3 p=0.02691 | cluster_firm p=0.01293 |
| `M3_full_controls:is_const_pre2008` | 143 | 1,756 | 1,952 | 0,368 | 0,204 | 0,143 | HC3 p=0.36827 | cluster_firm p=0.38844 |
| `M3_full_controls:is_eep` | 143 | -2,044 | 4,009 | 0,610 | 0,204 | 0,143 | HC3 p=0.61021 | cluster_firm p=0.48219 |
| `M3_full_controls:is_for` | 143 | 0,253 | 2,158 | 0,907 | 0,204 | 0,143 | HC3 p=0.90659 | cluster_firm p=0.90862 |
| `M3_full_controls:is_ext` | 143 | 2,738 | 2,001 | 0,171 | 0,204 | 0,143 | HC3 p=0.17130 | cluster_firm p=0.15748 |
| `M3_full_controls:is_state` | 143 | 5,243 | 3,976 | 0,187 | 0,204 | 0,143 | HC3 p=0.18736 | cluster_firm p=0.07331 |
| `M3_full_controls:is_fpt` | 143 | 4,448 | 2,716 | 0,101 | 0,204 | 0,143 | HC3 p=0.10144 | cluster_firm p=0.13633 |

### 3.3 Lecture mécanique : ce qui est écarté vs ce qui explique réellement le vieillissement
- **Hypothèses écartées par les données :**
  1. *Artefact d'observation `birth_year` / proxy `+23`* : la pente est comparable entre `birth_only_obs` (`ρ = +0,259`, `p = 0,004`, `47,0 → 54,0` ans) et `grad_only_proxy23` / `years_since_graduation` (`ρ = +0,221`, `24,5 → 28,0` ans après diplôme sans aucune hypothèse `+23`).
  2. *Recyclage de CEO multi-mandats (`serial`)* : la part des dirigeants multi-mandats n'augmente pas (`9,2 % → 9,8 %`), et le vieillissement persiste sur les seuls **primo-PDG** (`ρ = +0,209`, `p = 0,019`, `46,0 → 52,0` ans).
  3. *Rétention / âge de sortie des prédécesseurs* : aucune corrélation significative ni avec la durée du prédécesseur (`ρ = -0,086`, `p = 0,366`) ni avec son âge de sortie (`ρ = +0,105`, `p = 0,416`).
  4. *Effet de stock / survie ou entrées récentes* : l'allongement se vérifie sur les mandats achevés (`ρ = +0,208`, `p = 0,041`) et sur le périmètre constant pré-2008 (`ρ = +0,201`, `p = 0,026`).
- **Moteurs réels identifiés :**
  1. *Allongement des filières internes et publiques marocaines* : le vieillissement est concentré dans **`internal_promotion`** (`ρ = +0,361`, `p = 0,024`, `+5,0` ans) et **`state_appointment`** (`ρ = +0,265`, `p = 0,036`, `+5,0` ans), ainsi que dans le **`MASI_top25`** (`ρ = +0,334`, `p = 0,029`, `49,0 → 54,0`), **`Banque_Assurance`** (`ρ = +0,342`, `p = 0,021`, **`+8,0` ans**) et **`Services_Dist_Transport_Holding`** (`ρ = +0,303`, `p = 0,025`, `+7,0` ans). À l'inverse, `foreign_subsidiary` (`ρ = -0,046`) et `foreign_parent_transfer` (`ρ = -0,284`) restent stables.
  2. *Effet de composition masquant une pente encore plus forte* : dans l'OLS emboîté, la pente temporelle **augmente** en ajoutant les contrôles (`M1 = +1,96` ans/décennie `p = 0,014` → `M2 = +1,79` `p = 0,025` → **`M3 = +2,20` ans/décennie `p = 0,011`**). Deux déterminants structurels ressortent nettement dans `M3` : les diplômés de **Grandes Écoles marocaines** accèdent **`-3,55` ans plus tôt** (`p = 0,029`, masquant en partie le vieillissement global à mesure que leur part augmente !), tandis que les **dirigeants `serial`** (`+4,55` ans, `p = 0,007`) et les **femmes managers** (`+4,61` ans, `p = 0,027`) accèdent significativement plus tard.

---

## 4. Invariants vivants ajoutés (`tests/test_data_invariants.py`) et quadruple validation

1. **`L1_BINARY_FLAGS_EVIDENCE` (`CONS_KW_RE` durci & symétrique)** : suppression des motifs trop larges (`consultant`, `cabinet de conseil`, `consulting group`, `dans le conseil`, `private equity`, `capital-investissement`, `capital-risque`, `audit` nu). A immédiatement débusqué `bassim_jai_hokimi` (confirmé via `Orga Consultants;Mediafinance`) et `jean_francois_fourt` (PE/VC seul → basculé `false`).
2. **`L1_INTL_WORK_VS_STUDY` (`SOFT` nouveau)** : détecte tout ressortissant `MA` codé `international_career=true` dans une entreprise marocaine sans indice de travail à l'étranger, **même si `primary_study_country != MA`**. A permis de corriger 2 faux positifs études-seules (`abdelaziz_abarro`, `tarik_sijilmassi`) et d'enrichir 4 vraies carrières internationales.
3. **`L1_NEG_CONF_CONTRADICTION` (`HARD` nouveau)** : interdit la coexistence d'une mention de confirmation négative avec une école renseignée. A permis de purger 4 mentions obsolètes (`lorraine_laabi`, `abdelhamid_chafai_el_alaoui`, `mohamed_lahlou_alliances`, `noreddine_belkhati`).
4. **`L2_STALE_DEPARTURE_URL_CLUE` (`SOFT` nouveau)** : scanne les slugs d'URLs des mandats actifs (`quitte`, `demissionne`, `depart-de`, `remplace`, `succede-a`) visant le titulaire en poste. A immédiatement isolé la passation annoncée `2027-01-01` de `yves_peyrot_des_gachons` (`stellantis_maroc` et `sopriam`), acquittée proprement dans `invariant_exceptions.json`.
5. **`L5_AGING_MECHANISM_TABLE` (`HARD` nouveau)** : vérifie la présence des 10 blocs obligatoires de `m5_aging_mechanism.csv` (`26` tables CSV au total) et la cohérence exacte de `n_total` avec `mandates.csv`.

**Registre `data/invariant_exceptions.json` :** `24` → **`18` exceptions** (`-7` consulting obsolètes, `-1` `ilyas_el_harti` désormais sourcée dans `prior_key_employers`, `+2` passations `2027-01-01` Stellantis/Sopriam).

### Résultats de la quadruple validation (exécutés avant génération finale)
- `python scripts/validate_data.py` : **`STATUT : OK (0 erreur)`**, `100,0 %` liens profonds (`252/252`, `593/593`, `653/653`).
- `python scripts/analysis/run_all.py` : **`exit 0`**, `26` CSV générés dans `reports/tables/` et `reports/packet5_analysis.md` mis à jour (`618` lignes).
- `python scripts/run_invariants.py` : **`STATUT INVARIANTS : OK (0 HARD, 0 SOFT non acquitté)`** (`Niveaux 1–5 : PASS`).
- `pytest -v tests/test_data_invariants.py` : **`6 passed`**.

*Note d'hygiène : aucune rédaction du working paper lancée ; `data/raw/` reste strictement absent de l'index et de l'historique Git.*
