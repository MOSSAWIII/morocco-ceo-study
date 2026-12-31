#!/usr/bin/env python3
"""Socle commun reproductible pour les analyses statistiques, économétriques et réseaux (Task Packet 5).

Fournit :
- Chargement propre UTF-8 de companies.csv, individuals.csv, mandates.csv, signals.jsonl.
- Variables dérivées standardisées (school_bucket, cohort, cluster_id, durée en années).
- V de Cramér (brut et corrigé de Bergsma), Fisher exact, chi2, tendance de Cochran-Armitage.
- Kaplan-Meier (survie, médiane + IC Greenwood 95 %, S(5y), S(10y)) et test log-rank Mantel-Haenszel.
- Régression logistique pénalisée de Firth (prior de Jeffreys, Newton-Raphson avec step-halving,
  OR, IC 95 % Wald et p-values par test du rapport de vraisemblance pénalisé PLRT).
"""
from __future__ import annotations

import calendar
import datetime as dt
import json
import math
import re
import unicodedata
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent.parent
DATA_DIR = ROOT / "data"
REPORTS_DIR = ROOT / "reports"
TABLES_DIR = REPORTS_DIR / "tables"
CUTOFF_DATE = dt.date(2026, 12, 30)

COHORT_ORDER = ["<2000", "2000-2007", "2008-2015", "2016-2020", "2021-2026"]
MAIN_REGIMES = ["listed_private", "eep_public", "unlisted_family", "foreign_subsidiary"]
SMALL_REGIMES = ["mixed_state_private", "mutual_or_cooperative"]


def ensure_tables_dir() -> Path:
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    return TABLES_DIR


