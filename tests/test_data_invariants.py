#!/usr/bin/env python3
"""Suite de tests fondamentaux d'invariants multi-granularités (Task Packet 5F).

Compatible avec `pytest tests/test_data_invariants.py` ET `python scripts/run_invariants.py`.
Deux niveaux de sévérité stricts :
- HARD : impossibilité logique, erreur de saisie, contradiction de schéma/domaine -> bloquant.
- SOFT : cas extrême plausible -> bloquant tant que non acquitté dans data/invariant_exceptions.json.
Toute exception orpheline (ne correspondant plus à aucun SOFT FLAG actif) est également signalée.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
TABLES_DIR = ROOT / "reports" / "tables"
EXCEPTIONS_PATH = DATA_DIR / "invariant_exceptions.json"
CUTOFF_DATE_STR = "2026-12-31"

EXPECTED_TABLES = {
    "m1_eep_substrata.csv",
    "m1_ownership_vs_sector_tests.csv",
    "m1_profiles_by_regime.csv",
    "m2_cohort_trends.csv",
    "m2_cohorts_full_vs_constant.csv",
    "m2_km_survival_summary.csv",
    "m2_logrank_tests.csv",
    "m2_moroccan_schools_by_regime.csv",
    "m3_consulting_paradox.csv",
    "m3_firth_and_lpm_models.csv",
    "m3_gender_functional_ceiling.csv",
    "m3_generational_firth.csv",
    "m3_n1_vs_ceo_bivariate.csv",
    "m4_communities.csv",
    "m4_incubator_network.csv",
    "m4_incubators_consolidated.csv",
    "m4_regime_transition_matrix.csv",
    "m4_revolving_door_centralities.csv",
    "m5_age_at_appointment.csv",
    "m5_aging_mechanism.csv",
    "m5_governance_architecture.csv",
    "m5_opacity_determinants.csv",
    "m5_school_concentration.csv",
    "m5_size_effects.csv",
    "m5_women_ceos_all_regimes.csv",
    "m5_women_ceos_anatomy.csv",
    "m6_governance_power_heterogeneity.csv",
    "m6_historical_regime_and_n1_sensitivity.csv",
    "m6_independent_groups.csv",
    "m6_ipw_aging_robustness.csv",
    "m7_board_interlocks.csv",
    "m7_deviant_cases_profiles.csv",
    "m7_institutional_capital.csv",
    "m7_women_age_premium_decomposition.csv",
}

DESCRIPTIVE_SCHOOL_RE = re.compile(
    r"(non pr[eé]cis[eé]|inconnu|master|licence|dipl[oô]me|certificat|à lille|école de commerce \(esc\)|école de commerce à)",
    re.I,
)
SENTINEL_MOJIBAKE_RE = re.compile(
    r"Ã[©¨ª«¬®¯°±²³´µ¶·¸¹º»¼½¾¿]|â€™|â€“|\b(?:N/A|TBD|null|None)\b"
)
CONS_KW_RE = re.compile(
    r"(mckinsey|bcg|boston consulting|bain|roland berger|oliver wyman|kearney|accenture|"
    r"capgemini|pwc|pricewaterhouse|\bey\b|ernst|deloitte|kpmg|arthur andersen|mazars|"
    r"wavestone|exton|bossard|gemini|lazard|rothschild|goldman|morgan stanley|jp morgan|"
    r"citi|merrill|lehman|oddo|bmce capital|attijari finances|cdg capital|\bcfg\b|upline|"
    r"marfin|banque d.affaires|m&a|conseil en strat|investment bank|\bcib\b|"
    r"corporate finance|capital markets|fusions|acquisitions|valyans|southbridge|finactu|"
    r"grant thornton|\bbdo\b|fidaroc|coopers|salustro|bearingpoint|booz|kurt salmon|"
    r"sia partners|mercer|alixpartners|monitor|capital consulting|indosuez|"
    r"banque d.investissement|corporate value associates|\bcva\b|banco inversi|"
    r"bravo y garayalde|dresdner|sal\.?\s*oppenheim|calyon|natixis cib|exane|"
    r"atlas capital|financia|orga consultants|mediafinance|big\s*4|big four|audit externe|commissariat aux comptes)",
    re.I,
)
NEG_CONF_TEXT_RE = re.compile(
    r"(\[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO\]|confirmation n[eé]gative)", re.I
)
STALE_DEPARTURE_RE = re.compile(
    r"(?P<verb>quitte|demissionne|d[eé]missionne|limoge|remerci[eé]|cede-la-place|passe-le-relais|depart-de|limogeage-de|demission-de)",
    re.I,
)
REPLACE_TARGET_RE = re.compile(r"(?:remplace|succede-a|succ[eè]de-[aà])[-_]+([a-z0-9-]+)", re.I)
GENERIC_RANK_RE = re.compile(
    r"(les500\.ma/classement|maroc1000\.net/ordre-chiffre|casablanca-bourse\.com/live-market|"
    r"casablanca-bourse\.com/fr/live-market|finances\.gov\.ma/.*/depp\.aspx|"
    r"wikipedia\.org/wiki/Bourse_de_Casablanca)",
    re.I,
)
DIRECTORY_RE = re.compile(r"(kerix\.net|charika\.ma|telecontact\.ma)", re.I)
PUB_KW_RE = re.compile(
    r"(minist|gouvern|wali|gouverneur|ambassad|cabinet|public|\beep\b|\bcdg\b|\bocp\b|"
    r"\bonee\b|\bone\b|\bonep\b|oncf|onda|onhym|onmt|\bram\b|royal air|\banp\b|anrt|ammc|"
    r"cdvm|acaps|bkam|bank al|cnss|\bcmr\b|marsa|odep|tanger med|tmsa|masen|\badm\b|"
    r"autoroutes|barid|snrt|\brtm\b|soread|al omrane|bouregreg|marchica|sonarges|\bsrm\b|"
    r"\bfmd\b|fonds mohammed|ithmar|\bccg\b|tamwilcom|\bcih\b|\bcam\b|cr[eé]dit agricole du maroc|"
    r"douanes|tr[eé]sor|inspection g[eé]n[eé]rale|parlement|\bhcp\b|apdn|office|agence|"
    r"secr[eé]taire g[eé]n[eé]ral|haut commiss|\bena\b|fonction publique|collectivit|"
    r"pr[eé]fecture|d[eé]fense|arm[eé]e|militaire|saint-cyr|cnrs|\bcea\b|\bedf\b|sncf|"
    r"amdi|smit|fmdt|onpt|brpm|onarep|sodea|sogeta|cder|amee|amdl|lpee|\bcgi\b|medz|"
    r"auda|\bscr\b|atlantic re|bnde|\bfec\b|mdjs|loterie|comanav|samir|sonasid|conseiller du pr[eé]sident|"
    r"r[eé]gie des tabacs|privatisation|chambre des repr[eé]sentants)",
    re.I,
)
INTL_KW_RE = re.compile(
    r"(paris|france|europe|\busa\b|\bus\b|états-unis|canada|\buk\b|londres|london|suisse|"
    r"gen[eè]ve|zurich|espagne|madrid|barcelone|allemagne|italie|belgique|bruxelles|"
    r"pays-bas|tunisie|alg[eé]rie|s[eé]n[eé]gal|c[oô]te d.ivoire|afrique|international|"
    r"étranger|expatri|multinational|dubai|[eé]mirats|arabie|egypt|[eé]gypte|turquie|"
    r"chine|asie|am[eé]rique|mexique|br[eé]sil|angola|gabon|b[eé]nin|burkina|togo|"
    r"nigeria|gr[eè]ce|russie|autriche|cor[eé]e|roumanie|new york|bnp|soci[eé]t[eé] g[eé]n[eé]rale|"
    r"danone|procter|unilever|nestl[eé]|total|lafarge|holcim|heidelberg|veolia|suez|"
    r"renault|stellantis|\bpsa\b|peugeot|valeo|leoni|safran|airbus|\baxa\b|allianz|sanlam|"
    r"castel|coca|microsoft|\bibm\b|oracle|siemens|schneider|vinci|bouygues|sanofi|pfizer|"
    r"novartis|hikma|\bpwc\b|\bey\b|deloitte|kpmg|mckinsey|\bbcg\b|bain|accenture|andersen|"
    r"mazars|whirlpool|stmicro|maersk|cma cgm|accor|club med|carrefour|auchan|decathlon|"
    r"shell|vivo|engie|taqa|etisalat|orange|\bsfr\b|alcatel|bull|philip morris|mondelez|"
    r"jameel|bugshan|toyota|hyundai|samsung|huawei|nokia|ericsson|general electric|honeywell|"
    r"thales|alstom|saint-gobain|air liquide|bureau veritas|nexans|italcementi|cr[eé]dit lyonnais|"
    r"natixis|hsbc|citi|goldman|morgan stanley|lazard|rothschild|oddo|exane|paribas|canal\+|"
    r"qu[eé]bec|hydro-qu[eé]bec|londres|archos|ing\b|innovatron|bossard|gemini|guin[eé]e|"
    r"mauritanie|africa re)",
    re.I,
)


@dataclass(frozen=True)
class Finding:
    level: int
    rule_id: str
    severity: str  # "HARD" or "SOFT"
    entity_id: str
    message: str

    def key(self) -> tuple[str, str]:
        return (self.rule_id, self.entity_id)


def _is_deep_url(u: str) -> bool:
    u = (u or "").strip()
    if not u.startswith("http"):
        return False
    p = urlparse(u)
    return bool(p.path.strip("/")) or bool(p.query)


def _load_dataset() -> tuple[list[dict], list[dict], list[dict], list[dict], list[dict]]:
    with open(DATA_DIR / "companies.csv", encoding="utf-8", newline="") as f:
        comps = list(csv.DictReader(f))
    with open(DATA_DIR / "individuals.csv", encoding="utf-8", newline="") as f:
        inds = list(csv.DictReader(f))
    with open(DATA_DIR / "mandates.csv", encoding="utf-8", newline="") as f:
        mands = list(csv.DictReader(f))
    sigs = []
    with open(DATA_DIR / "signals.jsonl", encoding="utf-8") as f:
        for ln, line in enumerate(f, start=1):
            if line.strip():
                obj = json.loads(line)
                obj["_line"] = ln
                sigs.append(obj)
    excs = []
    if EXCEPTIONS_PATH.exists():
        excs = json.loads(EXCEPTIONS_PATH.read_text(encoding="utf-8"))
    return comps, inds, mands, sigs, excs


def _root_group(cid: str, c_by: dict[str, dict]) -> str:
    seen: set[str] = set()
    cur = cid
    while True:
        pg = c_by.get(cur, {}).get("parent_group_id", "").strip()
        if not pg or pg not in c_by or pg in seen:
            return cur
        seen.add(cur)
        cur = pg


def check_level1(comps: list[dict], inds: list[dict], mands: list[dict]) -> list[Finding]:
    out: list[Finding] = []
    c_by = {c["company_id"]: c for c in comps}
    i_by = {i["individual_id"]: i for i in inds}
    m_by_ind: dict[str, list[dict]] = defaultdict(list)
    for m in mands:
        m_by_ind[m["individual_id"]].append(m)

    for r in inds:
        iid = r["individual_id"]
        by = int(r["birth_year"]) if r["birth_year"].strip() else None
        gy = int(r["graduation_year"]) if r["graduation_year"].strip() else None
        ms = m_by_ind[iid]
        is_act = any(m["is_current_2026"] == "true" for m in ms)

        if by is not None:
            if by < 1920 or by > 2005:
                out.append(Finding(1, "L1_BIRTH_YEAR_RANGE", "HARD", iid, f"birth_year={by} hors [1920, 2005]"))
            if is_act:
                age26 = 2026 - by
                if age26 < 22 or age26 > 98:
                    out.append(Finding(1, "L1_ACTIVE_AGE_2026", "HARD", iid, f"âge 2026={age26} hors [22, 98]"))
                elif age26 < 28 or age26 > 85:
                    out.append(Finding(1, "L1_ACTIVE_AGE_2026", "SOFT", iid, f"âge 2026={age26} (b={by}) hors [28, 85]"))

        if by is not None and gy is not None:
            gap = gy - by
            if gap < 17 or gap > 45:
                out.append(Finding(1, "L1_GRAD_MINUS_BIRTH", "HARD", iid, f"graduation-birth={gap} hors [17, 45]"))
            elif gap < 19 or gap > 28:
                out.append(Finding(1, "L1_GRAD_MINUS_BIRTH", "SOFT", iid, f"graduation-birth={gap} (b={by}, g={gy}, {r['primary_school_name']}) hors [19, 28]"))

        sn = r["primary_school_name"].strip()
        sc = r["primary_school_category"]
        cty = r["primary_study_country"]
        if sn and sc == "unknown":
            out.append(Finding(1, "L1_SCHOOL_CATEGORY_COHERENCE", "HARD", iid, f"primary_school_name='{sn}' avec category=unknown"))
        if sn and DESCRIPTIVE_SCHOOL_RE.search(sn):
            out.append(Finding(1, "L1_SCHOOL_CATEGORY_COHERENCE", "HARD", iid, f"primary_school_name descriptif non canonique: '{sn}'"))
        if sc.startswith("fr_") and cty != "FR":
            out.append(Finding(1, "L1_SCHOOL_COUNTRY_COHERENCE", "HARD", iid, f"category={sc} mais country={cty}"))
        if sc.startswith("ma_") and cty != "MA":
            out.append(Finding(1, "L1_SCHOOL_COUNTRY_COHERENCE", "HARD", iid, f"category={sc} mais country={cty}"))
        if sc == "intl_north_america" and cty not in ("US", "CA"):
            out.append(Finding(1, "L1_SCHOOL_COUNTRY_COHERENCE", "HARD", iid, f"category={sc} mais country={cty}"))
        if sc == "intl_europe_other" and cty in ("FR", "MA", "US", "CA"):
            out.append(Finding(1, "L1_SCHOOL_COUNTRY_COHERENCE", "HARD", iid, f"category={sc} mais country={cty}"))

        # Binary flags evidence coherence
        co_regs = {c_by[m["company_id"]]["ownership_regime"] for m in ms if m["company_id"] in c_by}
        co_names = " ".join(c_by[m["company_id"]]["company_name"] for m in ms if m["company_id"] in c_by)
        blob = " | ".join([
            r["prior_key_employers"], r["notes"], r["secondary_degree_or_mba"],
            " ".join(m["notes"] for m in ms), co_names,
        ])
        if r["consulting_or_ib_stint"] == "true" and not CONS_KW_RE.search(blob):
            out.append(Finding(1, "L1_BINARY_FLAGS_EVIDENCE", "SOFT", f"{iid}:consulting_or_ib_stint", "consulting_or_ib_stint=true sans indice textuel/employeur compatible"))
        if r["public_sector_stint"] == "true" and "eep_public" not in co_regs and "mixed_state_private" not in co_regs and not PUB_KW_RE.search(blob):
            out.append(Finding(1, "L1_BINARY_FLAGS_EVIDENCE", "SOFT", f"{iid}:public_sector_stint", "public_sector_stint=true sans indice textuel/employeur compatible"))
        if r["international_career"] == "true" and "foreign_subsidiary" not in co_regs and r["nationality"] == "MA" and cty in ("MA", "unknown") and not INTL_KW_RE.search(blob):
            out.append(Finding(1, "L1_BINARY_FLAGS_EVIDENCE", "SOFT", f"{iid}:international_career", "international_career=true sans indice textuel/employeur compatible"))
        # Living invariant 5G: study abroad alone does NOT justify international_career=true without foreign work clue
        if r["international_career"] == "true" and "foreign_subsidiary" not in co_regs and r["nationality"] == "MA" and cty not in ("MA", "unknown") and not INTL_KW_RE.search(blob):
            out.append(Finding(1, "L1_INTL_WORK_VS_STUDY", "SOFT", f"{iid}:international_career", f"international_career=true avec études {cty} mais sans indice de travail à l'étranger"))
        # Living invariant 5G: stale [NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO] text contradicting filled school field
        if NEG_CONF_TEXT_RE.search(r["notes"]) and sn:
            out.append(Finding(1, "L1_NEG_CONF_CONTRADICTION", "HARD", iid, f"notes contient confirmation négative mais school='{sn}' renseigné"))

        for k, v in r.items():
            if SENTINEL_MOJIBAKE_RE.search(v):
                out.append(Finding(1, "L1_ENCODING_SENTINELS", "HARD", f"{iid}.{k}", f"mojibake/sentinelle détecté: {v[:80]}"))

        # Living invariant 5H: EVERY URL token must be a valid deep http(s) URL, unique within cell, and non-generic ranking
        toks_u = [u.strip() for u in r["source_urls"].split(";") if u.strip()]
        seen_u: set[str] = set()
        for u in toks_u:
            if not _is_deep_url(u) or not u.startswith(("http://", "https://")):
                out.append(Finding(1, "L1_ALL_URLS_VALID_DEEP", "HARD", iid, f"URL non profonde ou malformée dans source_urls: '{u[:90]}'"))
            if u in seen_u:
                out.append(Finding(1, "L1_ALL_URLS_VALID_DEEP", "HARD", iid, f"URL dupliquée dans source_urls: '{u[:90]}'"))
            seen_u.add(u)
            if GENERIC_RANK_RE.search(u):
                out.append(Finding(1, "L1_NO_GENERIC_RANKING_FOR_PERSON", "HARD", iid, f"Classement générique interdit dans individuals.csv: '{u[:90]}'"))

    # Gender vs gendered title
    for m in mands:
        ind = i_by.get(m["individual_id"])
        if not ind:
            continue
        g = ind["gender"]
        et = m["exact_title"].lower()
        if g == "M" and re.search(r"\b(directrice|pr[eé]sidente|g[eé]rante)\b", et):
            out.append(Finding(1, "L1_GENDER_TITLE_COHERENCE", "HARD", m["mandate_id"], f"genre=M avec titre féminin '{m['exact_title']}'"))
        if g == "F" and re.search(r"\b(directeur|pr[eé]sident|g[eé]rant)\b", et) and not re.search(r"\b(directrice|pr[eé]sidente|g[eé]rante)\b", et):
            out.append(Finding(1, "L1_GENDER_TITLE_COHERENCE", "SOFT", m["mandate_id"], f"genre=F avec titre masculin '{m['exact_title']}'"))

    return out


def check_level2(inds: list[dict], mands: list[dict]) -> list[Finding]:
    out: list[Finding] = []
    i_by = {i["individual_id"]: i for i in inds}

    for m in mands:
        mid = m["mandate_id"]
        ind = i_by.get(m["individual_id"])
        if not ind:
            continue
        by = int(ind["birth_year"]) if ind["birth_year"].strip() else None
        gy = int(ind["graduation_year"]) if ind["graduation_year"].strip() else None
        sd = m["start_date"].strip()
        ed = m["end_date"].strip()
        sy = int(sd[:4]) if re.match(r"^\d{4}", sd) else None
        ey = int(ed[:4]) if re.match(r"^\d{4}", ed) else None
        acc = m["accession_mode"]

        if not m["exact_title"].strip():
            out.append(Finding(2, "L2_NON_EMPTY_TITLE", "HARD", mid, "exact_title vide"))

        if m["is_current_2026"] == "true" and ed:
            out.append(Finding(2, "L2_CURRENT_VS_END_DATE", "HARD", mid, f"is_current_2026=true mais end_date='{ed}'"))
        if m["is_current_2026"] == "false" and not ed:
            out.append(Finding(2, "L2_CURRENT_VS_END_DATE", "HARD", mid, "is_current_2026=false mais end_date vide"))

        if sd and sd > CUTOFF_DATE_STR:
            out.append(Finding(2, "L2_DATES_AND_DURATION", "HARD", mid, f"start_date future '{sd}'"))
        if ed and ed > CUTOFF_DATE_STR:
            out.append(Finding(2, "L2_DATES_AND_DURATION", "HARD", mid, f"end_date future '{ed}'"))
        if sd and ed and ed < sd:
            out.append(Finding(2, "L2_DATES_AND_DURATION", "HARD", mid, f"end_date '{ed}' < start_date '{sd}'"))

        if sy is not None:
            imp_by = by if by is not None else (gy - 23 if gy is not None else None)
            if imp_by is not None:
                age_s = sy - imp_by
                if age_s < 20 or age_s > 82:
                    out.append(Finding(2, "L2_AGE_AT_START", "HARD", mid, f"âge début={age_s} (sy={sy}, by={by}, gy={gy}) hors [20, 82]"))
                elif (age_s < 27 and acc not in ("founder", "family_heir")) or age_s > 72:
                    out.append(Finding(2, "L2_AGE_AT_START", "SOFT", mid, f"âge début={age_s} (sy={sy}, by={by}, gy={gy}, acc={acc})"))
            if gy is not None and sy < gy:
                sev = "SOFT" if acc in ("founder", "family_heir") else "HARD"
                out.append(Finding(2, "L2_START_GE_GRAD", sev, mid, f"start_year={sy} < graduation_year={gy} (acc={acc})"))
            dur = (ey if ey is not None else 2026) - sy
            if dur > 35 and acc not in ("founder", "family_heir"):
                out.append(Finding(2, "L2_DATES_AND_DURATION", "SOFT", mid, f"durée={dur} ans ({sy}..{ey or 2026}, acc={acc})"))

        et_l = m["exact_title"].strip().lower()
        if m["role_type"] == "CEO" and re.search(r"(ressources humaines|\bdrh\b|directeur juridique|secr[eé]taire g[eé]n[eé]ral|directeur financier|\bcfo\b)", et_l):
            out.append(Finding(2, "L2_ROLE_VS_TITLE", "SOFT", mid, f"CEO avec titre fonctionnel '{m['exact_title']}'"))
        if m["role_type"] == "COMEX_N1" and et_l in ("pdg", "président-directeur général", "président directeur général", "directeur général", "directrice générale"):
            out.append(Finding(2, "L2_ROLE_VS_TITLE", "SOFT", mid, f"COMEX_N1 avec titre nu de numéro 1 '{m['exact_title']}'"))

        # Living invariant 5G: detect stale departure URLs referencing the active incumbent leaving
        if m["is_current_2026"] == "true":
            surname = m["individual_id"].split("_")[-1].lower()
            if len(surname) >= 4:
                urls_to_scan = [m["source_url"]] + [u.strip() for u in ind["source_urls"].split(";") if u.strip()]
                for u in urls_to_scan:
                    ul = urlparse(u).path.lower()
                    hit = False
                    if re.search(rf"{re.escape(surname)}[-_]+(quitte|demissionne|limoge|remerci|cede-la-place|passe-le-relais)", ul):
                        # Ignore unrelated phrases like "quitte-les-etudes"
                        if "quitte-les-etudes" not in ul:
                            hit = True
                    elif re.search(rf"(depart|limogeage|demission)[-_]+de[-_]+(?:[a-z]+[-_]+)?{re.escape(surname)}\b", ul):
                        hit = True
                    else:
                        rm = REPLACE_TARGET_RE.search(ul)
                        if rm and surname in rm.group(1):
                            hit = True
                    if hit:
                        out.append(Finding(2, "L2_STALE_DEPARTURE_URL_CLUE", "SOFT", mid, f"URL suggère un départ de l'incumbent actif '{m['individual_id']}': {u[:110]}"))
                        break

        for k, v in m.items():
            if SENTINEL_MOJIBAKE_RE.search(v):
                out.append(Finding(1, "L1_ENCODING_SENTINELS", "HARD", f"{mid}.{k}", f"mojibake/sentinelle détecté: {v[:80]}"))

        # Living invariant 5H: EVERY mandate URL token must be deep, non-duplicate, and non-generic ranking
        mtoks = [u.strip() for u in m["source_url"].split(";") if u.strip()]
        seen_m: set[str] = set()
        for u in mtoks:
            if not _is_deep_url(u) or not u.startswith(("http://", "https://")):
                out.append(Finding(1, "L1_ALL_URLS_VALID_DEEP", "HARD", mid, f"URL non profonde ou malformée dans mandates.csv: '{u[:90]}'"))
            if u in seen_m:
                out.append(Finding(1, "L1_ALL_URLS_VALID_DEEP", "HARD", mid, f"URL dupliquée dans mandates.csv: '{u[:90]}'"))
            seen_m.add(u)
            if GENERIC_RANK_RE.search(u):
                out.append(Finding(1, "L1_NO_GENERIC_RANKING_FOR_PERSON", "HARD", mid, f"Classement générique interdit dans mandates.csv: '{u[:90]}'"))

    return out


def check_level3(comps: list[dict], inds: list[dict], mands: list[dict], sigs: list[dict]) -> list[Finding]:
    out: list[Finding] = []
    c_by = {c["company_id"]: c for c in comps}

    # Regime x accession compatibility + active on active company
    for m in mands:
        if m["company_id"] not in c_by:
            continue
        c = c_by[m["company_id"]]
        if m["is_current_2026"] == "true" and c["status_2026"] != "active":
            out.append(Finding(3, "L3_CURRENT_ON_ACTIVE_COMPANY", "HARD", m["mandate_id"], f"mandat courant sur entreprise status={c['status_2026']}"))
        if m["role_type"] == "CEO":
            reg, acc = c["ownership_regime"], m["accession_mode"]
            if reg == "eep_public" and acc in ("founder", "family_heir"):
                out.append(Finding(3, "L3_REGIME_ACCESSION_COMPAT", "HARD", m["mandate_id"], f"eep_public incompatible avec {acc}"))
            if reg in ("foreign_subsidiary", "listed_private", "unlisted_family") and acc == "state_appointment":
                out.append(Finding(3, "L3_REGIME_ACCESSION_COMPAT", "SOFT", m["mandate_id"], f"{reg} avec state_appointment ({m['individual_id']})"))
            # Living invariant 5I: dynamic regime_at_mandate_start coherence
            rs = m.get("regime_at_mandate_start", "").strip()
            if rs not in ("listed_private", "eep_public", "unlisted_family", "foreign_subsidiary", "mixed_state_private", "mutual_or_cooperative"):
                out.append(Finding(2, "L2_REGIME_AT_START_COHERENCE", "HARD", m["mandate_id"], f"regime_at_mandate_start invalide: '{rs}'"))
            elif rs == "eep_public" and acc in ("founder", "family_heir"):
                out.append(Finding(2, "L2_REGIME_AT_START_COHERENCE", "HARD", m["mandate_id"], f"regime_at_mandate_start=eep_public incompatible avec {acc}"))
            elif m["is_current_2026"] == "true" and re.match(r"^2026", m["start_date"].strip()) and rs != reg:
                out.append(Finding(2, "L2_REGIME_AT_START_COHERENCE", "SOFT", m["mandate_id"], f"mandat débuté en 2026 avec regime_at_mandate_start={rs} != ownership_regime={reg}"))

    # Simultaneous active CEO mandates across different root groups
    act_ceos: dict[str, list[str]] = defaultdict(list)
    for m in mands:
        if m["role_type"] == "CEO" and m["is_current_2026"] == "true":
            act_ceos[m["individual_id"]].append(m["company_id"])
    for iid, cids in sorted(act_ceos.items()):
        if len(cids) >= 2:
            roots = sorted({_root_group(cid, c_by) for cid in cids})
            if len(roots) > 1:
                out.append(Finding(3, "L3_SIMULTANEOUS_ACTIVE_CEOS", "SOFT", iid, f"cumul CEO actif hors même groupe: {sorted(cids)} -> roots={roots}"))

    # N-1 control sample coherence
    n1_counts = Counter(m["company_id"] for m in mands if m["role_type"] == "COMEX_N1" and m["is_current_2026"] == "true")
    for c in comps:
        cid = c["company_id"]
        in_s = c["in_n1_control_sample"] == "true"
        has_n1 = n1_counts[cid] > 0
        if in_s != has_n1:
            out.append(Finding(3, "L3_N1_SAMPLE_COHERENCE", "HARD", cid, f"in_n1_control_sample={in_s} mais {n1_counts[cid]} COMEX_N1 actifs"))
        if in_s and c["comex_n1_public_available"] != "true":
            out.append(Finding(3, "L3_N1_SAMPLE_COHERENCE", "HARD", cid, f"in_n1_control_sample=true mais comex_n1_public_available={c['comex_n1_public_available']}"))

    # parent_group_id acyclicity & top-level flag
    for c in comps:
        cid = c["company_id"]
        pg = c["parent_group_id"].strip()
        if pg:
            if pg not in c_by:
                out.append(Finding(3, "L3_PARENT_GRAPH_AND_TOP_LEVEL", "HARD", cid, f"parent_group_id='{pg}' introuvable"))
            if c["is_consolidated_top_level"] == "true":
                out.append(Finding(3, "L3_PARENT_GRAPH_AND_TOP_LEVEL", "HARD", cid, f"filiale de '{pg}' mais is_consolidated_top_level=true"))
            seen, cur = {cid}, pg
            while cur:
                if cur in seen:
                    out.append(Finding(3, "L3_PARENT_GRAPH_AND_TOP_LEVEL", "HARD", cid, f"cycle parent_group_id depuis '{cid}'"))
                    break
                seen.add(cur)
                cur = c_by.get(cur, {}).get("parent_group_id", "").strip()

    # Living invariant 5H: no directory URLs (kerix/charika/telecontact) on MASI/EEP mandates
    for m in mands:
        c = c_by.get(m["company_id"])
        if not c:
            continue
        if (c["is_masi_2026"] == "true" or c["ownership_regime"] == "eep_public") and DIRECTORY_RE.search(m["source_url"]):
            out.append(Finding(3, "L2_NO_DIRECTORY_ON_CORE", "SOFT", m["mandate_id"], f"annuaire obsolète sur MASI/EEP: {m['source_url'][:90]}"))

    # Living invariant 5J: board_seats.csv & institutional_roles.csv integrity
    bs_path = DATA_DIR / "board_seats.csv"
    if not bs_path.exists():
        out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", "board_seats.csv", "fichier manquant"))
    else:
        with bs_path.open(encoding="utf-8", newline="") as f:
            bs_rows = list(csv.DictReader(f))
        c_by_all = {c["company_id"]: c for c in comps}
        i_ids_all = {i["individual_id"] for i in inds}
        seen_cd: set[tuple[str, str]] = set()
        top25_expected = {c["company_id"] for c in comps if c["in_n1_control_sample"] == "true"}
        top25_seen = {r["company_id"] for r in bs_rows}
        miss_t25 = sorted(top25_expected - top25_seen)
        if miss_t25:
            out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", "board_seats.csv", f"Top 25 non couverts: {miss_t25}"))
        for r in bs_rows:
            sid = r["seat_id"]
            if r["company_id"] not in c_by_all:
                out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", sid, f"company_id inconnu: {r['company_id']}"))
            if r["individual_id"].strip() and r["individual_id"].strip() not in i_ids_all:
                out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", sid, f"individual_id inconnu: {r['individual_id']}"))
            cd = (r["company_id"], r["director_id"])
            if cd in seen_cd:
                out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", sid, f"doublon (company_id, director_id): {cd}"))
            seen_cd.add(cd)
            if not _is_deep_url(r["source_url"]) or GENERIC_RANK_RE.search(r["source_url"]):
                out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", sid, f"URL invalide/générique: {r['source_url'][:80]}"))
            if any(SENTINEL_MOJIBAKE_RE.search(v) for v in r.values()):
                out.append(Finding(3, "L3_BOARD_SEATS_INTEGRITY", "HARD", sid, "mojibake/sentinelle détecté"))

    ir_path = DATA_DIR / "institutional_roles.csv"
    if not ir_path.exists():
        out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", "institutional_roles.csv", "fichier manquant"))
    else:
        with ir_path.open(encoding="utf-8", newline="") as f:
            ir_rows = list(csv.DictReader(f))
        i_ids_all = {i["individual_id"] for i in inds}
        valid_ic = {"cgem_patronat", "government_minister", "ministerial_cabinet", "royal_commission_csmd", "regulator_central_bank"}
        for r in ir_rows:
            irid = r["inst_role_id"]
            if r["individual_id"] not in i_ids_all:
                out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", irid, f"individual_id inconnu: {r['individual_id']}"))
            if r["institution_category"] not in valid_ic:
                out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", irid, f"catégorie invalide: {r['institution_category']}"))
            if r.get("timing_vs_ceo", "") not in {"pre_ceo", "same_year", "post_ceo", "n1_only", "unknown"}:
                out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", irid, f"timing_vs_ceo invalide: {r.get('timing_vs_ceo', '')}"))
            if r["start_year"] and r["end_year"] and int(r["start_year"]) > int(r["end_year"]):
                out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", irid, f"start_year > end_year ({r['start_year']} > {r['end_year']})"))
            if not _is_deep_url(r["source_url"]) or GENERIC_RANK_RE.search(r["source_url"]):
                out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", irid, f"URL invalide/générique: {r['source_url'][:80]}"))
            if any(SENTINEL_MOJIBAKE_RE.search(v) for v in r.values()):
                out.append(Finding(3, "L3_INSTITUTIONAL_ROLES_INTEGRITY", "HARD", irid, "mojibake/sentinelle détecté"))

    # Signals schema & entity_id check
    for s in sigs:
        ln = s.get("_line", "?")
        for req in ("date", "entity_id", "signal_type", "detail", "source"):
            if not str(s.get(req, "")).strip():
                out.append(Finding(3, "L3_SIGNALS_SCHEMA", "HARD", f"signal_L{ln}", f"champ requis '{req}' vide"))
        eid = str(s.get("entity_id", "")).strip()
        if eid and eid not in c_by:
            out.append(Finding(3, "L3_SIGNALS_SCHEMA", "SOFT", eid, f"signal transversal L{ln} hors companies.csv"))
        if SENTINEL_MOJIBAKE_RE.search(json.dumps(s, ensure_ascii=False)):
            out.append(Finding(1, "L1_ENCODING_SENTINELS", "HARD", f"signal_L{ln}", "mojibake/sentinelle détecté dans signals.jsonl"))

    return out


def check_level4(comps: list[dict]) -> list[Finding]:
    out: list[Finding] = []
    for c in comps:
        cid = c["company_id"]
        rv = c["revenue_mad_millions"].strip()
        mt = c["revenue_metric_type"].strip()
        if rv:
            try:
                v = float(rv)
            except ValueError:
                out.append(Finding(4, "L4_REVENUE_PLAUSIBILITY", "HARD", cid, f"revenue_mad_millions non numérique: '{rv}'"))
                continue
            if v <= 0:
                out.append(Finding(4, "L4_REVENUE_PLAUSIBILITY", "HARD", cid, f"revenue_mad_millions={v} <= 0"))
            if not mt:
                out.append(Finding(4, "L4_REVENUE_PLAUSIBILITY", "HARD", cid, f"revenue_metric_type manquant pour revenue={v}"))
            if mt in ("Actifs", "Cotisations"):
                if mt == "Actifs" and c["sector"] not in ("Banque", "Assurance", "Holding diversifié"):
                    out.append(Finding(4, "L4_MACRO_PARTITIONS", "HARD", cid, f"Actifs sur secteur non financier '{c['sector']}'"))
                if mt == "Actifs" and v > 500000:
                    out.append(Finding(4, "L4_REVENUE_PLAUSIBILITY", "SOFT", cid, f"Actifs extrêmes={v} MDH"))
                if mt == "Cotisations" and c["is_public_agency"] != "true":
                    out.append(Finding(4, "L4_MACRO_PARTITIONS", "HARD", cid, f"Cotisations sur entité non-agence publique"))
            else:
                if v < 10 or v > 100000:
                    out.append(Finding(4, "L4_REVENUE_PLAUSIBILITY", "SOFT", cid, f"{mt} extrême={v} MDH ({c['revenue_year']})"))
        for k, v in c.items():
            if SENTINEL_MOJIBAKE_RE.search(v):
                out.append(Finding(1, "L1_ENCODING_SENTINELS", "HARD", f"{cid}.{k}", f"mojibake/sentinelle détecté: {v[:80]}"))
        if not _is_deep_url(c["source_url"]) or not c["source_url"].strip().startswith(("http://", "https://")):
            out.append(Finding(1, "L1_ALL_URLS_VALID_DEEP", "HARD", cid, f"URL non profonde ou malformée dans companies.csv: '{c['source_url'][:90]}'"))

    active = [c for c in comps if c["status_2026"] == "active"]
    masi_act = [c for c in active if c["is_masi_2026"] == "true"]
    non_masi_act = [c for c in active if c["is_masi_2026"] == "false"]
    if len(masi_act) + len(non_masi_act) != len(active):
        out.append(Finding(4, "L4_MACRO_PARTITIONS", "HARD", "companies_partition", "MASI + non-MASI != actifs"))
    panel_n = sum(1 for c in comps if c["in_longitudinal_panel_2000_2026"] == "true")
    if panel_n != 146:
        out.append(Finding(4, "L4_MACRO_PARTITIONS", "HARD", "panel_2000_2026", f"effectif panel={panel_n} != 146"))
    n1_n = sum(1 for c in comps if c["in_n1_control_sample"] == "true")
    if n1_n != 25:
        out.append(Finding(4, "L4_MACRO_PARTITIONS", "HARD", "n1_control_sample", f"effectif N-1={n1_n} != 25"))
    # Living invariant 5I/5M: active MASI must have vintage >= 2024 (HARD); non-MASI FY2023 is SOFT (if latest public)
    for c in active:
        ry = c["revenue_year"].strip()
        if c["revenue_mad_millions"].strip() and (not ry or int(ry) < 2024):
            sev = "HARD" if c["is_masi_2026"] == "true" else "SOFT"
            out.append(Finding(4, "L4_REVENUE_VINTAGE_CORE", sev, c["company_id"], f"millésime CA obsolète: revenue_year='{ry}' < 2024"))
    return out


def check_level5(comps: list[dict], inds: list[dict], mands: list[dict]) -> list[Finding]:
    out: list[Finding] = []
    present = {p.name for p in TABLES_DIR.glob("*.csv")}
    missing = sorted(EXPECTED_TABLES - present)
    if missing:
        out.append(Finding(5, "L5_TABLES_COMPLETE", "HARD", "reports/tables", f"tables manquantes: {missing}"))
        return out

    # Check convergence & no Inf across all 25 CSVs
    for fname in sorted(EXPECTED_TABLES):
        p = TABLES_DIR / fname
        df = pd.read_csv(p)
        if len(df) == 0:
            out.append(Finding(5, "L5_TABLES_COMPLETE", "HARD", fname, "CSV vide"))
            continue
        if "converged" in df.columns:
            bad = df[df["converged"] != True]  # noqa: E712
            if len(bad):
                out.append(Finding(5, "L5_MODEL_CONVERGENCE", "HARD", fname, f"{len(bad)} ligne(s) non convergée(s)"))
        num = df.select_dtypes(include=["number"])
        for col in num.columns:
            if num[col].isin([float("inf"), float("-inf")]).any():
                out.append(Finding(5, "L5_NO_INF_OR_BAD_NAN", "HARD", f"{fname}.{col}", "valeur Inf/-Inf détectée"))
        for col in ("n_alumni", "n_mandates", "ceo_n", "n1_n", "n_total"):
            if col in df.columns and df[col].isna().any():
                out.append(Finding(5, "L5_NO_INF_OR_BAD_NAN", "HARD", f"{fname}.{col}", "NaN inattendu dans colonne de comptage"))

    # Guarantee Actifs & Cotisations are excluded from m5_size_effects.csv flow quartiles
    max_flow = max(
        float(c["revenue_mad_millions"])
        for c in comps
        if c["status_2026"] == "active" and c["revenue_mad_millions"].strip() and c["revenue_metric_type"] not in ("Actifs", "Cotisations")
    )
    df_sz = pd.read_csv(TABLES_DIR / "m5_size_effects.csv")
    q4 = df_sz[df_sz["quartile"] == "Q4_plus_grand"]
    if len(q4) == 1 and float(q4.iloc[0]["rev_max_mad_m"]) > max_flow + 1.0:
        out.append(
            Finding(
                5, "L5_ACTIFS_EXCLUDED_FROM_SIZE", "HARD", "m5_size_effects.csv",
                f"Q4 rev_max={q4.iloc[0]['rev_max_mad_m']} > max flux CA/PNB/Primes={max_flow:.1f} (Actifs mélangés aux flux!)",
            )
        )

    # Sample counts coherence
    i_by = {i["individual_id"]: i for i in inds}
    act_ceo = [m for m in mands if m["role_type"] == "CEO" and m["is_current_2026"] == "true"]
    act_n1 = [m for m in mands if m["role_type"] == "COMEX_N1" and m["is_current_2026"] == "true"]
    act_women = [m for m in act_ceo if i_by[m["individual_id"]]["gender"] == "F"]

    df_m1 = pd.read_csv(TABLES_DIR / "m1_profiles_by_regime.csv")
    m1_all = int(df_m1[df_m1["ownership_regime"] == "ALL"]["n_mandates"].iloc[0])
    if m1_all != len(act_ceo):
        out.append(Finding(5, "L5_SAMPLE_COUNTS_MATCH", "HARD", "m1_profiles_by_regime.csv", f"ALL={m1_all} != CEO actifs={len(act_ceo)}"))

    df_m3 = pd.read_csv(TABLES_DIR / "m3_n1_vs_ceo_bivariate.csv")
    sp_a_fem = df_m3[(df_m3["spec"] == "specA_top25_matched") & (df_m3["feature"] == "female_f")].iloc[0]
    if int(sp_a_fem["ceo_n"]) != 25 or int(sp_a_fem["n1_n"]) != len(act_n1):
        out.append(Finding(5, "L5_SAMPLE_COUNTS_MATCH", "HARD", "m3_n1_vs_ceo_bivariate.csv", f"Spec A ({sp_a_fem['ceo_n']}, {sp_a_fem['n1_n']}) != (25, {len(act_n1)})"))

    df_w = pd.read_csv(TABLES_DIR / "m5_women_ceos_all_regimes.csv")
    if len(df_w) != len(act_women):
        out.append(Finding(5, "L5_SAMPLE_COUNTS_MATCH", "HARD", "m5_women_ceos_all_regimes.csv", f"n={len(df_w)} != femmes CEO actives={len(act_women)}"))

    df_age = pd.read_csv(TABLES_DIR / "m5_age_at_appointment.csv")
    if "cohort_2000_plus_non_founder" not in set(df_age["dimension"]):
        out.append(Finding(5, "L5_SAMPLE_COUNTS_MATCH", "HARD", "m5_age_at_appointment.csv", "strate cohort_2000_plus_non_founder manquante"))

    # Living invariant 5G: verify managerial aging mechanism table & required blocks
    df_ag = pd.read_csv(TABLES_DIR / "m5_aging_mechanism.csv")
    req_blocks = {
        "obs_vs_grad", "career_length_grad", "by_regime", "by_accession",
        "by_sector", "first_vs_serial", "predecessor_links",
        "cohort_birth_year", "stock_vs_flow", "ols_decomposition",
    }
    miss_blocks = sorted(req_blocks - set(df_ag["block"]))
    if miss_blocks:
        out.append(Finding(5, "L5_AGING_MECHANISM_TABLE", "HARD", "m5_aging_mechanism.csv", f"blocs manquants: {miss_blocks}"))
    panel_2k_nf_n = sum(
        1 for m in mands
        if m["role_type"] == "CEO"
        and re.match(r"^\d{4}", m["start_date"].strip())
        and int(m["start_date"][:4]) >= 2000
        and m["accession_mode"] not in ("founder", "family_heir")
        and any(c["company_id"] == m["company_id"] and c["in_longitudinal_panel_2000_2026"] == "true" for c in comps)
    )
    ovg = df_ag[(df_ag["block"] == "obs_vs_grad") & (df_ag["metric"] == "ALL_2000_plus_non_founder")]
    if len(ovg) == 1 and int(ovg.iloc[0]["n_total"]) != panel_2k_nf_n:
        out.append(Finding(5, "L5_AGING_MECHANISM_TABLE", "HARD", "m5_aging_mechanism.csv", f"n_total={ovg.iloc[0]['n_total']} != attendu {panel_2k_nf_n}"))

    return out


def validate_exceptions_registry(excs: list[dict], soft_keys: set[tuple[str, str]]) -> tuple[list[Finding], set[tuple[str, str]]]:
    issues: list[Finding] = []
    valid_keys: set[tuple[str, str]] = set()
    req_fields = ("rule_id", "entity_id", "reason", "source_url", "verified_date")
    for idx, ex in enumerate(excs):
        for f in req_fields:
            if not str(ex.get(f, "")).strip():
                issues.append(Finding(0, "EXC_SCHEMA", "HARD", f"exc_{idx}", f"champ requis '{f}' manquant"))
        u = str(ex.get("source_url", "")).strip()
        if not _is_deep_url(u):
            issues.append(Finding(0, "EXC_SOURCE_URL", "HARD", f"{ex.get('rule_id')}:{ex.get('entity_id')}", f"source_url non profonde: '{u}'"))
        vd = str(ex.get("verified_date", "")).strip()
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", vd):
            issues.append(Finding(0, "EXC_DATE", "HARD", f"{ex.get('rule_id')}:{ex.get('entity_id')}", f"verified_date invalide: '{vd}'"))
        k = (str(ex.get("rule_id", "")).strip(), str(ex.get("entity_id", "")).strip())
        if k in valid_keys:
            issues.append(Finding(0, "EXC_DUPLICATE", "HARD", f"{k[0]}:{k[1]}", "exception dupliquée"))
        valid_keys.add(k)
        if k not in soft_keys:
            issues.append(Finding(0, "EXC_ORPHAN", "HARD", f"{k[0]}:{k[1]}", "exception orpheline (SOFT FLAG disparu)"))
    return issues, valid_keys


def run_all_checks() -> dict:
    comps, inds, mands, sigs, excs = _load_dataset()
    findings_by_level = {
        1: check_level1(comps, inds, mands),
        2: check_level2(inds, mands),
        3: check_level3(comps, inds, mands, sigs),
        4: check_level4(comps),
        5: check_level5(comps, inds, mands),
    }
    all_findings = [f for lvl in (1, 2, 3, 4, 5) for f in findings_by_level[lvl]]
    soft_keys = {f.key() for f in all_findings if f.severity == "SOFT"}
    exc_issues, ack_keys = validate_exceptions_registry(excs, soft_keys)

    hard_fails = [f for f in all_findings if f.severity == "HARD"]
    soft_ack = [f for f in all_findings if f.severity == "SOFT" and f.key() in ack_keys]
    soft_unack = [f for f in all_findings if f.severity == "SOFT" and f.key() not in ack_keys]

    return {
        "by_level": findings_by_level,
        "all": all_findings,
        "exc_issues": exc_issues,
        "ack_keys": ack_keys,
        "hard_fails": hard_fails,
        "soft_ack": soft_ack,
        "soft_unack": soft_unack,
    }


def _assert_level(lvl: int) -> None:
    res = run_all_checks()
    hard = [f for f in res["by_level"][lvl] if f.severity == "HARD"]
    unack = [f for f in res["by_level"][lvl] if f.severity == "SOFT" and f.key() not in res["ack_keys"]]
    msgs = [f"[HARD] {f.rule_id} ({f.entity_id}): {f.message}" for f in hard]
    msgs += [f"[SOFT_UNACK] {f.rule_id} ({f.entity_id}): {f.message}" for f in unack]
    assert not msgs, "\n".join(msgs)


def test_level1_individuals() -> None:
    _assert_level(1)


def test_level2_mandates() -> None:
    _assert_level(2)


def test_level3_inter_tables() -> None:
    _assert_level(3)


def test_level4_companies_macro() -> None:
    _assert_level(4)


def test_level5_analytical_tables() -> None:
    _assert_level(5)


def test_exceptions_registry_valid() -> None:
    res = run_all_checks()
    msgs = [f"[{f.rule_id}] {f.entity_id}: {f.message}" for f in res["exc_issues"]]
    assert not msgs, "\n".join(msgs)
