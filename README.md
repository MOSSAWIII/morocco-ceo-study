# Morocco CEO Study

Working paper autonome sur les parcours et les mécanismes de sélection des dirigeants exécutifs (numéro 1 : PDG, DG ou Président du Directoire) des grandes entreprises marocaines (panel longitudinal 2000–2026, groupe de contrôle `COMEX_N1`, conseils croisés Top 25 MASI et capital institutionnel).

## Structure du dépôt

```text
morocco-ceo-study/
├── README.md
├── docs/
│   ├── decisions_log.md          # Journal méthodologique et arbitrages tracés
│   └── codebook.md               # Nomenclature et limites connues des variables
├── data/
│   ├── raw/                      # Sources locales brutes (strictement ignoré par Git)
│   ├── companies.csv             # Univers des entreprises (actives, panel, historiques)
│   ├── individuals.csv           # Profils biographiques publics et dédupliqués
│   ├── mandates.csv              # Mandats CEO (2000–2026) et COMEX_N1 + regime_at_mandate_start
│   ├── board_seats.csv           # Sièges des conseils d'administration (Top 25 MASI)
│   ├── institutional_roles.csv   # Rôles institutionnels vérifiés (CGEM, État, régulateurs)
│   ├── invariant_exceptions.json # Exceptions SOFT FLAG documentées et sourcées
│   └── signals.jsonl             # Signaux faibles et observations terrain horodatées
├── scripts/
│   ├── validate_data.py          # Contrôles d'intégrité, URLs profondes et hygiène Git
│   ├── run_invariants.py         # Lanceur de la suite d'invariants multi-granularités
│   └── analysis/                 # Modules reproductibles (run_all.py + modules 1 à 7)
├── tests/
│   └── test_data_invariants.py   # Suite pérenne pytest (HARD FAIL / SOFT FLAG)
├── notebooks/                    # Bibliothèque de 7 notebooks exécutés et pédagogiques
└── reports/
    ├── tables/                   # 34 tableaux numériques CSV générés par run_all.py
    └── packet*.md                # Rapports de calibration, d'audits et d'analyses
```

## Notebooks pédagogiques et exploratoires (`notebooks/`)

Tous les notebooks sont **exécutés de bout en bout**, **100 % reproductibles** (lecture directe depuis `../data/*.csv` et `../scripts/analysis/common.py`, aucun chiffre codé en dur) et directement lisibles sur GitHub :

| Notebook | Sujet |
|---|---|
| [`00_eda_brut_exploration.ipynb`](notebooks/00_eda_brut_exploration.ipynb) | Exploration brute ouverte des 5 tables CSV et de `signals.jsonl` (sans thèse prédéfinie) |
| [`01_photographie_2026_et_gouvernance.ipynb`](notebooks/01_photographie_2026_et_gouvernance.ipynb) | Portrait 2026, actionnariat vs secteur, groupes racines indépendants et structures de gouvernance |
| [`02_la_derniere_marche_n1_vers_pdg.ipynb`](notebooks/02_la_derniere_marche_n1_vers_pdg.ipynb) | Passage `COMEX_N1 → CEO` : pourcentages, régression pénalisée de Firth, forest plot et plafond fonctionnel |
| [`03_histoire_2000_2026_et_vieillissement.ipynb`](notebooks/03_histoire_2000_2026_et_vieillissement.ipynb) | Dynamiques 2000–2026, périmètre constant, mécanisme du vieillissement, IPW et point de bascule MNAR |
| [`04_duree_des_mandats_et_survie.ipynb`](notebooks/04_duree_des_mandats_et_survie.ipynb) | Analyse de survie Kaplan-Meier, censure à droite, régime statique 2026 vs `regime_at_mandate_start` |
| [`05_reseaux_incubateurs_conseils_institutions.ipynb`](notebooks/05_reseaux_incubateurs_conseils_institutions.ipynb) | Incubateurs consolidés, graphe des 25 conseils MASI et chronologie `PRE_CEO` vs `POST_CEO` des institutions |
| [`06_cas_deviants_et_femmes_pdg.ipynb`](notebooks/06_cas_deviants_et_femmes_pdg.ipynb) | Femmes PDG actives, décomposition *leave-one-out* du surcoût d'âge et profils qui franchissent les filtres |

## Principes méthodologiques

- **Pas de versioning artificiel** : aucun suffixe `v1`, `v2`, `v3` dans les noms de fichiers, dossiers ou tables. L'historique est assuré par Git.
- **Format auditable** : fichiers CSV UTF-8 (séparateur `,`, guillemets standard, LF) et JSONL pour les signaux faibles.
- **Traçabilité publique stricte** : chaque ligne repose sur des sources publiques vérifiables (liens profonds Grade A/B). Aucune donnée personnelle privée ni donnée interpolée dans les CSV. Les fichiers bruts tiers (`data/raw/`) sont exclus du dépôt public (index et historique Git).
- **Non-rigidité tracée** : tout arbitrage méthodologique ou cas limite est documenté dans `docs/decisions_log.md`.

## Validation et reproductibilité

```bash
python scripts/validate_data.py
python scripts/run_invariants.py
pytest -v tests/test_data_invariants.py
python scripts/analysis/run_all.py
```

Le dépôt exécute des contrôles de schéma, de liens profonds, de canonisation, d'absence de `data/raw/` dans Git, ainsi qu'une suite d'invariants multi-granularités (biologie, chronologie, cohérence inter-tables, unités financières et sorties analytiques).
