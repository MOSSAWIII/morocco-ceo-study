# Morocco CEO Study

Working paper autonome sur les parcours et les mécanismes de sélection des dirigeants exécutifs (numéro 1 : PDG, DG ou Président du Directoire) des grandes entreprises marocaines.

## Structure du dépôt

```text
morocco-ceo-study/
├── README.md
├── docs/
│   ├── decisions_log.md
│   └── codebook.md
├── data/
│   ├── raw/                  # Extraits bruts ou listes sources horodatées
│   ├── companies.csv         # Univers consolidé des entreprises
│   ├── individuals.csv       # Initialisé vide (en-têtes uniquement dans ce packet)
│   ├── mandates.csv          # Initialisé vide (en-têtes uniquement dans ce packet)
│   └── signals.jsonl         # Signaux faibles et observations terrain
├── scripts/
│   └── validate_data.py      # Contrôle d'intégrité référentielle et de schéma
└── reports/
    └── packet1_calibration.md
```

## Principes méthodologiques

- **Pas de versioning artificiel** : aucun suffixe `v1`, `v2`, `v3` dans les noms de fichiers, dossiers ou tables. L'historique est assuré par Git.
- **Format auditable** : fichiers CSV encodés en UTF-8 (séparateur virgule `,`, guillemets standard, fins de ligne LF) et JSONL pour les signaux faibles.
- **Traçabilité absolue** : chaque ligne de `data/companies.csv` pointe vers une source vérifiable (URL canonique ou référence documentaire officielle précise). Aucune donnée n'est inventée ni interpolée ; toute valeur non vérifiée reste vide (`""`).
- **Non-rigidité tracée** : tout arbitrage méthodologique ou cas limite est documenté dans `docs/decisions_log.md`, et tout motif récurrent hors schéma initial est consigné dans `data/signals.jsonl`.

## Validation des données

```bash
python scripts/validate_data.py
```

Le script vérifie les en-têtes, l'unicité et le format des identifiants, les valeurs énumérées, la cohérence des relations `parent_group_id` / `is_consolidated_top_level`, la présence d'une source sur chaque ligne et la validité syntaxique de `data/signals.jsonl`.
