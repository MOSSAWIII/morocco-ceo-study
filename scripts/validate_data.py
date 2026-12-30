#!/usr/bin/env python3
"""Validation complète d'intégrité référentielle, chronologique, anti-doublon et d'hygiène Git.

Contrôles :
1. En-têtes exacts et encodage UTF-8 sans BOM de companies.csv, individuals.csv, mandates.csv.
2. Unicité et format slug (^[a-z0-9_]+$) de company_id, individual_id, mandate_id.
3. Validité de toutes les énumérations et colonnes booléennes / trivalentes.
4. Cohérence financière et logique dans companies.csv (incluant parent_group_id sans cycle).
5. Intégrité référentielle entre mandates.csv, companies.csv et individuals.csv (sans orphelins).
6. Couverture CEO 2026 : toute entité avec has_autonomous_ceo = true dispose d'un mandat courant.
7. Cohérence chronologique des mandats (start_date <= end_date, end_date obligatoire si historique).
8. Détection des chevauchements anormaux (> 60 jours) entre mandats CEO sur un même company_id.
9. Détection de doublons potentiels dans individuals.csv (jetons inversés = erreur, distance <= 2 = avertissement).
10. Exactitude du score data_completeness_score (10 critères).
11. Traçabilité des sources (zéro URL de redirection ni placeholder).
12. Validité syntaxique et structurelle de data/signals.jsonl.
13. Hygiène publique Git : data/raw/ absent de l'index ET de tout l'historique Git.
"""

from __future__ import annotations

import calendar
import csv
import datetime as dt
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
        "company_id", "company_name", "parent_group_id", "is_consolidated_top_level",
        "sector", "ownership_regime", "is_joint_venture", "is_holding_head",
        "is_public_agency", "has_autonomous_ceo", "is_masi_2026",
        "in_longitudinal_panel_2000_2026", "in_n1_control_sample",
        "revenue_mad_millions", "revenue_metric_type", "revenue_year",
        "governance_structure", "board_control_type", "comex_n1_public_available",
        "status_2026", "source_url", "notes",
    ],
    "individuals.csv": [
        "individual_id", "full_name", "gender", "birth_year", "nationality",
        "primary_degree_level", "primary_school_name", "primary_school_category",
        "primary_study_country", "secondary_degree_or_mba", "high_school_type",
        "public_sector_stint", "consulting_or_ib_stint", "international_career",
        "dominant_function_pre_ceo", "prior_key_employers", "data_completeness_score",
        "source_urls", "notes",
    ],
    "mandates.csv": [
        "mandate_id", "company_id", "individual_id", "role_type", "exact_title",
        "start_date", "end_date", "is_current_2026", "accession_mode", "source_url", "notes",
    ],
}

VALID_SECTORS = {
    "Banque", "Assurance", "Télécoms", "Énergie & Mines", "Industrie & Auto",
    "BTP & Immobilier", "Distribution & Agroalimentaire", "Transport & Logistique",
    "Santé", "Tech & Services", "Holding diversifié",
}
VALID_OWNERSHIP_REGIMES = {
    "listed_private", "eep_public", "unlisted_family", "foreign_subsidiary",
    "mixed_state_private", "mutual_or_cooperative",
}
VALID_REVENUE_METRICS = {"", "CA", "PNB", "Primes", "Actifs"}
VALID_GOVERNANCE_STRUCTURES = {"", "moniste_cumule", "moniste_dissocie", "dualiste", "eep_conseil_admin", "autre"}
VALID_BOARD_CONTROL_TYPES = {"", "family", "state", "institutional_private", "foreign_parent", "dispersed"}
VALID_COMEX_AVAILABILITY = {"", "true", "false", "unknown"}
VALID_STATUS_2026 = {"active", "merged", "delisted"}
VALID_BOOLS = {"true", "false"}
VALID_TRIVALENTS = {"true", "false", "unknown"}
VALID_GENDERS = {"M", "F", "unknown"}
VALID_DEGREE_LEVELS = {
    "bac_plus_5", "ingenieur", "master", "doctorat", "mba",
    "licence", "bac_plus_4", "bac_plus_3", "self_taught", "unknown",
}
VALID_SCHOOL_CATEGORIES = {
    "fr_grande_ecole_ing", "fr_grande_ecole_com", "fr_university",
    "ma_grande_ecole_ing", "ma_grande_ecole_com", "ma_university",
    "intl_north_america", "intl_europe_other", "other_or_self_taught", "unknown",
}
VALID_HIGH_SCHOOL_TYPES = {"mission_fr", "public_ma", "private_ma", "foreign", "unknown"}
VALID_FUNCTIONS = {
    "finance_audit", "operations_engineering", "commercial_marketing",
    "strategy_consulting", "general_management", "public_administration",
    "legal_hr", "entrepreneur_founder", "unknown",
}
VALID_ROLE_TYPES = {"CEO", "COMEX_N1"}
VALID_ACCESSION_MODES = {
    "founder", "family_heir", "internal_promotion", "external_private_hire",
    "state_appointment", "foreign_parent_transfer", "unknown",
}

