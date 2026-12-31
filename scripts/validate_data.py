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
14. Nettoyage prior_key_employers : aucun employeur courant (ou dernier mandat si historique-only) ne doit figurer dans prior_key_employers ([EMPLOYEUR_COURANT_DANS_PRIOR]).
15. Traçabilité URLs profondes : taux de liens profonds dans companies.csv, individuals.csv et mandates.csv (avertissement si CEO Top 25 sans lien profond).
16. Cohérence école / catégorie / pays (erreur bloquante sur incohérence pays ou école sans catégorie hors [ECOLE_NON_CATEGORISEE]).
17. Trous chronologiques >= 2 ans dans le panel 2000-2026 (avertissement hors [VACANCE_DOCUMENTEE] / [GAP_DOCUMENTE]).
18. Cohérence âge à la prise de poste (erreur bloquante si < 18 ou > 95 ans).
19. Cohérence gouvernance / titre / régime (erreur bloquante sur contradiction flagrante).
20. Canonisation écoles (#20 [ECOLE_CANON]).
21. Canonisation employeurs antérieurs (#21 [EMPLOYEUR_CANON]).
22. Tri ISO-2 des doubles nationalités (#22 [NATIONALITE_CANON]).
23. Chevauchements stricts CEO (#23 [CHEVAUCHEMENT_STRICT_CEO]).
24. Format et plage de graduation_year (#24 [GRADUATION_YEAR], interdit sur Autodidacte).
25. Cohérence générationnelle birth_year / graduation_year (18 à 45 ans, #25 [AGE_DIPLOME_INCOHERENT]).
"""

from __future__ import annotations

import calendar
import csv
import datetime as dt
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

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
        "primary_study_country", "graduation_year", "secondary_degree_or_mba", "high_school_type",
        "public_sector_stint", "consulting_or_ib_stint", "international_career",
        "dominant_function_pre_ceo", "prior_key_employers", "data_completeness_score",
        "source_urls", "notes",
    ],
    "mandates.csv": [
        "mandate_id", "company_id", "individual_id", "role_type", "exact_title",
        "start_date", "end_date", "is_current_2026", "accession_mode",
        "regime_at_mandate_start", "source_url", "notes",
    ],
    "board_seats.csv": [
        "seat_id", "company_id", "director_id", "director_name", "individual_id",
        "seat_role", "representing_entity", "is_independent", "is_female",
        "board_type", "reference_year", "source_url", "notes",
    ],
    "institutional_roles.csv": [
        "inst_role_id", "individual_id", "institution_category", "institution_name",
        "role_title", "start_year", "end_year", "is_current_2026", "timing_vs_ceo", "source_url", "notes",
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
VALID_REVENUE_METRICS = {"", "CA", "PNB", "Primes", "Cotisations", "Actifs"}
VALID_GOVERNANCE_STRUCTURES = {"", "moniste_cumule", "moniste_dissocie", "dualiste", "eep_conseil_admin", "autre"}
VALID_BOARD_CONTROL_TYPES = {"", "family", "state", "institutional_private", "foreign_parent", "dispersed"}
VALID_COMEX_AVAILABILITY = {"true", "false", "unknown", "not_in_n1_sample"}
VALID_TIMING_VS_CEO = {"pre_ceo", "same_year", "post_ceo", "n1_only", "unknown"}
VALID_SIGNAL_TYPES = {
    "leadership_transition",
    "governance_change",
    "ownership_ma_change",
    "revolving_door",
    "n1_pipeline_event",
    "board_interlock",
    "institutional_role",
    "short_interim_excluded",
    "data_quality_fix",
    "data_gap_opacity",
    "methodology_note",
    "sector_macro_trend",
}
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
        if tok.isalpha():
            hit = re.search(rf"\b{re.escape(tok)}\b", s, flags=re.IGNORECASE) is not None
        else:
            hit = tok.lower() in s.lower()
        if hit:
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
        ind["birth_year"].strip() != "",
        ind["graduation_year"].strip() != "",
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
        gyr = row["graduation_year"].strip()
        if gyr:
            if not re.match(r"^\d{4}$", gyr) or not (1935 <= int(gyr) <= 2026):
                errors.append(f"[GRADUATION_YEAR] ({iid}) graduation_year='{gyr}' invalide")
            elif row["primary_school_name"].strip() == "Autodidacte" or row["primary_school_category"] == "other_or_self_taught":
                errors.append(f"[GRADUATION_YEAR] ({iid}) graduation_year='{gyr}' interdit pour Autodidacte / other_or_self_taught")
            elif byr and re.match(r"^\d{4}$", byr):
                gap = int(gyr) - int(byr)
                if gap < 18 or gap > 45:
                    errors.append(f"[AGE_DIPLOME_INCOHERENT] ({iid}) birth_year={byr}, graduation_year={gyr} (écart={gap} ans)")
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
        if row["regime_at_mandate_start"] not in VALID_OWNERSHIP_REGIMES:
            errors.append(f"[mandates.csv L{idx}] ({mid}) regime_at_mandate_start='{row['regime_at_mandate_start']}' invalide")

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
        if str(obj["signal_type"]).strip() not in VALID_SIGNAL_TYPES:
            errors.append(f"[signals.jsonl L{idx}] signal_type hors taxonomie canonique : '{obj['signal_type']}'")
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


EXACT_SELF_ALIASES: dict[str, set[str]] = {
    "bcp": {"bcp", "banque centrale populaire", "groupe banque populaire", "gbp"},
    "attijariwafa_bank": {"attijariwafa bank", "attijariwafa", "awb", "atw"},
    "bank_of_africa": {"bank of africa", "bmce bank", "bmce", "boa", "bmce bank of africa"},
    "maroc_telecom": {"maroc telecom", "iam", "ittissalat al maghrib"},
    "ocp_group": {"ocp", "ocp group", "groupe ocp", "office cherifien des phosphates"},
    "royal_air_maroc": {"royal air maroc", "ram"},
    "cih_bank": {"cih", "cih bank", "credit immobilier et hotelier"},
    "credit_du_maroc": {"credit du maroc", "cdm"},
    "cfg_bank": {"cfg bank", "cfg group", "cfg"},
    "cdg": {"cdg", "caisse de depot et de gestion"},
    "holcim_maroc": {"holcim maroc", "lafargeholcim maroc", "lafarge maroc", "lafarge ciments", "lafarge ciments maroc", "lafargeholcim"},
    "holcim_maroc_legacy": {"holcim maroc", "lafargeholcim maroc", "lafarge maroc", "lafarge ciments", "lafarge ciments maroc", "lafargeholcim"},
    "lafarge_ciments": {"lafarge ciments", "lafarge maroc", "lafargeholcim maroc", "holcim maroc", "lafargeholcim"},
    "totalenergies_marketing_maroc": {"totalenergies marketing maroc", "totalenergies maroc", "total maroc", "totalenergies"},
    "sni": {"sni", "sni al mada", "societe nationale d investissement"},
    "la_marocaine_vie": {"la marocaine vie"},
    "rma_assurance": {"rma", "rma assurance", "royale marocaine d assurance"},
    "samsung_electronics_maghreb": {"samsung electronics maghreb", "samsung electronics", "samsung"},
    "ciments_du_maroc": {"ciments du maroc", "cimar"},
    "saham_bank": {"saham bank", "sgmb", "societe generale maroc", "societe generale marocaine de banques"},
    "sbm": {"sbm", "societe des boissons du maroc", "brasseries du maroc", "sbm brasseries du maroc"},
    "marsa_maroc": {"marsa maroc", "sodep"},
    "taqa_morocco": {"taqa morocco", "jlec", "jorf lasfar energy company"},
    "addoha": {"addoha", "groupe addoha", "douja promotion", "douja promotion groupe addoha"},
    "alliances": {"alliances", "groupe alliances", "alliances developpement immobilier", "adi"},
    "adm": {"adm", "autoroutes du maroc", "societe nationale des autoroutes du maroc"},
    "aircelle_maroc": {"aircelle maroc", "safran nacelles morocco"},
    "lesieur_cristal": {"lesieur cristal", "lesieur"},
    "cmgp_group": {"cmgp", "cmgp group", "cmgp cas"},
    "akdital": {"akdital", "groupe akdital"},
    "al_mada": {"al mada"},
    "cooper_pharma": {"cooper pharma"},
    "azura_group": {"azura", "azura group"},
    "aptiv_morocco": {"aptiv", "aptiv morocco"},
    "coficab_maroc": {"coficab", "coficab maroc"},
    "cegelec_maroc": {"cegelec maroc", "cegelec"},
    "centrale_danone": {"centrale danone", "centrale laitiere", "centrale laitiere danone"},
    "ola_energy_maroc": {"ola energy", "ola energy maroc", "libya oil maroc"},
    "te_connectivity_morocco": {"te connectivity", "te connectivity morocco", "te connectivity maroc"},
    "leoni_morocco": {"leoni", "leoni moroc", "leoni maroc", "leoni morocco"},
    "bgn_energy_maroc": {"bgn group", "bgn energy", "bgn energy maroc"},
    "petromin_oils_du_maroc": {"petromin oils", "petromin oils du maroc"},
    "ennakl_automobiles": {"ennakl", "ennakl automobiles"},
    "nexans_maroc": {"nexans maroc", "nexans"},
    "snrt": {"snrt", "rtm"},
    "soread_2m": {"2m", "soread 2m", "soread"},
    "scr": {"scr", "atlantic re", "societe centrale de reassurance"},
    "smi": {"smi", "societe metallurgique d'imiter"},
    "residences_dar_saada": {"residences dar saada", "rds", "alliance darna"},
    "disty_technologies": {"disty technologies", "disty"},
    "stokvis_nord_afrique": {"stokvis nord afrique", "stokvis"},
    "label_vie": {"label vie", "label'vie", "labelvie"},
    "safari_group": {"safari", "safari group", "groupe safari"},
    "ynna_holding": {"ynna", "ynna holding"},
    "holmarcom": {"holmarcom", "groupe holmarcom"},
    "akwa_group": {"akwa", "akwa group", "groupe akwa"},
    "o_capital_group": {"o capital group", "o capital"},
    "saham_group": {"saham group", "groupe saham"},
    "sanam_holding": {"sanam", "sanam holding"},
    "al_omrane": {"al omrane", "holding al omrane"},
    "holding_al_omrane": {"holding al omrane", "al omrane"},
    "barid_al_maghrib": {"barid al maghrib", "poste maroc"},
    "agence_bouregreg": {"agence du bouregreg", "agence pour l'amenagement de la vallee du bouregreg"},
    "tanger_med_group": {"tanger med", "tanger med group", "tmsa"},
    "sgln": {"sgln", "loterie nationale"},
    "safi_energy_company": {"safi energy company", "safec", "safico"},
    "cmt": {"cmt", "compagnie miniere de touissit"},
    "delattre_levivier_maroc": {"delattre levivier maroc", "dlm"},
    "aradei_capital": {"aradei capital", "aradei"},
    "immorente_invest": {"immorente invest", "immorente"},
    "sanlam_maroc": {"sanlam maroc", "saham assurance", "cnia saada"},
    "atlanta_sanad": {"atlanta sanad", "atlantasanad"},
    "stroc_industrie": {"stroc industrie", "stroc"},
    "realisations_mecaniques": {"realisations mecaniques", "srm"},
    "total_maroc": {"total maroc", "totalenergies marketing maroc"},
    "smm_socodam_davum": {"smm socodam davum", "socodam davum"},
    "mutuelle_taamine_chaabi": {"mutuelle taamine chaabi", "mutuelle attamine chaabi"},
    "richbond_group": {"richbond", "richbond group", "groupe richbond"},
    "palmeraie_group": {"palmeraie", "palmeraie group", "groupe palmeraie", "palmeraie industries et services"},
    "koutoubia_holding": {"koutoubia", "koutoubia holding", "sapak"},
    "tractafric_motors_maroc": {"tractafric motors maroc", "tractafric motors"},
    "cac_centrale_automobile": {"cac", "centrale automobile cherifienne"},
    "nestle_maroc": {"nestle maroc", "nestle"},
    "smt_tabacs": {"smt", "societe marocaine des tabacs"},
    "safran_nacelles_morocco": {"safran nacelles morocco", "aircelle maroc"},
    "varun_beverages_morocco": {"varun beverages morocco", "varun beverages"},
    "newrest_maroc_services": {"newrest maroc services", "newrest maroc"},
    "natc_tobacco": {"natc", "natc tobacco"},
}


def _norm_alias(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def _strip_legal_suffix(n: str) -> str:
    changed = True
    while changed:
        changed = False
        for suf in (" sa", " sarl", " maroc", " morocco", " group", " groupe", " holding", " international"):
            if n.endswith(suf) and len(n) - len(suf) >= 4:
                n = n[: -len(suf)].strip()
                changed = True
        for pre in ("groupe ", "holding ", "societe "):
            if n.startswith(pre) and len(n) - len(pre) >= 4:
                n = n[len(pre) :].strip()
                changed = True
    return n


def company_self_aliases(cid: str, cname: str) -> set[str]:
    aliases: set[str] = set()
    cn = _norm_alias(cname)
    cs = _norm_alias(cid.replace("_", " "))
    if cn:
        aliases.add(cn)
        aliases.add(_strip_legal_suffix(cn))
    if cs:
        aliases.add(cs)
        aliases.add(_strip_legal_suffix(cs))
    for a in EXACT_SELF_ALIASES.get(cid, set()):
        aliases.add(_norm_alias(a))
    return {a for a in aliases if len(a) >= 2}


def validate_prior_key_employers(
    individuals_by_id: dict[str, dict[str, str]],
    mandates_by_ind: dict[str, list[dict[str, str]]],
    companies_by_id: dict[str, dict[str, str]],
    errors: list[str],
) -> None:
    """Contrôle #14 : aucun employeur courant (ou dernier mandat historique) dans prior_key_employers."""
    protected_pre_merger = {"bcm", "wafabank", "one", "onep"}
    for iid, ind in sorted(individuals_by_id.items()):
        raw_pke = ind.get("prior_key_employers", "").strip()
        if not raw_pke:
            continue
        ml = mandates_by_ind.get(iid, [])
        if not ml:
            continue
        cur_ml = [m for m in ml if m["is_current_2026"] == "true"]
        if cur_ml:
            ref_ml = cur_ml
        else:
            sorted_ml = sorted(ml, key=lambda x: (x["end_date"] or "0000", x["start_date"] or "0000"), reverse=True)
            max_end = sorted_ml[0]["end_date"]
            ref_ml = [m for m in sorted_ml if m["end_date"] == max_end] if max_end else [sorted_ml[0]]

        ref_cids = {m["company_id"] for m in ref_ml if m["company_id"] in companies_by_id}
        ref_aliases: set[str] = set()
        for cid in ref_cids:
            ref_aliases |= company_self_aliases(cid, companies_by_id[cid]["company_name"])

        prior_mandate_aliases: set[str] = set()
        for m in ml:
            cid = m["company_id"]
            if cid not in ref_cids and cid in companies_by_id:
                prior_mandate_aliases |= company_self_aliases(cid, companies_by_id[cid]["company_name"])

        for tok in raw_pke.split(";"):
            t = tok.strip()
            if not t:
                continue
            t_no_paren = re.sub(r"\([^)]*\)?", "", t).strip()
            tn = _norm_alias(t_no_paren)
            tfull = _norm_alias(t)
            tn_stripped = _strip_legal_suffix(tn)
            is_self = tn in ref_aliases or tfull in ref_aliases or (len(tn_stripped) >= 3 and tn_stripped in ref_aliases)
            if t_no_paren.lower().startswith("la marocaine vie") and "la_marocaine_vie" in ref_cids:
                is_self = True
            if is_self and tn not in protected_pre_merger and tn not in prior_mandate_aliases:
                errors.append(
                    f"[EMPLOYEUR_COURANT_DANS_PRIOR] ({iid}) '{t}' correspond à son mandat courant/final {sorted(ref_cids)}"
                )


def is_deep_url(u: str) -> bool:
    u = (u or "").strip()
    if not u.startswith("http"):
        return False
    p = urlparse(u)
    return bool(p.path.strip("/")) or bool(p.query)


def validate_deep_urls_and_consistency(
    comp_rows: list[dict[str, str]],
    ind_rows: list[dict[str, str]],
    mand_rows: list[dict[str, str]],
    companies_by_id: dict[str, dict[str, str]],
    individuals_by_id: dict[str, dict[str, str]],
    mandates_by_comp: dict[str, list[dict[str, str]]],
    errors: list[str],
    warnings: list[str],
) -> dict[str, str]:
    """Contrôles #15 à #19 + #26 (Packet 5H : ALL tokens d'URL profonds, valides et uniques par cellule)."""
    co_deep = 0
    for c in comp_rows:
        toks = [u.strip() for u in c["source_url"].split(";") if u.strip()]
        if toks and all(is_deep_url(u) and u.startswith(("http://", "https://")) for u in toks):
            co_deep += 1
        else:
            errors.append(f"[URL_PROFONDE_STRICT] (companies.csv {c['company_id']}) URL non profonde/malformée : '{c['source_url'][:100]}'")
    ind_deep = 0
    for r in ind_rows:
        toks = [u.strip() for u in r["source_urls"].split(";") if u.strip()]
        if len(toks) != len(set(toks)):
            errors.append(f"[URL_DUPLIQUEE] (individuals.csv {r['individual_id']}) URL dupliquée dans source_urls")
        if toks and all(is_deep_url(u) and u.startswith(("http://", "https://")) for u in toks):
            ind_deep += 1
        else:
            bad = [u for u in toks if not (is_deep_url(u) and u.startswith(("http://", "https://")))]
            errors.append(f"[URL_PROFONDE_STRICT] (individuals.csv {r['individual_id']}) token(s) non profond(s)/malformé(s) : {bad[:3]}")
    man_deep = 0
    for m in mand_rows:
        toks = [u.strip() for u in m["source_url"].split(";") if u.strip()]
        if toks and all(is_deep_url(u) and u.startswith(("http://", "https://")) for u in toks):
            man_deep += 1
        else:
            errors.append(f"[URL_PROFONDE_STRICT] (mandates.csv {m['mandate_id']}) URL non profonde/malformée : '{m['source_url'][:100]}'")
    for m in mand_rows:
        if m["role_type"] == "CEO" and m["is_current_2026"] == "true":
            cid = m["company_id"]
            if cid in companies_by_id and companies_by_id[cid]["in_n1_control_sample"] == "true":
                ind = individuals_by_id.get(m["individual_id"], {})
                if not any(is_deep_url(u) for u in ind.get("source_urls", "").split(";") if u.strip()):
                    warnings.append(f"[LIEN PROFOND TOP25] ({m['individual_id']} / {cid}) sans URL profonde")

    for r in ind_rows:
        iid = r["individual_id"]
        sn = r["primary_school_name"].strip()
        sc = r["primary_school_category"]
        co = r["primary_study_country"]
        notes = r.get("notes", "")
        if sn and sc == "unknown" and "[ECOLE_NON_CATEGORISEE]" not in notes:
            errors.append(f"[ECOLE_COHERENCE] ({iid}) primary_school_name='{sn}' mais category=unknown")
        if not sn and sc not in ("unknown", "other_or_self_taught") and "[ECOLE_NON_PRECISEE]" not in notes:
            warnings.append(f"[ECOLE_COHERENCE] ({iid}) category='{sc}' sans primary_school_name")
        if sc.startswith("fr_") and co != "FR":
            errors.append(f"[ECOLE_COHERENCE] ({iid}) category='{sc}' mais study_country='{co}' != FR")
        if sc.startswith("ma_") and co != "MA":
            errors.append(f"[ECOLE_COHERENCE] ({iid}) category='{sc}' mais study_country='{co}' != MA")
        if sc == "intl_north_america" and co not in ("US", "CA"):
            errors.append(f"[ECOLE_COHERENCE] ({iid}) category='intl_north_america' mais study_country='{co}'")
        if sc == "intl_europe_other" and co in ("FR", "MA", "US", "CA"):
            errors.append(f"[ECOLE_COHERENCE] ({iid}) category='intl_europe_other' mais study_country='{co}'")

    for cid, crow in sorted(companies_by_id.items()):
        if crow["in_longitudinal_panel_2000_2026"] != "true":
            continue
        ceos = sorted(
            [m for m in mandates_by_comp.get(cid, []) if m["role_type"] == "CEO" and m["start_date"].strip()],
            key=lambda m: m["start_date"],
        )
        for i in range(len(ceos) - 1):
            ed = ceos[i]["end_date"].strip()
            sd_next = ceos[i + 1]["start_date"].strip()
            if ed and sd_next and int(sd_next[:4]) - int(ed[:4]) >= 2:
                if "[GAP_DOCUMENTE]" not in ceos[i].get("notes", "") and "[VACANCE_DOCUMENTEE]" not in ceos[i].get("notes", ""):
                    warnings.append(f"[TROU CHRONO PANEL] ({cid}) {ed} -> {sd_next} ({ceos[i]['individual_id']} -> {ceos[i+1]['individual_id']})")

    for m in mand_rows:
        ind = individuals_by_id.get(m["individual_id"])
        if not ind:
            continue
        byr = ind["birth_year"].strip()
        sd = m["start_date"].strip()
        if byr and sd:
            age = int(sd[:4]) - int(byr)
            if age < 18 or age > 95:
                errors.append(f"[AGE_INCOHERENT] ({m['mandate_id']}) birth_year={byr}, start_date={sd} (age={age})")

    for m in mand_rows:
        if m["role_type"] != "CEO" or m["is_current_2026"] != "true":
            continue
        crow = companies_by_id.get(m["company_id"])
        if not crow:
            continue
        gs = crow["governance_structure"]
        et = m["exact_title"].strip().lower()
        if gs == "moniste_dissocie" and et in ("pdg", "président-directeur général", "président directeur général"):
            errors.append(f"[GOUVERNANCE_TITRE] ({m['company_id']}) moniste_dissocie avec titre '{m['exact_title']}'")
        if gs == "moniste_cumule" and et in ("directeur général", "directrice générale", "administrateur directeur général"):
            errors.append(f"[GOUVERNANCE_TITRE] ({m['company_id']}) moniste_cumule avec titre '{m['exact_title']}'")
    for c in comp_rows:
        if c["status_2026"] == "active" and c["ownership_regime"] == "listed_private" and c["is_masi_2026"] != "true":
            if "[OPR_SUSPENDUE]" not in c.get("notes", ""):
                errors.append(f"[REGIME_COTATION] ({c['company_id']}) listed_private actif mais is_masi_2026=false")

    return {
        "companies": f"{co_deep}/{len(comp_rows)} ({100*co_deep/len(comp_rows):.1f}%)" if comp_rows else "0/0",
        "individuals": f"{ind_deep}/{len(ind_rows)} ({100*ind_deep/len(ind_rows):.1f}%)" if ind_rows else "0/0",
        "mandates": f"{man_deep}/{len(mand_rows)} ({100*man_deep/len(mand_rows):.1f}%)" if mand_rows else "0/0",
    }


NON_CANONICAL_SCHOOLS = {
    "École Mohammadia d'Ingénieurs (EMI)",
    "Al Akhawayn University",
    "ENSAM (Arts et Métiers)",
    "CentraleSupélec (ex-ECP)",
    "Supélec",
    "CNAM",
    "EDHEC",
    "ENIM Rabat",
    "ENSEEIHT",
    "ESC Toulouse (TBS Education)",
    "Paris School of Business",
    "ESIEA",
    "ESLSCA Paris",
    "École des Ponts et Chaussées",
    "École des Travaux Publics (ETP Paris)",
    "Télécom SudParis",
    "Université de Pau",
    "Université Paris Dauphine-PSL",
    "Université Paris XII",
    "Université Paul Sabatier (Toulouse)",
    "Université des Sciences et Techniques de Lille",
    "Institut d'Informatique et d'Entreprise (IIE Paris)",
    "ENAC (Paris)",
}

NON_CANONICAL_EMPLOYERS = {
    "Caisse de Dépôt et de Gestion (CDG)",
    "CDG (Conseil et Ingénierie)",
    "CDG Capital Gestion (CD2G)",
    "Groupe OCP",
    "Groupe ONA",
    "SNI/Al Mada",
    "Al Mada",
    "Banque Centrale Populaire (BCP)",
    "Banque Commerciale du Maroc (BCM)",
    "BCM (Attijariwafa bank)",
    "Bank of Africa (ex-BMCE)",
    "Bank of Africa (ex-BMCE Bank)",
    "BMCE Bank (Bank of Africa)",
    "BMCI (BNP Paribas)",
    "BNP",
    "BNP Paribas (Suisse)",
    "Société Générale (Paris)",
    "Société Générale Paris (DR Afrique de l'Ouest)",
    "Société Générale Assurances (Paris, 2014-2018)",
    "Société Générale Maroc (SGMB)",
    "Société Générale Marocaine des Banques (SGMB)",
    "Crédit du Maroc (ex-PCS)",
    "CIH",
    "CFG Group",
    "Casablanca Finance Group (CFG)",
    "CFG Bank (Casablanca Finance Group)",
    "Groupe Saham",
    "Groupe Wafabank",
    "RMA",
    "BMCE Bank / BMCE Capital",
    "Attijari bank Tunisie",
    "Attijariwafa bank Egypt",
    "HeidelbergCement",
    "Ernst & Young (EY)",
    "PwC France",
    "Deloitte & Touche",
    "Deloitte & Touche Maroc",
    "Arthur Andersen (Paris)",
    "Groupe Suez",
    "Industries Marocaines Modernes (Procter & Gamble)",
    "The Coca-Cola Company",
    "Philip Morris International",
    "Mondelez International",
    "Groupe Bel",
    "CEA (France)",
    "Toyota du Maroc (Abdul Latif Jameel)",
    "Groupe Label'Vie",
    "Les Domaines Agricoles",
    "Centrale Laitière (Danone)",
    "Exton Consulting Maroc",
    "Alcatel Alsthom Maroc",
    "Total Tunisie (TotalFinaElf)",
    "Total Tunisie",
    "Groupe PSA",
    "PSA Peugeot Citroën",
    "PSA / Citroën (France, depuis 1996)",
    "PSA Maghreb (2017-2021)",
    "Peugeot Algérie (2015-2017)",
    "Sopriam (Directeur marque Peugeot, dès nov. 2018)",
    "Bugshan Automotive Group (depuis 2020)",
    "Charaf Corporation SA (dès avril 2000)",
    "Banque Mondiale (SFI)",
    "Banque mondiale",
    "Méditélécom",
    "Médi Telecom (Méditel)",
    "La Samir",
    "SAMIR (1978-2001, Directeur Production)",
    "Managem (1986-2018)",
    "Omnium des Industries et de la Promotion (OIP)",
    "JESA / TEAM-Maroc",
    "Optorg / Tractafric Motors",
    "CMA CGM / Delmas (Angola)",
    "COMANAV",
    "MedZ",
    "TMSA (Tanger Med)",
    "AUDA (CDG)",
    "Ministère de l'Industrie et du Commerce",
    "Ministère de l'Équipement et du Transport (MET)",
    "Ministère de l'Équipement et des Transports",
    "Ministère de la Jeunesse et des Sports (Secrétaire Général)",
    "Ministère de l'Habitat",
    "Inspection générale des finances",
    "Gouvernement du Maroc (Ministre)",
    "Agence du Bouregreg",
    "CDVM (AMMC, 2009-2016)",
    "Office des Changes (2016-2024)",
    "ADII",
    "ONMT (Benelux, France)",
    "depuis 2018)",
    "banque d'investissement / marchés de capitaux",
    "Grande distribution (Maroc et international, >25 ans)",
    "Coopérative agricole (conditionnement d'agrumes)",
}


def validate_canonization_and_overlaps(
    ind_rows: list[dict[str, str]],
    mandates_by_comp: dict[str, list[dict[str, str]]],
    errors: list[str],
) -> None:
    """Contrôles #20 à #23 (Task Packet 5C) : canonisation écoles, employeurs, nationalités, chevauchements CEO."""
    # #20 [ECOLE_CANON]
    for r in ind_rows:
        iid = r["individual_id"]
        sn = r["primary_school_name"].strip()
        if any(sep in sn for sep in (";", "/", "+")):
            errors.append(f"[ECOLE_CANON] ({iid}) primary_school_name multi-écoles interdit : '{sn}'")
        if sn in NON_CANONICAL_SCHOOLS:
            errors.append(f"[ECOLE_CANON] ({iid}) variante d'école non canonique : '{sn}'")

    # #21 [EMPLOYEUR_CANON]
    for r in ind_rows:
        iid = r["individual_id"]
        toks = [t.strip() for t in r["prior_key_employers"].split(";") if t.strip()]
        seen_low: set[str] = set()
        for t in toks:
            if t in NON_CANONICAL_EMPLOYERS:
                errors.append(f"[EMPLOYEUR_CANON] ({iid}) variante d'employeur non canonique : '{t}'")
            tl = t.lower()
            if tl in seen_low:
                errors.append(f"[EMPLOYEUR_CANON] ({iid}) doublon interne dans prior_key_employers : '{t}'")
            seen_low.add(tl)

    # #22 [NATIONALITE_CANON]
    for r in ind_rows:
        iid = r["individual_id"]
        nat = r["nationality"].strip()
        if ";" in nat:
            parts = [p.strip() for p in nat.split(";") if p.strip()]
            if parts != sorted(set(p.upper() for p in parts)):
                errors.append(f"[NATIONALITE_CANON] ({iid}) double nationalité non triée ISO-2 : '{nat}'")

    # #23 [CHEVAUCHEMENT_STRICT_CEO]
    for cid, ms in sorted(mandates_by_comp.items()):
        dated = sorted(
            [m for m in ms if m["role_type"] == "CEO" and m["start_date"].strip()],
            key=lambda x: x["start_date"],
        )
        for i in range(len(dated) - 1):
            m1, m2 = dated[i], dated[i + 1]
            if m1["end_date"].strip() and m1["end_date"] > m2["start_date"]:
                if "[CO_DG]" not in m1.get("notes", "") and "[CO_DG]" not in m2.get("notes", ""):
                    errors.append(
                        f"[CHEVAUCHEMENT_STRICT_CEO] ({cid}) {m1['individual_id']} ({m1['start_date']}..{m1['end_date']}) > "
                        f"{m2['individual_id']} ({m2['start_date']}..{m2['end_date']})"
                    )


def validate_relational_5j(
    bs_rows: list[dict[str, str]],
    ir_rows: list[dict[str, str]],
    companies_by_id: dict[str, dict[str, str]],
    individuals_by_id: dict[str, dict[str, str]],
    errors: list[str],
) -> tuple[int, int]:
    """Contrôles Packet 5J : intégrité de board_seats.csv et institutional_roles.csv."""
    valid_seat_roles = {"chair_exec", "chair_non_exec", "vice_chair", "director", "permanent_rep", "independent_director", "state_rep"}
    valid_board_types = {"conseil_administration", "conseil_surveillance"}
    valid_inst_cats = {"cgem_patronat", "government_minister", "ministerial_cabinet", "royal_commission_csmd", "regulator_central_bank"}
    seen_sid: set[str] = set()
    seen_cd: set[tuple[str, str]] = set()
    for idx, r in enumerate(bs_rows, start=2):
        sid = r["seat_id"].strip()
        if sid in seen_sid or not sid:
            errors.append(f"[board_seats.csv L{idx}] seat_id invalide/dupliqué : '{sid}'")
        seen_sid.add(sid)
        if r["company_id"] not in companies_by_id:
            errors.append(f"[board_seats.csv L{idx}] ({sid}) company_id inconnu : '{r['company_id']}'")
        if r["individual_id"].strip() and r["individual_id"].strip() not in individuals_by_id:
            errors.append(f"[board_seats.csv L{idx}] ({sid}) individual_id inconnu : '{r['individual_id']}'")
        cd = (r["company_id"], r["director_id"])
        if cd in seen_cd:
            errors.append(f"[board_seats.csv L{idx}] ({sid}) doublon (company_id, director_id) : {cd}")
        seen_cd.add(cd)
        if r["seat_role"] not in valid_seat_roles:
            errors.append(f"[board_seats.csv L{idx}] ({sid}) seat_role invalide : '{r['seat_role']}'")
        if r["board_type"] not in valid_board_types:
            errors.append(f"[board_seats.csv L{idx}] ({sid}) board_type invalide : '{r['board_type']}'")
        if not is_deep_url(r["source_url"]):
            errors.append(f"[board_seats.csv L{idx}] ({sid}) source_url non profonde : '{r['source_url']}'")
        check_source(r["source_url"], f"board_seats.csv L{idx} {sid}", errors)

    seen_ir: set[str] = set()
    for idx, r in enumerate(ir_rows, start=2):
        irid = r["inst_role_id"].strip()
        if irid in seen_ir or not irid:
            errors.append(f"[institutional_roles.csv L{idx}] inst_role_id invalide/dupliqué : '{irid}'")
        seen_ir.add(irid)
        if r["individual_id"] not in individuals_by_id:
            errors.append(f"[institutional_roles.csv L{idx}] ({irid}) individual_id inconnu : '{r['individual_id']}'")
        if r["institution_category"] not in valid_inst_cats:
            errors.append(f"[institutional_roles.csv L{idx}] ({irid}) institution_category invalide : '{r['institution_category']}'")
        if r["timing_vs_ceo"] not in VALID_TIMING_VS_CEO:
            errors.append(f"[institutional_roles.csv L{idx}] ({irid}) timing_vs_ceo invalide : '{r['timing_vs_ceo']}'")
        if not is_deep_url(r["source_url"]):
            errors.append(f"[institutional_roles.csv L{idx}] ({irid}) source_url non profonde : '{r['source_url']}'")
        check_source(r["source_url"], f"institutional_roles.csv L{idx} {irid}", errors)
    return len(bs_rows), len(ir_rows)


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    loaded = validate_csv_headers(errors)
    comp_rows = loaded.get("companies.csv", [])
    ind_rows = loaded.get("individuals.csv", [])
    mand_rows = loaded.get("mandates.csv", [])
    bs_rows = loaded.get("board_seats.csv", [])
    ir_rows = loaded.get("institutional_roles.csv", [])

    companies_by_id = validate_companies(comp_rows, errors, warnings)
    mandates_by_ind: dict[str, list[dict[str, str]]] = defaultdict(list)
    for m in mand_rows:
        mandates_by_ind[m["individual_id"].strip()].append(m)

    individuals_by_id = validate_individuals(ind_rows, mandates_by_ind, errors, warnings)
    mandates_by_comp, _ = validate_mandates(mand_rows, companies_by_id, individuals_by_id, errors, warnings)
    validate_prior_key_employers(individuals_by_id, mandates_by_ind, companies_by_id, errors)
    deep_stats = validate_deep_urls_and_consistency(comp_rows, ind_rows, mand_rows, companies_by_id, individuals_by_id, mandates_by_comp, errors, warnings)
    validate_canonization_and_overlaps(ind_rows, mandates_by_comp, errors)
    bs_n, ir_n = validate_relational_5j(bs_rows, ir_rows, companies_by_id, individuals_by_id, errors)
    sig_count = validate_signals(set(companies_by_id.keys()), errors, warnings)
    validate_git_hygiene(errors)

    hist_m = sum(1 for m in mand_rows if m["role_type"] == "CEO" and m["is_current_2026"] == "false")
    cur_m = sum(1 for m in mand_rows if m["role_type"] == "CEO" and m["is_current_2026"] == "true")
    n1_m = sum(1 for m in mand_rows if m["role_type"] == "COMEX_N1" and m["is_current_2026"] == "true")

    print("=== VALIDATION MOROCCO-CEO-STUDY ===")
    print(f"companies.csv   : {len(comp_rows)} lignes (panel 2000-2026 : {sum(1 for r in comp_rows if r['in_longitudinal_panel_2000_2026']=='true')}, échantillon N-1 : {sum(1 for r in comp_rows if r['in_n1_control_sample']=='true')})")
    print(f"individuals.csv : {len(ind_rows)} dirigeants uniques")
    print(f"mandates.csv    : {len(mand_rows)} mandats ({cur_m} CEO courants 2026 + {hist_m} CEO historiques 2000-2025 + {n1_m} COMEX_N1 courants)")
    print(f"board_seats.csv : {bs_n} sièges de conseil | institutional_roles.csv : {ir_n} rôles institutionnels")
    print(f"signals.jsonl   : {sig_count} signaux")
    print(f"Liens profonds  : companies={deep_stats['companies']} | individuals={deep_stats['individuals']} | mandates={deep_stats['mandates']}")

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
