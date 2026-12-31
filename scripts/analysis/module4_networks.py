#!/usr/bin/env python3
"""Module 4 : Analyse de réseaux (networkx) — circulation inter-entreprises et incubateurs."""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict

import networkx as nx
import pandas as pd

from common import TABLES_DIR, build_merged, ensure_tables_dir, load_all, norm_text

# Light normalization of display variants for prior_key_employers network analysis only
EMP_CANON = {
    "ocp": "OCP", "ocp group": "OCP", "groupe ocp": "OCP", "office cherifien des phosphates": "OCP",
    "cdg": "CDG", "caisse de depot et de gestion": "CDG",
    "attijariwafa bank": "Attijariwafa Bank", "attijariwafa": "Attijariwafa Bank", "awb": "Attijariwafa Bank",
    "bcm": "BCM (ex-Attijariwafa)", "banque commerciale du maroc": "BCM (ex-Attijariwafa)",
    "wafabank": "Wafabank",
    "bcp": "BCP", "banque centrale populaire": "BCP", "groupe banque populaire": "BCP",
    "bmci": "BMCI", "bnp paribas": "BNP Paribas",
    "societe generale": "Société Générale", "sgmb": "Société Générale Maroc",
    "bank of africa": "Bank of Africa", "bmce bank": "Bank of Africa", "bmce": "Bank of Africa", "bank of africa ex bmce": "Bank of Africa",
    "credit du maroc": "Crédit du Maroc", "cdm": "Crédit du Maroc",
    "cih bank": "CIH Bank", "cih": "CIH Bank",
    "ona": "ONA", "sni": "SNI / Al Mada", "sni al mada": "SNI / Al Mada", "al mada": "SNI / Al Mada",
    "akwa group": "Akwa Group", "groupe akwa": "Akwa Group", "akwa": "Akwa Group",
    "royal air maroc": "Royal Air Maroc", "ram": "Royal Air Maroc",
    "one": "ONE (ex-ONEE)", "onep": "ONEP (ex-ONEE)", "onee": "ONEE",
    "odep": "ODEP (ex-Marsa Maroc)",
    "procter gamble": "Procter & Gamble", "p g": "Procter & Gamble",
    "pwc": "PwC", "pricewaterhousecoopers": "PwC",
    "ey": "EY", "ernst young": "EY",
    "deloitte": "Deloitte", "deloitte touche maroc": "Deloitte",
    "kpmg": "KPMG",
    "mckinsey": "McKinsey", "mckinsey company": "McKinsey",
    "bcg": "BCG", "boston consulting group": "BCG",
    "ministere des finances": "Ministère des Finances", "ministere de l economie et des finances": "Ministère des Finances",
    "ministere de l interieur": "Ministère de l'Intérieur",
    "ministere de l equipement": "Ministère de l'Équipement",
    "ministere du commerce et de l industrie": "Ministère du Commerce et de l'Industrie",
    "lafargeholcim": "LafargeHolcim", "holcim": "LafargeHolcim", "lafarge": "LafargeHolcim",
    "totalenergies": "TotalEnergies",
    "danone": "Danone",
    "unilever": "Unilever",
    "nestle": "Nestlé",
    "bmce capital": "BMCE Capital",
    "cfg group": "CFG Bank / Group", "cfg bank": "CFG Bank / Group",
    "maroc telecom": "Maroc Telecom", "iam": "Maroc Telecom",
    "adm": "ADM", "autoroutes du maroc": "ADM",
}


def canon_emp(raw: str) -> str:
    s = re.sub(r"\([^)]*\)?", "", raw).strip()
    n = norm_text(s)
    if n in EMP_CANON:
        return EMP_CANON[n]
    return s