SLUG_RE = re.compile(r"^[a-z0-9_]+$")
ISO2_RE = re.compile(r"^[A-Z]{2}$")
DATE_FULL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PARTIAL_DATE_RE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
FORBIDDEN_SOURCE_TOKENS = (
    "vertexaisearch.cloud.google.com",
    "grounding-api-redirect",
    "TODO", "TBD", "PLACEHOLDER",
)
CUTOFF_DATE = dt.date(2026, 12, 30)


def check_source(src: str, ctx: str, errors: list[str]) -> None:
    s = src.strip()
    if not s:
        errors.append(f"[{ctx}] source vide")
        return
    for tok in FORBIDDEN_SOURCE_TOKENS:
        if tok.lower() in s.lower():
            errors.append(f"[{ctx}] source contient un jeton interdit ('{tok}') : {s}")


def parse_partial_bounds(s: str) -> tuple[dt.date, dt.date] | None:
    s = s.strip()
    if not s or not PARTIAL_DATE_RE.match(s):
        return None
    parts = s.split("-")
    y = int(parts[0])
    if len(parts) == 1:
        return dt.date(y, 1, 1), dt.date(y, 12, 31)
    m = int(parts[1])
    if not (1 <= m <= 12):
        return None
    last_day = calendar.monthrange(y, m)[1]
    if len(parts) == 2:
        return dt.date(y, m, 1), dt.date(y, m, last_day)
    d = int(parts[2])
    try:
        exact = dt.date(y, m, d)
        return exact, exact
    except ValueError:
        return None