def load_all() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, list[dict]]:
    companies = pd.read_csv(DATA_DIR / "companies.csv", dtype=str, keep_default_na=False)
    individuals = pd.read_csv(DATA_DIR / "individuals.csv", dtype=str, keep_default_na=False)
    mandates = pd.read_csv(DATA_DIR / "mandates.csv", dtype=str, keep_default_na=False)
    signals = [
        json.loads(line)
        for line in (DATA_DIR / "signals.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    # Numeric & boolean conversions
    companies["revenue_num"] = pd.to_numeric(companies["revenue_mad_millions"], errors="coerce")
    for col in (
        "is_consolidated_top_level", "is_joint_venture", "is_holding_head",
        "is_public_agency", "has_autonomous_ceo", "is_masi_2026",
        "in_longitudinal_panel_2000_2026", "in_n1_control_sample",
    ):
        companies[col + "_b"] = companies[col] == "true"
    parent_map = dict(zip(companies["company_id"].str.strip(), companies["parent_group_id"].str.strip()))

    def _resolve_root(cid: str) -> str:
        cur = cid
        seen: set[str] = set()
        while True:
            pg = parent_map.get(cur, "")
            if not pg or pg not in parent_map or pg in seen:
                return cur
            seen.add(cur)
            cur = pg

    companies["cluster_id"] = companies["company_id"].str.strip().map(_resolve_root)

    individuals["birth_year_num"] = pd.to_numeric(individuals["birth_year"], errors="coerce")
    individuals["graduation_year_num"] = pd.to_numeric(individuals["graduation_year"], errors="coerce")
    # In-memory generational proxies ONLY (never written back to CSVs — D-39 / D-40)
    individuals["cohort_grad_proxy"] = np.where(
        individuals["graduation_year_num"].notna(),
        individuals["graduation_year_num"],
        individuals["birth_year_num"] + 23.0,
    )
    individuals["implied_birth_year"] = np.where(
        individuals["birth_year_num"].notna(),
        individuals["birth_year_num"],
        individuals["graduation_year_num"] - 23.0,
    )
    individuals["score10"] = pd.to_numeric(individuals["data_completeness_score"], errors="coerce")
    individuals["school_bucket"] = individuals["primary_school_category"].map(school_bucket)
    individuals["is_fr_ge"] = individuals["primary_school_category"].isin(["fr_grande_ecole_ing", "fr_grande_ecole_com"])
    individuals["is_ma_ge"] = individuals["primary_school_category"].isin(["ma_grande_ecole_ing", "ma_grande_ecole_com"])
    individuals["school_known"] = individuals["primary_school_category"].isin(["", "unknown"]) == False
    individuals["is_female"] = individuals["gender"] == "F"
    individuals["neg_conf"] = individuals["notes"].str.contains(r"\[NEGATIVE_CONFIRMATION_NO_PUBLIC_BIO\]", regex=True)

    mandates["is_current_b"] = mandates["is_current_2026"] == "true"
    mandates["start_dt"] = mandates["start_date"].map(parse_partial_midpoint)
    mandates["end_dt"] = [
        CUTOFF_DATE if cur else parse_partial_midpoint(ed)
        for cur, ed in zip(mandates["is_current_b"], mandates["end_date"])
    ]
    mandates["start_year"] = mandates["start_date"].map(lambda s: int(s[:4]) if re.match(r"^\d{4}", s) else np.nan)
    mandates["cohort"] = mandates["start_date"].map(cohort_of)
    mandates["event_ended"] = (~mandates["is_current_b"]).astype(int)
    mandates["duration_years"] = [
        max(0.08, (ed - sd).days / 365.25) if (sd is not None and ed is not None and ed >= sd) else np.nan
        for sd, ed in zip(mandates["start_dt"], mandates["end_dt"])
    ]
    return companies, individuals, mandates, signals


def build_merged(companies: pd.DataFrame, individuals: pd.DataFrame, mandates: pd.DataFrame) -> pd.DataFrame:
    df = mandates.merge(companies, on="company_id", how="left", suffixes=("", "_comp"))
    df = df.merge(individuals, on="individual_id", how="left", suffixes=("", "_ind"))
    age_obs = np.where(
        df["start_year"].notna() & df["birth_year_num"].notna(),
        df["start_year"] - df["birth_year_num"],
        np.nan,
    )
    age_imp = np.where(
        df["start_year"].notna() & df["implied_birth_year"].notna(),
        df["start_year"] - df["implied_birth_year"],
        np.nan,
    )
    df["age_at_start_obs"] = np.where((age_obs >= 18) & (age_obs <= 95), age_obs, np.nan)
    df["age_at_start_imp"] = np.where((age_imp >= 18) & (age_imp <= 95), age_imp, np.nan)
    return df


def school_bucket(cat: str) -> str:
    if cat in {"fr_grande_ecole_ing", "fr_grande_ecole_com"}:
        return "fr_grande_ecole"
    if cat in {"ma_grande_ecole_ing", "ma_grande_ecole_com"}:
        return "ma_grande_ecole"
    if cat in {"intl_north_america", "intl_europe_other"}:
        return "intl"
    if cat in {"fr_university", "ma_university", "other_or_self_taught"}:
        return cat
    return "unknown"


def cohort_of(start_date: str) -> str:
    s = (start_date or "").strip()
    if not re.match(r"^\d{4}", s):
        return ""
    y = int(s[:4])
    if y < 2000:
        return "<2000"
    if y <= 2007:
        return "2000-2007"
    if y <= 2015:
        return "2008-2015"
    if y <= 2020:
        return "2016-2020"
    return "2021-2026"


def parse_partial_midpoint(s: str) -> dt.date | None:
    s = (s or "").strip()
    if not s or not re.match(r"^\d{4}(-\d{2}(-\d{2})?)?$", s):
        return None
    parts = s.split("-")
    y = int(parts[0])
    if len(parts) == 1:
        return dt.date(y, 7, 1)
    m = int(parts[1])
    if not (1 <= m <= 12):
        return None
    if len(parts) == 2:
        d = min(15, calendar.monthrange(y, m)[1])
        return dt.date(y, m, d)
    d = min(int(parts[2]), calendar.monthrange(y, m)[1])
    return dt.date(y, m, d)


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def wilson_ci(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    if n <= 0:
        return (math.nan, math.nan)
    z = stats.norm.ppf(1 - alpha / 2)
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z**2 / (4 * n)) / n) / denom
    return max(0.0, center - half), min(1.0, center + half)


def cramers_v(table: np.ndarray) -> tuple[float, float, float, int]:
    """Return (V_raw, V_bias_corrected_Bergsma, chi2_p, dof)."""
    tbl = np.asarray(table, dtype=float)
    tbl = tbl[tbl.sum(axis=1) > 0][:, tbl.sum(axis=0) > 0]
    if tbl.shape[0] < 2 or tbl.shape[1] < 2 or tbl.sum() == 0:
        return (math.nan, math.nan, math.nan, 0)
    chi2, p, dof, _ = stats.chi2_contingency(tbl)
    n = tbl.sum()
    r, k = tbl.shape
    phi2 = chi2 / n
    v_raw = math.sqrt(phi2 / min(k - 1, r - 1))
    phi2_corr = max(0.0, phi2 - ((k - 1) * (r - 1)) / (n - 1))
    r_corr = r - ((r - 1) ** 2) / (n - 1)
    k_corr = k - ((k - 1) ** 2) / (n - 1)
    denom = min(k_corr - 1, r_corr - 1)
    v_corr = math.sqrt(phi2_corr / denom) if denom > 0 else 0.0
    return (v_raw, v_corr, float(p), int(dof))


def fisher_or_chi2(a: int, b: int, c: int, d: int) -> tuple[float, float, str]:
    """2x2 table [[a, b], [c, d]] -> (odds_ratio, p_value, test_name)."""
    tbl = np.array([[a, b], [c, d]], dtype=int)
    if tbl.sum() == 0 or tbl.sum(axis=0).min() == 0 or tbl.sum(axis=1).min() == 0:
        return (math.nan, 1.0, "degenerate")
    od, p = stats.fisher_exact(tbl)
    return (float(od), float(p), "fisher_exact")


def cochran_armitage_trend(successes: Iterable[int], totals: Iterable[int]) -> tuple[float, float]:
    """Cochran-Armitage linear trend test with integer cohort scores 0..K-1. Returns (Z, p_two_sided)."""
    s = np.asarray(list(successes), dtype=float)
    n = np.asarray(list(totals), dtype=float)
    mask = n > 0
    s, n = s[mask], n[mask]
    if len(n) < 2 or s.sum() == 0 or s.sum() == n.sum():
        return (math.nan, math.nan)
    x = np.arange(len(n), dtype=float)
    N = n.sum()
    p_bar = s.sum() / N
    x_bar = (n * x).sum() / N
    num = (s * (x - x_bar)).sum()
    var = p_bar * (1 - p_bar) * (n * (x - x_bar) ** 2).sum()
    if var <= 0:
        return (math.nan, math.nan)
    z = num / math.sqrt(var)
    p = 2 * (1 - stats.norm.cdf(abs(z)))
    return (float(z), float(p))


def kaplan_meier(durations: np.ndarray, events: np.ndarray) -> dict:
    """Exact Kaplan-Meier estimator with Greenwood 95% CI, median survival, S(5y), S(10y)."""
    d = np.asarray(durations, dtype=float)
    e = np.asarray(events, dtype=int)
    ok = np.isfinite(d) & (d >= 0)
    d, e = d[ok], e[ok]
    n_total = len(d)
    n_events = int(e.sum())
    if n_total == 0:
        return {"n": 0, "events": 0, "censored": 0, "median": math.nan, "median_lo": math.nan,
                "median_hi": math.nan, "s5": math.nan, "s10": math.nan, "rmst_15": math.nan, "table": []}
    times = np.sort(np.unique(d[e == 1]))
    s = 1.0
    gw = 0.0
    rows = []
    for t in times:
        at_risk = int(np.sum(d >= t))
        di = int(np.sum((d == t) & (e == 1)))
        if at_risk > 0 and di > 0:
            s *= (1.0 - di / at_risk)
            if at_risk > di:
                gw += di / (at_risk * (at_risk - di))
            se = s * math.sqrt(gw) if gw > 0 else 0.0
            lo = max(0.0, s - 1.96 * se)
            hi = min(1.0, s + 1.96 * se)
            rows.append((float(t), at_risk, di, s, se, lo, hi))

    def s_at(t0: float) -> float:
        val = 1.0
        for t, _, _, sv, _, _, _ in rows:
            if t <= t0:
                val = sv
            else:
                break
        return val

    def quantile_from_col(col_idx: int) -> float:
        for r in rows:
            if r[col_idx] <= 0.5:
                return r[0]
        return math.nan

    # Restricted Mean Survival Time up to 15 years
    rmst = 0.0
    prev_t = 0.0
    prev_s = 1.0
    for t, _, _, sv, _, _, _ in rows:
        if t > 15.0:
            rmst += (15.0 - prev_t) * prev_s
            prev_t = 15.0
            break
        rmst += (t - prev_t) * prev_s
        prev_t = t
        prev_s = sv
    if prev_t < 15.0:
        rmst += (15.0 - prev_t) * prev_s

    return {
        "n": n_total,
        "events": n_events,
        "censored": n_total - n_events,
        "median": quantile_from_col(3),
        "median_lo": quantile_from_col(5),
        "median_hi": quantile_from_col(6),
        "s5": s_at(5.0),
        "s10": s_at(10.0),
        "rmst_15": rmst,
        "table": rows,
    }


def logrank_test(durations: np.ndarray, events: np.ndarray, groups: np.ndarray) -> tuple[float, float, int]:
    """Mantel-Haenszel k-group log-rank test. Returns (chi2_stat, p_value, dof)."""
    d = np.asarray(durations, dtype=float)
    e = np.asarray(events, dtype=int)
    g = np.asarray(groups)
    ok = np.isfinite(d) & (d >= 0)
    d, e, g = d[ok], e[ok], g[ok]
    uniq = sorted(pd.unique(g))
    k = len(uniq)
    if k < 2:
        return (math.nan, math.nan, 0)
    times = np.sort(np.unique(d[e == 1]))
    O_minus_E = np.zeros(k, dtype=float)
    V = np.zeros((k, k), dtype=float)
    for t in times:
        risk_mask = d >= t
        evt_mask = (d == t) & (e == 1)
        n_j = np.array([np.sum(risk_mask & (g == grp)) for grp in uniq], dtype=float)
        d_j = np.array([np.sum(evt_mask & (g == grp)) for grp in uniq], dtype=float)
        N = n_j.sum()
        D = d_j.sum()
        if N <= 1 or D == 0:
            continue
        O_minus_E += d_j - D * (n_j / N)
        factor = D * (N - D) / (N * N * (N - 1))
        for i in range(k):
            for j in range(k):
                if i == j:
                    V[i, j] += factor * n_j[i] * (N - n_j[i])
                else:
                    V[i, j] -= factor * n_j[i] * n_j[j]
    # Drop last redundant group
    u = O_minus_E[:-1]
    v_sub = V[:-1, :-1]
    try:
        stat = float(u.T @ np.linalg.pinv(v_sub) @ u)
        dof = int(np.linalg.matrix_rank(v_sub))
        p = float(1 - stats.chi2.cdf(stat, dof)) if dof > 0 else math.nan
        return (stat, p, dof)
    except np.linalg.LinAlgError:
        return (math.nan, math.nan, 0)


def _firth_fit(X: np.ndarray, y: np.ndarray, max_iter: int = 200, tol: float = 1e-7) -> tuple[np.ndarray, np.ndarray, float, bool]:
    """Core Firth penalized logistic regression via Newton-Raphson with Jeffreys prior."""
    n, p = X.shape
    beta = np.zeros(p, dtype=float)

    def eval_ll_pen(b: np.ndarray):
        eta = np.clip(X @ b, -30, 30)
        pi = 1.0 / (1.0 + np.exp(-eta))
        w = np.clip(pi * (1.0 - pi), 1e-12, None)
        # Fisher information I = X^T W X
        XW = X * w[:, None]
        I = XW.T @ X
        # Small ridge only if numerically singular
        sign, logdet = np.linalg.slogdet(I)
        if sign <= 0:
            I = I + np.eye(p) * 1e-8
            sign, logdet = np.linalg.slogdet(I)
        ll = np.sum(y * np.log(np.clip(pi, 1e-15, 1)) + (1 - y) * np.log(np.clip(1 - pi, 1e-15, 1)))
        ll_pen = ll + 0.5 * logdet
        I_inv = np.linalg.pinv(I)
        # Hat diagonal h_i = w_i * x_i^T I^-1 x_i
        h = np.sum((X @ I_inv) * X, axis=1) * w
        U_star = X.T @ (y - pi + h * (0.5 - pi))
        return float(ll_pen), U_star, I_inv

    ll_pen, U_star, I_inv = eval_ll_pen(beta)
    converged = False
    for _ in range(max_iter):
        if np.max(np.abs(U_star)) < tol:
            converged = True
            break
        step = I_inv @ U_star
        # Clip huge steps
        max_step = np.max(np.abs(step))
        if max_step > 5.0:
            step = step * (5.0 / max_step)
        # Step-halving line search on penalized log-likelihood
        scale = 1.0
        accepted = False
        while scale >= 1e-4:
            cand = beta + scale * step
            c_ll, c_U, c_inv = eval_ll_pen(cand)
            if math.isfinite(c_ll) and c_ll >= ll_pen - 1e-9:
                beta, ll_pen, U_star, I_inv = cand, c_ll, c_U, c_inv
                accepted = True
                break
            scale *= 0.5
        if not accepted:
            break
    if np.max(np.abs(U_star)) < 1e-5:
        converged = True
    return beta, I_inv, ll_pen, converged


def firth_logit(X: np.ndarray, y: np.ndarray, col_names: list[str]) -> dict:
    """Fit Firth penalized logit and return coefficient table with Wald CIs and PLRT p-values."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    beta, cov, ll_full, conv = _firth_fit(X, y)
    se = np.sqrt(np.clip(np.diag(cov), 0, None))
    rows = []
    for j, name in enumerate(col_names):
        if name == "intercept":
            p_plrt = math.nan
        else:
            # Penalized likelihood ratio test dropping column j
            keep = [k for k in range(X.shape[1]) if k != j]
            _, _, ll_red, _ = _firth_fit(X[:, keep], y)
            lr = max(0.0, 2.0 * (ll_full - ll_red))
            p_plrt = float(1.0 - stats.chi2.cdf(lr, 1))
        z = beta[j] / se[j] if se[j] > 0 else math.nan
        p_wald = float(2 * (1 - stats.norm.cdf(abs(z)))) if math.isfinite(z) else math.nan
        ci_lo = beta[j] - 1.96 * se[j]
        ci_hi = beta[j] + 1.96 * se[j]
        rows.append({
            "term": name,
            "coef": float(beta[j]),
            "se": float(se[j]),
            "odds_ratio": float(math.exp(np.clip(beta[j], -20, 20))),
            "or_ci_low": float(math.exp(np.clip(ci_lo, -20, 20))),
            "or_ci_high": float(math.exp(np.clip(ci_hi, -20, 20))),
            "z_wald": float(z),
            "p_wald": p_wald,
            "p_plrt": p_plrt,
        })
    return {"converged": conv, "ll_pen": ll_full, "n": len(y), "events": int(y.sum()), "params": rows}


def fmt_fr(val: float, dec: int = 2) -> str:
    if val is None or (isinstance(val, float) and math.isnan(val)):
        return "—"
    return f"{val:.{dec}f}".replace(".", ",")


def fmt_p(p: float) -> str:
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return "—"
    if p < 0.001:
        return "<0,001"
    return f"{p:.3f}".replace(".", ",")


def df_to_md(df: pd.DataFrame) -> str:
    if df.empty:
        return "*Tableau vide.*"
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(lines)