def run() -> dict:
    ensure_tables_dir()
    companies, individuals, mandates, _ = load_all()
    comp_reg = dict(zip(companies["company_id"], companies["ownership_regime"]))
    comp_name = dict(zip(companies["company_id"], companies["company_name"]))

    # === GRAPH 1: Inter-company CEO circulation (2000-2026) ===
    ceo_m = mandates[mandates["role_type"] == "CEO"].copy()
    ceo_m = ceo_m.sort_values(["individual_id", "start_date", "end_date"])
    cos_by_ind = ceo_m.groupby("individual_id")["company_id"].apply(lambda s: sorted(set(s)))
    multi_inds = [iid for iid, cs in cos_by_ind.items() if len(cs) >= 2]

    G_proj = nx.Graph()
    G_dir = nx.DiGraph()
    trans_counter = Counter()

    for iid in multi_inds:
        sub = ceo_m[ceo_m["individual_id"] == iid].sort_values(["start_date", "end_date"])
        seen_seq = []
        for cid in sub["company_id"]:
            if not seen_seq or seen_seq[-1] != cid:
                seen_seq.append(cid)
            if not G_proj.has_node(cid):
                G_proj.add_node(cid, regime=comp_reg.get(cid, "unknown"), name=comp_name.get(cid, cid))
            if not G_dir.has_node(cid):
                G_dir.add_node(cid, regime=comp_reg.get(cid, "unknown"))
        # Undirected co-CEO projection
        uniq_cs = sorted(set(seen_seq))
        for i in range(len(uniq_cs)):
            for j in range(i + 1, len(uniq_cs)):
                u, v = uniq_cs[i], uniq_cs[j]
                if G_proj.has_edge(u, v):
                    G_proj[u][v]["weight"] += 1
                else:
                    G_proj.add_edge(u, v, weight=1)
        # Directed chronological transitions
        for i in range(len(seen_seq) - 1):
            u, v = seen_seq[i], seen_seq[i + 1]
            if u == v:
                continue
            if G_dir.has_edge(u, v):
                G_dir[u][v]["weight"] += 1
            else:
                G_dir.add_edge(u, v, weight=1)
            trans_counter[(comp_reg.get(u, "unknown"), comp_reg.get(v, "unknown"))] += 1

    # Centralities & communities on undirected projection
    deg_c = nx.degree_centrality(G_proj) if len(G_proj) > 1 else {}
    bet_c = nx.betweenness_centrality(G_proj) if len(G_proj) > 2 else {}
    comps_cc = sorted(nx.connected_components(G_proj), key=len, reverse=True)
    assort = nx.attribute_assortativity_coefficient(G_proj, "regime") if G_proj.number_of_edges() > 0 else math.nan

    comm_map = {}
    comm_rows = []
    if G_proj.number_of_edges() > 0:
        comms = list(nx.community.greedy_modularity_communities(G_proj, weight="weight"))
        mod_rd = nx.community.modularity(G_proj, comms, weight="weight")
        for idx, cset in enumerate(sorted(comms, key=len, reverse=True), start=1):
            regs = Counter(comp_reg.get(n, "unknown") for n in cset)
            for n in cset:
                comm_map[n] = idx
            comm_rows.append({
                "network": "revolving_door_ceo",
                "community_id": idx,
                "n_nodes": len(cset),
                "dominant_regime": regs.most_common(1)[0][0],
                "regime_mix": ";".join(f"{k}:{v}" for k, v in regs.most_common()),
                "sample_nodes": ";".join(sorted(cset)[:10]),
            })
    else:
        mod_rd = math.nan

    rd_rows = []
    for node in G_proj.nodes():
        rd_rows.append({
            "company_id": node,
            "company_name": comp_name.get(node, node),
            "ownership_regime": comp_reg.get(node, "unknown"),
            "degree": G_proj.degree(node),
            "weighted_degree": G_proj.degree(node, weight="weight"),
            "degree_centrality": round(deg_c.get(node, 0.0), 4),
            "betweenness": round(bet_c.get(node, 0.0), 4),
            "community_id": comm_map.get(node, 0),
        })
    df_rd = pd.DataFrame(rd_rows).sort_values(["weighted_degree", "betweenness"], ascending=False)
    df_rd.to_csv(TABLES_DIR / "m4_revolving_door_centralities.csv", index=False, encoding="utf-8")

    # Regime transition matrix
    regs_all = sorted({r for pair in trans_counter for r in pair})
    tm_rows = []
    for r_from in regs_all:
        row = {"from_regime": r_from}
        tot = sum(trans_counter[(r_from, r_to)] for r_to in regs_all)
        for r_to in regs_all:
            row[r_to] = trans_counter[(r_from, r_to)]
        row["total_out"] = tot
        row["same_regime_pct"] = round(100 * trans_counter[(r_from, r_from)] / tot, 1) if tot else 0.0
        tm_rows.append(row)
    df_tm = pd.DataFrame(tm_rows)
    df_tm.to_csv(TABLES_DIR / "m4_regime_transition_matrix.csv", index=False, encoding="utf-8")

    # === GRAPH 2: Bipartite incubator network (cleaned prior_key_employers) ===
    merged = build_merged(companies, individuals, mandates)
    # Associate each individual with their primary/current regime (or latest historical regime)
    ind_reg = {}
    for iid, grp in merged.groupby("individual_id"):
        cur = grp[grp["is_current_b"]]
        if len(cur):
            ind_reg[iid] = cur.iloc[0]["ownership_regime"]
        else:
            ind_reg[iid] = grp.sort_values(["end_date", "start_date"], ascending=False).iloc[0]["ownership_regime"]

    B = nx.Graph()
    emp_regs = defaultdict(Counter)
    emp_indivs = defaultdict(set)
    n_indivs_with_pke = 0

    for _, r in individuals.iterrows():
        raw = r["prior_key_employers"].strip()
        if not raw:
            continue
        iid = r["individual_id"]
        reg = ind_reg.get(iid, "unknown")
        toks = [canon_emp(t) for t in raw.split(";") if t.strip()]
        toks = [t for t in toks if len(t) >= 2]
        if not toks:
            continue
        n_indivs_with_pke += 1
        B.add_node(f"ind:{iid}", bipartite=0, regime=reg)
        for emp in set(toks):
            B.add_node(f"emp:{emp}", bipartite=1)
            B.add_edge(f"ind:{iid}", f"emp:{emp}")
            emp_regs[emp][reg] += 1
            emp_indivs[emp].add(iid)

    # Project onto incubators with degree >= 3
    top_emps = [e for e, s in emp_indivs.items() if len(s) >= 3]
    G_emp = nx.Graph()
    for e in top_emps:
        dom_r = emp_regs[e].most_common(1)[0][0]
        G_emp.add_node(e, count=len(emp_indivs[e]), dominant_regime=dom_r)
    for i in range(len(top_emps)):
        for j in range(i + 1, len(top_emps)):
            e1, e2 = top_emps[i], top_emps[j]
            shared = len(emp_indivs[e1] & emp_indivs[e2])
            if shared >= 1:
                G_emp.add_edge(e1, e2, weight=shared)

    emp_bet = nx.betweenness_centrality(G_emp) if len(G_emp) > 2 else {}
    emp_comm_map = {}
    if G_emp.number_of_edges() > 0:
        ecomms = list(nx.community.greedy_modularity_communities(G_emp, weight="weight"))
        mod_inc = nx.community.modularity(G_emp, ecomms, weight="weight")
        for idx, cset in enumerate(sorted(ecomms, key=len, reverse=True), start=1):
            rmix = Counter()
            for e in cset:
                emp_comm_map[e] = idx
                rmix.update(emp_regs[e])
            comm_rows.append({
                "network": "incubator_projection_deg3",
                "community_id": idx,
                "n_nodes": len(cset),
                "dominant_regime": rmix.most_common(1)[0][0],
                "regime_mix": ";".join(f"{k}:{v}" for k, v in rmix.most_common(5)),
                "sample_nodes": ";".join(sorted(cset, key=lambda x: -len(emp_indivs[x]))[:10]),
            })
    else:
        mod_inc = math.nan

    inc_rows = []
    for e in sorted(emp_indivs.keys(), key=lambda x: -len(emp_indivs[x])):
        cnt = len(emp_indivs[e])
        n_regs = len(emp_regs[e])
        # Shannon diversity of destination regimes
        probs = [v / cnt for v in emp_regs[e].values()]
        ent = abs(-sum(p * math.log(p) for p in probs if p > 0))
        if ent < 1e-12:
            ent = 0.0
        inc_rows.append({
            "incubator": e,
            "n_alumni": cnt,
            "n_regimes_reached": n_regs,
            "regime_entropy": round(ent, 3),
            "dominant_regime": emp_regs[e].most_common(1)[0][0],
            "regime_breakdown": ";".join(f"{k}:{v}" for k, v in emp_regs[e].most_common()),
            "proj_degree": G_emp.degree(e) if G_emp.has_node(e) else 0,
            "proj_betweenness": round(emp_bet.get(e, 0.0), 4),
            "community_id": emp_comm_map.get(e, 0),
        })
    df_inc = pd.DataFrame(inc_rows)
    df_inc.to_csv(TABLES_DIR / "m4_incubator_network.csv", index=False, encoding="utf-8")

    df_comms = pd.DataFrame(comm_rows)
    df_comms.to_csv(TABLES_DIR / "m4_communities.csv", index=False, encoding="utf-8")

    same_trans = sum(v for (a, b), v in trans_counter.items() if a == b)
    tot_trans = sum(trans_counter.values())
    return {
        "n_multi_ceos": len(multi_inds),
        "rd_nodes": G_proj.number_of_nodes(),
        "rd_edges": G_proj.number_of_edges(),
        "rd_components": len(comps_cc),
        "rd_giant_size": len(comps_cc[0]) if comps_cc else 0,
        "rd_assortativity": round(float(assort), 3) if math.isfinite(assort) else math.nan,
        "rd_modularity": round(float(mod_rd), 3) if math.isfinite(mod_rd) else math.nan,
        "same_regime_transitions_pct": round(100 * same_trans / tot_trans, 1) if tot_trans else math.nan,
        "total_transitions": tot_trans,
        "n_indivs_with_pke": n_indivs_with_pke,
        "n_distinct_incubators": len(emp_indivs),
        "inc_proj_nodes": G_emp.number_of_nodes(),
        "inc_proj_edges": G_emp.number_of_edges(),
        "inc_modularity": round(float(mod_inc), 3) if math.isfinite(mod_inc) else math.nan,
        "top_rd": df_rd.head(12),
        "transitions": df_tm,
        "top_incubators": df_inc.head(18),
        "communities": df_comms,
    }


if __name__ == "__main__":
    res = run()
    print(f"Module 4 OK: {res['n_multi_ceos']} multi-CEOs | RD giant={res['rd_giant_size']}/{res['rd_nodes']} | assort={res['rd_assortativity']} | mod={res['rd_modularity']} | inc_mod={res['inc_modularity']}")
    print(res["top_incubators"][["incubator", "n_alumni", "n_regimes_reached", "dominant_regime", "proj_betweenness", "community_id"]].head(12).to_string(index=False))
