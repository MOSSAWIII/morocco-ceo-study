#!/usr/bin/env python3
"""Validation complète d'intégrité référentielle, de schéma et d'hygiène Git pour morocco-ceo-study.

Vérifie :
1. En-têtes exacts et encodage UTF-8 sans BOM de companies.csv, individuals.csv, mandates.csv.
2. Unicité et format slug (^[a-z0-9_]+$) de company_id, individual_id, mandate_id.
3. Validité de toutes les énumérations et colonnes booléennes / trivalentes.
4. Cohérence financière et logique dans companies.csv (incluant parent_group_id sans cycle).
5. Intégrité référentielle entre mandates.csv, companies.csv et individuals.csv (sans orphelins).
6. Couverture CEO : toute entité avec has_autonomous_ceo = true dispose d'un mandat courant
   (role_type = CEO, is_current_2026 = true), sauf vacance ou opacité explicitement marquée.
7. Cohérence des dates partielles et exactitude du score data_completeness_score (10 critères).
8. Traçabilité : source non vide et exempte d'URL de redirection ou de placeholder sur chaque ligne.
9. Validité syntaxique et structurelle de data/signals.jsonl.
10. Hygiène publique Git : data/raw/ ne doit contenir aucun fichier suivi (git ls-files data/raw/).
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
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
        "is_joint_venture",
        "is_holding_head",
        "is_public_agency",
        "has_autonomous_ceo",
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
    "mutual_or_cooperative",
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
VALID_TRIVALENTS = {"true", "false", "unknown"}

VALID_GENDERS = {"M", "F", "unknown"}
VALID_DEGREE_LEVELS = {
    "bac_plus_5",
    "ingenieur",
    "master",
    "doctorat",
    "mba",
    "licence",
    "bac_plus_4",
    "bac_plus_3",
    "self_taught",
    "unknown",
}
VALID_SCHOOL_CATEGORIES = {
    "fr_grande_ecole_ing",
    "fr_grande_ecole_com",
    "fr_university",
    "ma_grande_ecole_ing",
    "ma_grande_ecole_com",
    "ma_university",
    "intl_north_america",
    "intl_europe_other",
    "other_or_self_taught",
    "unknown",
}
VALID_HIGH_SCHOOL_TYPES = {"mission_fr", "public_ma", "private_ma", "foreign", "unknown"}
VALID_FUNCTIONS = {
    "finance_audit",
    "operations_engineering",
    "commercial_marketing",
    "strategy_consulting",
    "general_management",
    "public_administration",
    "legal_hr",
    "entrepreneur_founder",
    "unknown",
}
VALID_ROLE_TYPES = {"CEO", "COMEX_N1"}
VALID_ACCESSION_MODES = {
    "founder",
    "family_heir",
    "internal_promotion",
    "external_private_hire",
    "state_appointment",
    "foreign_parent_transfer",
    "unknown",
}

SLUG_RE = re.compile(r"^[a-z0-9_]+$")
ISO2_RE = re.compile(r"^[A-Z]{2}$")
DATE_FULL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PARTIAL_DATE_RE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
FORBIDDEN_SOURCE_TOKENS = (
    "vertexaisearch.cloud.google.com",
    "grounding-api-redirect",
    "TODO",
    "TBD",
    "PLACEHOLDER",
)


def check_source(src: str, ctx: str, errors: list[str]) -> None:
    s = src.strip()
    if not s:
        errors.append(f"[{ctx}] source vide")
        return
    for tok in FORBIDDEN_SOURCE_TOKENS:
        if tok.lower() in s.lower():
            errors.append(f"[{ctx}] source contient un jeton interdit ('{tok}') : {s}")


def compute_completeness(ind: dict[str, str], mandates_for_ind: list[dict[str, str]]) -> float:
    checks = [
        ind["gender"] in {"M", "F"},
        ind["primary_school_name"].strip() != "",
        ind["primary_school_category"] != "unknown",
        ind["primary_study_country"] != "unknown",
        ind["dominant_function_pre_ceo"] != "unknown",
        ind["public_sector_stint"] in {"true", "false"},
        ind["consulting_or_ib_stint"] in {"true", "false"},
        ind["international_career"] in {"true", "false"},
        any(m["start_date"].strip() != "" for m in mandates_for_ind),
        any(m["accession_mode"] != "unknown" for m in mandates_for_ind),
    ]
    return round(sum(checks) / len(checks), 2)


def validate_csv_headers(errors: list[str]) -> dict[str, list[dict[str, str]]]:
    loaded: dict[str, list[dict[str, str]]] = {}
    for filename, expected_cols in EXPECTED_HEADERS.items():
        path = DATA_DIR / filename
        if not path.exists():
            errors.append(f"[FICHIER] Manquant : data/{filename}")
            continue
        raw_bytes = path.read_bytes()
        if raw_bytes.startswith(b"\xef\xbb\xbf"):
            errors.append(f"[ENCODAGE] BOM UTF-8 détecté dans data/{filename}")
        with path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != expected_cols:
                errors.append(
                    f"[SCHEMA] En-têtes invalides dans data/{filename}.\n"
                    f"  Attendu : {expected_cols}\n"
                    f"  Obtenu  : {reader.fieldnames}"
                )
                continue
            loaded[filename] = list(reader)
    return loaded


def validate_companies(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> dict[str, dict[str, str]]:
    ids: list[str] = []
    by_id: dict[str, dict[str, str]] = {}

    bool_cols = (
        "is_consolidated_top_level",
        "is_joint_venture",
        "is_holding_head",
        "is_public_agency",
        "has_autonomous_ceo",
        "is_masi_2026",
        "in_longitudinal_panel_2000_2026",
        "in_n1_control_sample",
    )

    for idx, row in enumerate(rows, start=2):
        cid = row["company_id"].strip()
        if not cid or cid != row["company_id"] or not SLUG_RE.match(cid):
            errors.append(f"[companies.csv L{idx}] company_id invalide : '{row['company_id']}'")
            continue
        ids.append(cid)
        by_id[cid] = row

        if not row["company_name"].strip():
            errors.append(f"[companies.csv L{idx}] ({cid}) company_name vide")

        for bcol in bool_cols:
            if row[bcol] not in VALID_BOOLS:
                errors.append(f"[companies.csv L{idx}] ({cid}) {bcol}='{row[bcol]}' invalide")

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
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type manquant")
            if not ryear:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_year manquant")
        elif rmetric or ryear:
            warnings.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type/year renseigné sans montant")

        if ryear and (not re.match(r"^\d{4}$", ryear) or not (1995 <= int(ryear) <= 2026)):
            errors.append(f"[companies.csv L{idx}] ({cid}) revenue_year='{ryear}' hors plage [1995, 2026]")

        is_top = row["is_consolidated_top_level"] == "true"
        is_masi = row["is_masi_2026"] == "true"
        in_panel = row["in_longitudinal_panel_2000_2026"] == "true"
        in_n1 = row["in_n1_control_sample"] == "true"
        has_ceo = row["has_autonomous_ceo"] == "true"
        status = row["status_2026"]
        parent = row["parent_group_id"].strip()

        if parent and is_top:
            errors.append(f"[companies.csv L{idx}] ({cid}) parent_group_id='{parent}' mais is_consolidated_top_level=true")
        if status in {"merged", "delisted"} and is_top:
            errors.append(f"[companies.csv L{idx}] ({cid}) status_2026='{status}' mais is_consolidated_top_level=true")
        if status in {"merged", "delisted"} and is_masi:
            errors.append(f"[companies.csv L{idx}] ({cid}) status_2026='{status}' mais is_masi_2026=true")
        if status in {"merged", "delisted"} and has_ceo:
            errors.append(f"[companies.csv L{idx}] ({cid}) status_2026='{status}' mais has_autonomous_ceo=true")
        if is_masi and status != "active":
            errors.append(f"[companies.csv L{idx}] ({cid}) is_masi_2026=true exige status_2026=active")
        if is_masi and not in_panel:
            errors.append(f"[companies.csv L{idx}] ({cid}) is_masi_2026=true exige in_longitudinal_panel_2000_2026=true")
        if in_n1 and not is_masi:
            errors.append(f"[companies.csv L{idx}] ({cid}) in_n1_control_sample=true exige is_masi_2026=true")

        check_source(row["source_url"], f"companies.csv L{idx} {cid}", errors)

    for d, cnt in Counter(ids).items():
        if cnt > 1:
            errors.append(f"[companies.csv] company_id dupliqué : '{d}'")

    for cid, row in by_id.items():
        parent = row["parent_group_id"].strip()
        if not parent:
            continue
        if parent == cid:
            errors.append(f"[companies.csv] ({cid}) auto-référence parent_group_id")
            continue
        if parent not in by_id:
            errors.append(f"[companies.csv] ({cid}) parent_group_id='{parent}' introuvable")
            continue
        seen = {cid}
        cur = parent
        while cur:
            if cur in seen:
                errors.append(f"[companies.csv] Cycle détecté dans parent_group_id à partir de '{cid}'")
                break
            seen.add(cur)
            cur = by_id.get(cur, {}).get("parent_group_id", "").strip()

    return by_id


def validate_individuals(
    rows: list[dict[str, str]],
    mandates_by_ind: dict[str, list[dict[str, str]]],
    errors: list[str],
    warnings: list[str],
) -> dict[str, dict[str, str]]:
    ids: list[str] = []
    by_id: dict[str, dict[str, str]] = {}

    for idx, row in enumerate(rows, start=2):
        iid = row["individual_id"].strip()
        if not iid or iid != row["individual_id"] or not SLUG_RE.match(iid):
            errors.append(f"[individuals.csv L{idx}] individual_id invalide : '{row['individual_id']}'")
            continue
        ids.append(iid)
        by_id[iid] = row

        if not row["full_name"].strip():
            errors.append(f"[individuals.csv L{idx}] ({iid}) full_name vide")
        if row["gender"] not in VALID_GENDERS:
            errors.append(f"[individuals.csv L{idx}] ({iid}) gender='{row['gender']}' invalide")

        byr = row["birth_year"].strip()
        if byr and (not re.match(r"^\d{4}$", byr) or not (1920 <= int(byr) <= 2005)):
            errors.append(f"[individuals.csv L{idx}] ({iid}) birth_year='{byr}' invalide")

        nat = row["nationality"].strip()
        if not nat:
            errors.append(f"[individuals.csv L{idx}] ({iid}) nationality vide (utiliser 'unknown' si inconnue)")
        elif nat != "unknown":
            for part in nat.split(";"):
                if not ISO2_RE.match(part.strip()):
                    errors.append(f"[individuals.csv L{idx}] ({iid}) nationality code ISO-2 invalide : '{nat}'")

        if row["primary_degree_level"] not in VALID_DEGREE_LEVELS:
            errors.append(f"[individuals.csv L{idx}] ({iid}) primary_degree_level='{row['primary_degree_level']}' invalide")
        if row["primary_school_category"] not in VALID_SCHOOL_CATEGORIES:
            errors.append(f"[individuals.csv L{idx}] ({iid}) primary_school_category='{row['primary_school_category']}' invalide")

        sc = row["primary_study_country"].strip()
        if sc != "unknown" and not ISO2_RE.match(sc):
            errors.append(f"[individuals.csv L{idx}] ({iid}) primary_study_country='{sc}' invalide (ISO-2 ou 'unknown')")

        if row["high_school_type"] not in VALID_HIGH_SCHOOL_TYPES:
            errors.append(f"[individuals.csv L{idx}] ({iid}) high_school_type='{row['high_school_type']}' invalide")

        for tcol in ("public_sector_stint", "consulting_or_ib_stint", "international_career"):
            if row[tcol] not in VALID_TRIVALENTS:
                errors.append(f"[individuals.csv L{idx}] ({iid}) {tcol}='{row[tcol]}' invalide")

        if row["dominant_function_pre_ceo"] not in VALID_FUNCTIONS:
            errors.append(f"[individuals.csv L{idx}] ({iid}) dominant_function_pre_ceo='{row['dominant_function_pre_ceo']}' invalide")

        # Completeness score verification
        m_list = mandates_by_ind.get(iid, [])
        if not m_list:
            errors.append(f"[individuals.csv L{idx}] ({iid}) individu orphelin (aucun mandat dans mandates.csv)")
        expected_score = compute_completeness(row, m_list)
        try:
            actual_score = round(float(row["data_completeness_score"]), 2)
            if abs(actual_score - expected_score) > 0.001:
                errors.append(
                    f"[individuals.csv L{idx}] ({iid}) data_completeness_score={actual_score:.2f} "
                    f"!= attendu {expected_score:.2f}"
                )
        except ValueError:
            errors.append(f"[individuals.csv L{idx}] ({iid}) data_completeness_score='{row['data_completeness_score']}' invalide")

        check_source(row["source_urls"], f"individuals.csv L{idx} {iid}", errors)

    for d, cnt in Counter(ids).items():
        if cnt > 1:
            errors.append(f"[individuals.csv] individual_id dupliqué : '{d}'")

    return by_id


def validate_mandates(
    rows: list[dict[str, str]],
    companies_by_id: dict[str, dict[str, str]],
    individuals_by_id: dict[str, dict[str, str]],
    errors: list[str],
    warnings: list[str],
) -> tuple[dict[str, list[dict[str, str]]], dict[str, list[dict[str, str]]]]:
    ids: list[str] = []
    by_comp: dict[str, list[dict[str, str]]] = defaultdict(list)
    by_ind: dict[str, list[dict[str, str]]] = defaultdict(list)

    for idx, row in enumerate(rows, start=2):
        mid = row["mandate_id"].strip()
        if not mid or mid != row["mandate_id"] or not SLUG_RE.match(mid):
            errors.append(f"[mandates.csv L{idx}] mandate_id invalide : '{row['mandate_id']}'")
            continue
        ids.append(mid)

        cid = row["company_id"].strip()
        iid = row["individual_id"].strip()
        if cid not in companies_by_id:
            errors.append(f"[mandates.csv L{idx}] ({mid}) company_id='{cid}' introuvable dans companies.csv")
        if iid not in individuals_by_id:
            errors.append(f"[mandates.csv L{idx}] ({mid}) individual_id='{iid}' introuvable dans individuals.csv")

        if row["role_type"] not in VALID_ROLE_TYPES:
            errors.append(f"[mandates.csv L{idx}] ({mid}) role_type='{row['role_type']}' invalide")
        if not row["exact_title"].strip():
            errors.append(f"[mandates.csv L{idx}] ({mid}) exact_title vide")
        if row["is_current_2026"] not in VALID_BOOLS:
            errors.append(f"[mandates.csv L{idx}] ({mid}) is_current_2026='{row['is_current_2026']}' invalide")
        if row["accession_mode"] not in VALID_ACCESSION_MODES:
            errors.append(f"[mandates.csv L{idx}] ({mid}) accession_mode='{row['accession_mode']}' invalide")

        sd = row["start_date"].strip()
        if sd:
            if not PARTIAL_DATE_RE.match(sd):
                errors.append(f"[mandates.csv L{idx}] ({mid}) start_date='{sd}' format invalide")
            elif int(sd[:4]) > 2026 or int(sd[:4]) < 1950:
                errors.append(f"[mandates.csv L{idx}] ({mid}) start_date='{sd}' année hors plage [1950, 2026]")

        ed = row["end_date"].strip()
        if row["is_current_2026"] == "true" and ed:
            errors.append(f"[mandates.csv L{idx}] ({mid}) end_date doit être vide si is_current_2026=true")
        if ed and not PARTIAL_DATE_RE.match(ed):
            errors.append(f"[mandates.csv L{idx}] ({mid}) end_date='{ed}' format invalide")

        check_source(row["source_url"], f"mandates.csv L{idx} {mid}", errors)

        by_comp[cid].append(row)
        by_ind[iid].append(row)

    for d, cnt in Counter(ids).items():
        if cnt > 1:
            errors.append(f"[mandates.csv] mandate_id dupliqué : '{d}'")

    # Active CEO coverage check
    for cid, crow in companies_by_id.items():
        if crow["has_autonomous_ceo"] != "true":
            continue
        cur_ceos = [m for m in by_comp.get(cid, []) if m["role_type"] == "CEO" and m["is_current_2026"] == "true"]
        if not cur_ceos:
            notes = crow.get("notes", "")
            if "[VACANCE_DOCUMENTEE]" in notes or "[DIRIGEANT_NON_PUBLIC]" in notes:
                warnings.append(f"[COUVERTURE CEO] ({cid}) sans mandat courant — explicitement documenté dans notes")
            else:
                errors.append(
                    f"[COUVERTURE CEO] ({cid}) has_autonomous_ceo=true mais aucun mandat CEO courant "
                    f"(ajouter le mandat ou marquer [VACANCE_DOCUMENTEE]/[DIRIGEANT_NON_PUBLIC] dans notes)"
                )

    return by_comp, by_ind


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
        if not DATE_FULL_RE.match(str(obj["date"]).strip()):
            errors.append(f"[signals.jsonl L{idx}] Date invalide : '{obj['date']}'")
        check_source(str(obj["source"]), f"signals.jsonl L{idx}", errors)
        eid = str(obj["entity_id"]).strip()
        if eid not in valid_company_ids and not re.match(r"^(sector|market|masi|eep|panel|source|macro)_", eid):
            warnings.append(f"[signals.jsonl L{idx}] entity_id='{eid}' hors company_id (signal transversal)")
        count += 1
    return count


def validate_git_hygiene(errors: list[str]) -> None:
    try:
        res = subprocess.run(
            ["git", "ls-files", "data/raw/"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        tracked = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()]
        if tracked:
            errors.append(
                f"[HYGIENE GIT] {len(tracked)} fichier(s) suivis dans data/raw/ (doit être vide) : "
                + ", ".join(tracked[:5])
            )
    except FileNotFoundError:
        errors.append("[HYGIENE GIT] Commande git introuvable")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    loaded = validate_csv_headers(errors)
    comp_rows = loaded.get("companies.csv", [])
    ind_rows = loaded.get("individuals.csv", [])
    mand_rows = loaded.get("mandates.csv", [])

    companies_by_id = validate_companies(comp_rows, errors, warnings)

    mandates_by_ind: dict[str, list[dict[str, str]]] = defaultdict(list)
    for m in mand_rows:
        mandates_by_ind[m["individual_id"].strip()].append(m)

    individuals_by_id = validate_individuals(ind_rows, mandates_by_ind, errors, warnings)
    validate_mandates(mand_rows, companies_by_id, individuals_by_id, errors, warnings)
    sig_count = validate_signals(set(companies_by_id.keys()), errors, warnings)
    validate_git_hygiene(errors)

    print("=== VALIDATION MOROCCO-CEO-STUDY ===")
    print(f"companies.csv   : {len(comp_rows)} lignes")
    print(f"individuals.csv : {len(ind_rows)} lignes")
    print(f"mandates.csv    : {len(mand_rows)} lignes")
    print(f"signals.jsonl   : {sig_count} signaux")
    print(f"  - Consolidées actives (top-level) : {sum(1 for r in comp_rows if r['is_consolidated_top_level'] == 'true')}")
    print(f"  - MASI 2026 actives               : {sum(1 for r in comp_rows if r['is_masi_2026'] == 'true')}")
    print(f"  - has_autonomous_ceo = true       : {sum(1 for r in comp_rows if r['has_autonomous_ceo'] == 'true')}")
    print(f"  - is_joint_venture = true         : {sum(1 for r in comp_rows if r['is_joint_venture'] == 'true')}")
    print(f"  - is_holding_head = true          : {sum(1 for r in comp_rows if r['is_holding_head'] == 'true')}")
    print(f"  - is_public_agency = true         : {sum(1 for r in comp_rows if r['is_public_agency'] == 'true')}")
    print(f"  - Groupe de contrôle N-1 retenu   : {sum(1 for r in comp_rows if r['in_n1_control_sample'] == 'true')}")
    print(f"  - Entités merged / delisted       : {sum(1 for r in comp_rows if r['status_2026'] in {'merged', 'delisted'})}")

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
