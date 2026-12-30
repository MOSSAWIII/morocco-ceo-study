#!/usr/bin/env python3
"""Validation d'intégrité référentielle et de schéma pour morocco-ceo-study.

Vérifie :
1. Présence et en-têtes exacts de data/companies.csv, data/individuals.csv, data/mandates.csv.
2. Unicité et format slug (^[a-z0-9_]+$) de company_id.
3. Validité de toutes les valeurs énumérées et booléennes.
4. Cohérence numérique des métriques financières (revenue_mad_millions, revenue_metric_type, revenue_year).
5. Intégrité référentielle et absence de cycles dans parent_group_id, cohérence avec is_consolidated_top_level.
6. Cohérence logique entre status_2026, is_masi_2026, in_longitudinal_panel_2000_2026 et in_n1_control_sample.
7. Traçabilité : source_url non vide, sans URL de redirection ni placeholder.
8. Validité syntaxique et structurelle de data/signals.jsonl.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

EXPECTED_HEADERS = {
    "companies.csv": [
        "company_id",
        "company_name",
        "parent_group_id",
        "is_consolidated_top_level",
        "sector",
        "ownership_regime",
        "is_masi_2026",
        "in_longitudinal_panel_2000_2026",
        "in_n1_control_sample",
        "revenue_mad_millions",
        "revenue_metric_type",
        "revenue_year",
        "governance_structure",
        "board_control_type",
        "comex_n1_public_available",
        "status_2026",
        "source_url",
        "notes",
    ],
    "individuals.csv": [
        "individual_id",
        "full_name",
        "gender",
        "birth_year",
        "nationality",
        "primary_degree_level",
        "primary_school_name",
        "primary_school_category",
        "primary_study_country",
        "secondary_degree_or_mba",
        "high_school_type",
        "public_sector_stint",
        "consulting_or_ib_stint",
        "international_career",
        "dominant_function_pre_ceo",
        "prior_key_employers",
        "data_completeness_score",
        "source_urls",
        "notes",
    ],
    "mandates.csv": [
        "mandate_id",
        "company_id",
        "individual_id",
        "role_type",
        "exact_title",
        "start_date",
        "end_date",
        "is_current_2026",
        "accession_mode",
        "source_url",
        "notes",
    ],
}

VALID_SECTORS = {
    "Banque",
    "Assurance",
    "Télécoms",
    "Énergie & Mines",
    "Industrie & Auto",
    "BTP & Immobilier",
    "Distribution & Agroalimentaire",
    "Transport & Logistique",
    "Santé",
    "Tech & Services",
    "Holding diversifié",
}

VALID_OWNERSHIP_REGIMES = {
    "listed_private",
    "eep_public",
    "unlisted_family",
    "foreign_subsidiary",
    "mixed_state_private",
}

VALID_REVENUE_METRICS = {"", "CA", "PNB", "Primes", "Actifs"}

VALID_GOVERNANCE_STRUCTURES = {
    "",
    "moniste_cumule",
    "moniste_dissocie",
    "dualiste",
    "eep_conseil_admin",
    "autre",
}

VALID_BOARD_CONTROL_TYPES = {
    "",
    "family",
    "state",
    "institutional_private",
    "foreign_parent",
    "dispersed",
}

VALID_COMEX_AVAILABILITY = {"", "true", "false", "unknown"}

VALID_STATUS_2026 = {"active", "merged", "delisted"}

VALID_BOOLS = {"true", "false"}

SLUG_RE = re.compile(r"^[a-z0-9_]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FORBIDDEN_SOURCE_TOKENS = (
    "vertexaisearch.cloud.google.com",
    "grounding-api-redirect",
    "TODO",
    "TBD",
    "PLACEHOLDER",
)


def validate_csv_headers(errors: list[str]) -> dict[str, list[dict[str, str]]]:
    loaded: dict[str, list[dict[str, str]]] = {}
    for filename, expected_cols in EXPECTED_HEADERS.items():
        path = DATA_DIR / filename
        if not path.exists():
            errors.append(f"[FICHIER] Manquant : data/{filename}")
            continue
        raw_bytes = path.read_bytes()
        if raw_bytes.startswith(b"\xef\xbb\xbf"):
            errors.append(f"[ENCODAGE] BOM UTF-8 détecté dans data/{filename} (utiliser UTF-8 sans BOM)")
        with path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != expected_cols:
                errors.append(
                    f"[SCHEMA] En-têtes invalides dans data/{filename}.\n"
                    f"  Attendu : {expected_cols}\n"
                    f"  Obtenu  : {reader.fieldnames}"
                )
                continue
            rows = list(reader)
            loaded[filename] = rows
    return loaded


def validate_companies(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> set[str]:
    ids: list[str] = []
    by_id: dict[str, dict[str, str]] = {}

    for idx, row in enumerate(rows, start=2):
        cid = row["company_id"].strip()
        if not cid:
            errors.append(f"[companies.csv L{idx}] company_id vide")
            continue
        if cid != row["company_id"]:
            errors.append(f"[companies.csv L{idx}] Espaces superflus autour de company_id='{row['company_id']}'")
        if not SLUG_RE.match(cid):
            errors.append(f"[companies.csv L{idx}] company_id invalide (slug attendu) : '{cid}'")
        ids.append(cid)
        by_id[cid] = row

        if not row["company_name"].strip():
            errors.append(f"[companies.csv L{idx}] ({cid}) company_name vide")

        for bcol in (
            "is_consolidated_top_level",
            "is_masi_2026",
            "in_longitudinal_panel_2000_2026",
            "in_n1_control_sample",
        ):
            if row[bcol] not in VALID_BOOLS:
                errors.append(f"[companies.csv L{idx}] ({cid}) {bcol}='{row[bcol]}' invalide (attendu true/false)")

        if row["sector"] not in VALID_SECTORS:
            errors.append(f"[companies.csv L{idx}] ({cid}) sector='{row['sector']}' invalide")

        if row["ownership_regime"] not in VALID_OWNERSHIP_REGIMES:
            errors.append(f"[companies.csv L{idx}] ({cid}) ownership_regime='{row['ownership_regime']}' invalide")

        if row["revenue_metric_type"] not in VALID_REVENUE_METRICS:
            errors.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type='{row['revenue_metric_type']}' invalide")

        if row["governance_structure"] not in VALID_GOVERNANCE_STRUCTURES:
            errors.append(f"[companies.csv L{idx}] ({cid}) governance_structure='{row['governance_structure']}' invalide")

        if row["board_control_type"] not in VALID_BOARD_CONTROL_TYPES:
            errors.append(f"[companies.csv L{idx}] ({cid}) board_control_type='{row['board_control_type']}' invalide")

        if row["comex_n1_public_available"] not in VALID_COMEX_AVAILABILITY:
            errors.append(f"[companies.csv L{idx}] ({cid}) comex_n1_public_available='{row['comex_n1_public_available']}' invalide")

        if row["status_2026"] not in VALID_STATUS_2026:
            errors.append(f"[companies.csv L{idx}] ({cid}) status_2026='{row['status_2026']}' invalide")

        # Revenue consistency
        rev = row["revenue_mad_millions"].strip()
        rmetric = row["revenue_metric_type"].strip()
        ryear = row["revenue_year"].strip()
        if rev:
            try:
                val = float(rev)
                if val <= 0:
                    errors.append(f"[companies.csv L{idx}] ({cid}) revenue_mad_millions={val} doit être > 0")
            except ValueError:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_mad_millions='{rev}' non numérique")
            if not rmetric:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type manquant alors que revenue_mad_millions est renseigné")
            if not ryear:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_year manquant alors que revenue_mad_millions est renseigné")
        else:
            if rmetric or ryear:
                warnings.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type/year renseigné sans revenue_mad_millions")

        if ryear:
            if not re.match(r"^\d{4}$", ryear) or not (1995 <= int(ryear) <= 2026):
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_year='{ryear}' hors plage [1995, 2026]")

        # Logical consistency
        is_top = row["is_consolidated_top_level"] == "true"
        is_masi = row["is_masi_2026"] == "true"
        in_panel = row["in_longitudinal_panel_2000_2026"] == "true"
        in_n1 = row["in_n1_control_sample"] == "true"
        status = row["status_2026"]
        parent = row["parent_group_id"].strip()

        if parent and is_top:
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence : parent_group_id='{parent}' mais is_consolidated_top_level=true")
        if status in {"merged", "delisted"} and is_top:
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence : status_2026='{status}' mais is_consolidated_top_level=true")
        if status in {"merged", "delisted"} and is_masi:
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence : status_2026='{status}' mais is_masi_2026=true")
        if is_masi and status != "active":
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence : is_masi_2026=true exige status_2026=active")
        if is_masi and not in_panel:
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence : is_masi_2026=true exige in_longitudinal_panel_2000_2026=true")
        if in_n1 and not is_masi:
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence : in_n1_control_sample=true exige is_masi_2026=true")

        # Source traceability
        src = row["source_url"].strip()
        if not src:
            errors.append(f"[companies.csv L{idx}] ({cid}) source_url vide")
        else:
            for tok in FORBIDDEN_SOURCE_TOKENS:
                if tok.lower() in src.lower():
                    errors.append(f"[companies.csv L{idx}] ({cid}) source_url contient un jeton interdit ('{tok}') : {src}")

    # Duplicate check
    dupes = [cid for cid, cnt in Counter(ids).items() if cnt > 1]
    for d in dupes:
        errors.append(f"[companies.csv] company_id dupliqué : '{d}'")

    # Parent referential integrity and cycle detection
    for cid, row in by_id.items():
        parent = row["parent_group_id"].strip()
        if not parent:
            continue
        if parent == cid:
            errors.append(f"[companies.csv] ({cid}) auto-référence dans parent_group_id")
            continue
        if parent not in by_id:
            errors.append(f"[companies.csv] ({cid}) parent_group_id='{parent}' introuvable dans company_id")
            continue
        # Cycle check
        seen = {cid}
        cur = parent
        while cur:
            if cur in seen:
                errors.append(f"[companies.csv] Cycle détecté dans parent_group_id à partir de '{cid}'")
                break
            seen.add(cur)
            cur = by_id.get(cur, {}).get("parent_group_id", "").strip()

    return set(by_id.keys())


def validate_signals(valid_company_ids: set[str], errors: list[str], warnings: list[str]) -> int:
    path = DATA_DIR / "signals.jsonl"
    if not path.exists():
        errors.append("[FICHIER] Manquant : data/signals.jsonl")
        return 0
    required_keys = {"date", "entity_id", "signal_type", "detail", "source"}
    count = 0
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"[signals.jsonl L{idx}] JSON invalide : {exc}")
            continue
        if not isinstance(obj, dict):
            errors.append(f"[signals.jsonl L{idx}] Chaque ligne doit être un objet JSON")
            continue
        missing = required_keys - set(obj.keys())
        if missing:
            errors.append(f"[signals.jsonl L{idx}] Clés manquantes : {sorted(missing)}")
            continue
        for k in required_keys:
            if not str(obj[k]).strip():
                errors.append(f"[signals.jsonl L{idx}] Clé '{k}' vide")
        if not DATE_RE.match(str(obj["date"]).strip()):
            errors.append(f"[signals.jsonl L{idx}] Format de date invalide (attendu YYYY-MM-DD) : '{obj['date']}'")
        src = str(obj["source"])
        for tok in FORBIDDEN_SOURCE_TOKENS:
            if tok.lower() in src.lower():
                errors.append(f"[signals.jsonl L{idx}] source contient un jeton interdit ('{tok}')")
        eid = str(obj["entity_id"]).strip()
        if eid not in valid_company_ids and not re.match(r"^(sector|market|masi|eep|panel|source|macro)_", eid):
            warnings.append(f"[signals.jsonl L{idx}] entity_id='{eid}' hors company_id (signal transversal présumé)")
        count += 1
    return count


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    loaded = validate_csv_headers(errors)
    company_rows = loaded.get("companies.csv", [])
    valid_ids = validate_companies(company_rows, errors, warnings)
    sig_count = validate_signals(valid_ids, errors, warnings)

    print("=== VALIDATION MOROCCO-CEO-STUDY ===")
    print(f"companies.csv   : {len(company_rows)} lignes")
    print(f"individuals.csv : {len(loaded.get('individuals.csv', []))} lignes")
    print(f"mandates.csv    : {len(loaded.get('mandates.csv', []))} lignes")
    print(f"signals.jsonl   : {sig_count} signaux")
    print(f"  - Consolidées actives (top-level) : {sum(1 for r in company_rows if r['is_consolidated_top_level'] == 'true')}")
    print(f"  - MASI 2026 actives               : {sum(1 for r in company_rows if r['is_masi_2026'] == 'true')}")
    print(f"  - Panel longitudinal 2000-2026    : {sum(1 for r in company_rows if r['in_longitudinal_panel_2000_2026'] == 'true')}")
    print(f"  - Groupe de contrôle N-1 retenu   : {sum(1 for r in company_rows if r['in_n1_control_sample'] == 'true')}")
    print(f"  - Entités merged / delisted       : {sum(1 for r in company_rows if r['status_2026'] in {'merged', 'delisted'})}")

    if warnings:
        print(f"\nAVERTISSEMENTS ({len(warnings)}) :")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nERREURS ({len(errors)}) :")
        for e in errors:
            print(f"  [ERR]  {e}")
        return 1

    print("\nSTATUT : OK (0 erreur)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