def levenshtein_le2(a: str, b: str) -> int:
    if abs(len(a) - len(b)) > 2:
        return 3
    if a == b:
        return 0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        row_min = i
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            val = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
            cur.append(val)
            if val < row_min:
                row_min = val
        if row_min > 2:
            return 3
        prev = cur
    return prev[-1]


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
        if path.read_bytes().startswith(b"\xef\xbb\xbf"):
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
        "is_consolidated_top_level", "is_joint_venture", "is_holding_head",
        "is_public_agency", "has_autonomous_ceo", "is_masi_2026",
        "in_longitudinal_panel_2000_2026", "in_n1_control_sample",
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

        rev, rmetric, ryear = row["revenue_mad_millions"].strip(), row["revenue_metric_type"].strip(), row["revenue_year"].strip()
        if rev:
            try:
                if float(rev) <= 0:
                    errors.append(f"[companies.csv L{idx}] ({cid}) revenue_mad_millions={rev} doit être > 0")
            except ValueError:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_mad_millions='{rev}' non numérique")
            if not rmetric:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type manquant")
            if not ryear:
                errors.append(f"[companies.csv L{idx}] ({cid}) revenue_year manquant")
        elif rmetric or ryear:
            warnings.append(f"[companies.csv L{idx}] ({cid}) revenue_metric_type/year renseigné sans montant")

        if ryear and (not re.match(r"^\d{4}$", ryear) or not (1995 <= int(ryear) <= 2026)):
            errors.append(f"[companies.csv L{idx}] ({cid}) revenue_year='{ryear}' hors plage")

        is_top = row["is_consolidated_top_level"] == "true"
        is_masi = row["is_masi_2026"] == "true"
        in_panel = row["in_longitudinal_panel_2000_2026"] == "true"
        in_n1 = row["in_n1_control_sample"] == "true"
        has_ceo = row["has_autonomous_ceo"] == "true"
        status = row["status_2026"]
        parent = row["parent_group_id"].strip()

        if parent and is_top:
            errors.append(f"[companies.csv L{idx}] ({cid}) parent_group_id='{parent}' mais is_consolidated_top_level=true")
        if status in {"merged", "delisted"} and (is_top or is_masi or has_ceo):
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence status='{status}' avec flags actifs")
        if is_masi and (status != "active" or not in_panel):
            errors.append(f"[companies.csv L{idx}] ({cid}) incohérence is_masi_2026=true")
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
        if parent == cid or parent not in by_id:
            errors.append(f"[companies.csv] ({cid}) parent_group_id='{parent}' invalide")
            continue
        seen, cur = {cid}, parent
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
    token_sets: dict[tuple[str, ...], list[str]] = defaultdict(list)

    for idx, row in enumerate(rows, start=2):
        iid = row["individual_id"].strip()
        if not iid or iid != row["individual_id"] or not SLUG_RE.match(iid):
            errors.append(f"[individuals.csv L{idx}] individual_id invalide : '{row['individual_id']}'")
            continue
        ids.append(iid)
        by_id[iid] = row
        # Inverted-name duplicate check (ignore single-token ids)
        toks = tuple(sorted(t for t in iid.split("_") if t not in {"el", "al", "ben", "de", "la", "du"}))
        if len(toks) >= 2:
            token_sets[toks].append(iid)

        if not row["full_name"].strip():
            errors.append(f"[individuals.csv L{idx}] ({iid}) full_name vide")
        if row["gender"] not in VALID_GENDERS:
            errors.append(f"[individuals.csv L{idx}] ({iid}) gender='{row['gender']}' invalide")
        byr = row["birth_year"].strip()
        if byr and (not re.match(r"^\d{4}$", byr) or not (1910 <= int(byr) <= 2005)):
            errors.append(f"[individuals.csv L{idx}] ({iid}) birth_year='{byr}' invalide")
        nat = row["nationality"].strip()
        if not nat:
            errors.append(f"[individuals.csv L{idx}] ({iid}) nationality vide")
        elif nat != "unknown":
            for part in nat.split(";"):
                if not ISO2_RE.match(part.strip()):
                    errors.append(f"[individuals.csv L{idx}] ({iid}) nationality ISO-2 invalide : '{nat}'")
        if row["primary_degree_level"] not in VALID_DEGREE_LEVELS:
            errors.append(f"[individuals.csv L{idx}] ({iid}) primary_degree_level='{row['primary_degree_level']}' invalide")
        if row["primary_school_category"] not in VALID_SCHOOL_CATEGORIES:
            errors.append(f"[individuals.csv L{idx}] ({iid}) primary_school_category='{row['primary_school_category']}' invalide")
        sc = row["primary_study_country"].strip()
        if sc != "unknown" and not ISO2_RE.match(sc):
            errors.append(f"[individuals.csv L{idx}] ({iid}) primary_study_country='{sc}' invalide")
        if row["high_school_type"] not in VALID_HIGH_SCHOOL_TYPES:
            errors.append(f"[individuals.csv L{idx}] ({iid}) high_school_type='{row['high_school_type']}' invalide")
        for tcol in ("public_sector_stint", "consulting_or_ib_stint", "international_career"):
            if row[tcol] not in VALID_TRIVALENTS:
                errors.append(f"[individuals.csv L{idx}] ({iid}) {tcol}='{row[tcol]}' invalide")
        if row["dominant_function_pre_ceo"] not in VALID_FUNCTIONS:
            errors.append(f"[individuals.csv L{idx}] ({iid}) dominant_function_pre_ceo='{row['dominant_function_pre_ceo']}' invalide")

        m_list = mandates_by_ind.get(iid, [])
        if not m_list:
            errors.append(f"[individuals.csv L{idx}] ({iid}) individu orphelin (aucun mandat)")
        expected_score = compute_completeness(row, m_list)
        try:
            actual_score = round(float(row["data_completeness_score"]), 2)
            if abs(actual_score - expected_score) > 0.001:
                errors.append(f"[individuals.csv L{idx}] ({iid}) data_completeness_score={actual_score:.2f} != {expected_score:.2f}")
        except ValueError:
            errors.append(f"[individuals.csv L{idx}] ({iid}) data_completeness_score='{row['data_completeness_score']}' invalide")

        check_source(row["source_urls"], f"individuals.csv L{idx} {iid}", errors)

    for d, cnt in Counter(ids).items():
        if cnt > 1:
            errors.append(f"[individuals.csv] individual_id dupliqué : '{d}'")

    # Inverted/token-permutation duplicates -> blocking error
    for toks, matching in token_sets.items():
        if len(set(matching)) > 1:
            errors.append(f"[DOUBLON INDIVIDU] Mêmes jetons normalisés (nom inversé/variante) : {sorted(set(matching))}")

    # Close Levenshtein pairs (distance <= 2 on slugs) -> warning
    unique_ids = sorted(set(ids))
    for i in range(len(unique_ids)):
        a = unique_ids[i]
        for j in range(i + 1, len(unique_ids)):
            b = unique_ids[j]
            if a[0] != b[0]:
                continue
            if levenshtein_le2(a, b) <= 2:
                warnings.append(f"[PROXIMITÉ NOM] Vérifier doublon potentiel : '{a}' vs '{b}'")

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

        cid, iid = row["company_id"].strip(), row["individual_id"].strip()
        if cid not in companies_by_id:
            errors.append(f"[mandates.csv L{idx}] ({mid}) company_id='{cid}' introuvable")
        if iid not in individuals_by_id:
            errors.append(f"[mandates.csv L{idx}] ({mid}) individual_id='{iid}' introuvable")
        if row["role_type"] not in VALID_ROLE_TYPES:
            errors.append(f"[mandates.csv L{idx}] ({mid}) role_type='{row['role_type']}' invalide")
        if not row["exact_title"].strip():
            errors.append(f"[mandates.csv L{idx}] ({mid}) exact_title vide")
        if row["is_current_2026"] not in VALID_BOOLS:
            errors.append(f"[mandates.csv L{idx}] ({mid}) is_current_2026='{row['is_current_2026']}' invalide")
        if row["accession_mode"] not in VALID_ACCESSION_MODES:
            errors.append(f"[mandates.csv L{idx}] ({mid}) accession_mode='{row['accession_mode']}' invalide")

        sd, ed = row["start_date"].strip(), row["end_date"].strip()
        s_bounds = parse_partial_bounds(sd) if sd else None
        e_bounds = parse_partial_bounds(ed) if ed else None

        if sd and s_bounds is None:
            errors.append(f"[mandates.csv L{idx}] ({mid}) start_date='{sd}' format/valeur invalide")
        elif s_bounds and int(sd[:4]) > 2026:
            errors.append(f"[mandates.csv L{idx}] ({mid}) start_date='{sd}' > 2026")
        elif s_bounds and int(sd[:4]) < 1945:
            errors.append(f"[mandates.csv L{idx}] ({mid}) start_date='{sd}' < 1945")

        if ed and e_bounds is None:
            errors.append(f"[mandates.csv L{idx}] ({mid}) end_date='{ed}' format/valeur invalide")

        if row["is_current_2026"] == "true" and ed:
            errors.append(f"[mandates.csv L{idx}] ({mid}) end_date doit être vide si is_current_2026=true")
        if row["is_current_2026"] == "false" and not ed:
            if "[FIN_NON_DATEE]" in row.get("notes", ""):
                warnings.append(f"[CHRONOLOGIE] ({mid}) historique sans end_date — documenté [FIN_NON_DATEE]")
            else:
                errors.append(f"[mandates.csv L{idx}] ({mid}) is_current_2026=false exige end_date")

        if s_bounds and e_bounds and s_bounds[0] > e_bounds[1]:
            errors.append(f"[mandates.csv L{idx}] ({mid}) start_date='{sd}' > end_date='{ed}'")

        check_source(row["source_url"], f"mandates.csv L{idx} {mid}", errors)
        by_comp[cid].append(row)
        by_ind[iid].append(row)

    for d, cnt in Counter(ids).items():
        if cnt > 1:
            errors.append(f"[mandates.csv] mandate_id dupliqué : '{d}'")

    # Check no (company_id, individual_id) is simultaneously current CEO and current COMEX_N1
    cur_ceo_pairs: set[tuple[str, str]] = set()
    cur_n1_pairs: set[tuple[str, str]] = set()
    for m in rows:
        if m["is_current_2026"] != "true":
            continue
        pair = (m["company_id"].strip(), m["individual_id"].strip())
        if m["role_type"] == "CEO":
            cur_ceo_pairs.add(pair)
        elif m["role_type"] == "COMEX_N1":
            cur_n1_pairs.add(pair)
    both = cur_ceo_pairs & cur_n1_pairs
    for cid, iid in sorted(both):
        errors.append(f"[SYMÉTRIE N-1] ({cid}) {iid} présent simultanément en CEO courant et COMEX_N1 courant")

    # Check all 25 in_n1_control_sample=true companies have COMEX_N1 mandates (and none outside)
    for cid, crow in companies_by_id.items():
        n1_cnt = sum(1 for m in by_comp.get(cid, []) if m["role_type"] == "COMEX_N1" and m["is_current_2026"] == "true")
        if crow["in_n1_control_sample"] == "true" and n1_cnt == 0:
            errors.append(f"[COUVERTURE N-1] ({cid}) in_n1_control_sample=true mais aucun mandat COMEX_N1 courant")
        elif crow["in_n1_control_sample"] == "false" and n1_cnt > 0:
            warnings.append(f"[COUVERTURE N-1] ({cid}) comporte {n1_cnt} mandat(s) COMEX_N1 hors in_n1_control_sample")

    # Active CEO coverage check
    for cid, crow in companies_by_id.items():
        if crow["has_autonomous_ceo"] != "true":
            continue
        cur_ceos = [m for m in by_comp.get(cid, []) if m["role_type"] == "CEO" and m["is_current_2026"] == "true"]
        if not cur_ceos:
            notes = crow.get("notes", "")
            if "[VACANCE_DOCUMENTEE]" in notes or "[DIRIGEANT_NON_PUBLIC]" in notes:
                warnings.append(f"[COUVERTURE CEO] ({cid}) sans mandat courant — documenté dans notes")
            else:
                errors.append(f"[COUVERTURE CEO] ({cid}) has_autonomous_ceo=true sans mandat CEO courant")

    # Abnormal CEO mandate overlap detection (> 60 days using conservative inner bounds)
    for cid, ml in by_comp.items():
        ceos = [m for m in ml if m["role_type"] == "CEO"]
        for i in range(len(ceos)):
            m1 = ceos[i]
            s1 = parse_partial_bounds(m1["start_date"])
            e1 = (CUTOFF_DATE, CUTOFF_DATE) if m1["is_current_2026"] == "true" else parse_partial_bounds(m1["end_date"])
            if not s1 or not e1:
                continue
            # Inner conservative interval: starts at latest possible start, ends at earliest possible end
            in_s1, in_e1 = s1[1], e1[0]
            if in_s1 >= in_e1:
                continue
            for j in range(i + 1, len(ceos)):
                m2 = ceos[j]
                if "[CO_DG]" in m1.get("notes", "") or "[CO_DG]" in m2.get("notes", ""):
                    continue
                s2 = parse_partial_bounds(m2["start_date"])
                e2 = (CUTOFF_DATE, CUTOFF_DATE) if m2["is_current_2026"] == "true" else parse_partial_bounds(m2["end_date"])
                if not s2 or not e2:
                    continue
                in_s2, in_e2 = s2[1], e2[0]
                if in_s2 >= in_e2:
                    continue
                ov_start = max(in_s1, in_s2)
                ov_end = min(in_e1, in_e2)
                ov_days = (ov_end - ov_start).days
                if ov_days > 60:
                    errors.append(
                        f"[CHEVAUCHEMENT CEO] ({cid}) {m1['individual_id']} ({m1['start_date']}..{m1['end_date'] or '2026'}) "
                        f"vs {m2['individual_id']} ({m2['start_date']}..{m2['end_date'] or '2026'}) : {ov_days} jours"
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
            errors.append(f"[signals.jsonl L{idx}] Doit être un objet JSON")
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
        res_idx = subprocess.run(["git", "ls-files", "data/raw/"], cwd=str(ROOT), capture_output=True, text=True, check=False)
        tracked = [ln.strip() for ln in res_idx.stdout.splitlines() if ln.strip()]
        if tracked:
            errors.append(f"[HYGIENE GIT] {len(tracked)} fichier(s) suivis dans data/raw/")

        res_hist = subprocess.run(["git", "log", "--all", "--stat", "--", "data/raw"], cwd=str(ROOT), capture_output=True, text=True, check=False)
        if res_hist.stdout.strip():
            errors.append("[HYGIENE GIT] data/raw/ apparaît encore dans git log --all --stat -- data/raw")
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

    hist_m = sum(1 for m in mand_rows if m["role_type"] == "CEO" and m["is_current_2026"] == "false")
    cur_m = sum(1 for m in mand_rows if m["role_type"] == "CEO" and m["is_current_2026"] == "true")
    n1_m = sum(1 for m in mand_rows if m["role_type"] == "COMEX_N1" and m["is_current_2026"] == "true")

    print("=== VALIDATION MOROCCO-CEO-STUDY ===")
    print(f"companies.csv   : {len(comp_rows)} lignes (panel 2000-2026 : {sum(1 for r in comp_rows if r['in_longitudinal_panel_2000_2026']=='true')}, échantillon N-1 : {sum(1 for r in comp_rows if r['in_n1_control_sample']=='true')})")
    print(f"individuals.csv : {len(ind_rows)} dirigeants uniques")
    print(f"mandates.csv    : {len(mand_rows)} mandats ({cur_m} CEO courants 2026 + {hist_m} CEO historiques 2000-2025 + {n1_m} COMEX_N1 courants)")
    print(f"signals.jsonl   : {sig_count} signaux")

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
