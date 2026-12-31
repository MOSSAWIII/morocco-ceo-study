#!/usr/bin/env python3
"""Module 4 : Analyse de réseaux (networkx) — circulation inter-entreprises et incubateurs."""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict

import networkx as nx
import pandas as pd

from common import TABLES_DIR, build_merged, ensure_tables_dir, load_all, norm_text

def canon_emp(raw: str) -> str:
    # Employers are canonized directly in data/individuals.csv (Task Packet 5C / D-36).
    # Preserve distinct subsidiaries & historical entities without stripping parentheses.
    return re.sub(r"\s+", " ", raw).strip()


# Deterministic parent-group consolidation map for supplementary view m4_incubators_consolidated.csv (D-40).
# Entity-level table m4_incubator_network.csv remains strictly ungrouped.
INCUBATOR_GROUP_MAP: dict[str, str] = {
    "CDG": "CDG (groupe)", "CDG Capital": "CDG (groupe)", "CDG Développement": "CDG (groupe)",
    "CDG Capital Gestion": "CDG (groupe)", "Fondation CDG": "CDG (groupe)",
    "AUDA": "CDG (groupe)", "MEDZ": "CDG (groupe)", "CGI": "CDG (groupe)", "Fipar-Holding": "CDG (groupe)",
    "BNP Paribas": "BNP Paribas / BMCI (groupe)", "BNP Paribas CIB": "BNP Paribas / BMCI (groupe)",
    "BNP Paribas Suisse": "BNP Paribas / BMCI (groupe)", "BNP Paribas Personal Finance": "BNP Paribas / BMCI (groupe)",
    "BNP Paribas El Djazaïr": "BNP Paribas / BMCI (groupe)", "Exane BNP Paribas": "BNP Paribas / BMCI (groupe)",
    "TEB (BNP Paribas Turquie)": "BNP Paribas / BMCI (groupe)", "Banque Cortal (BNP Paribas)": "BNP Paribas / BMCI (groupe)",
    "BMCI": "BNP Paribas / BMCI (groupe)", "BMCI Salaf": "BNP Paribas / BMCI (groupe)",
    "Attijariwafa Bank": "Attijariwafa / Wafa (groupe)", "Wafasalaf": "Attijariwafa / Wafa (groupe)",
    "Wafa Assurance": "Attijariwafa / Wafa (groupe)", "Wafa Immobilier": "Attijariwafa / Wafa (groupe)",
    "Wafa IMA Assistance": "Attijariwafa / Wafa (groupe)", "Wafa Bourse": "Attijariwafa / Wafa (groupe)",
    "Wafa Foncière": "Attijariwafa / Wafa (groupe)", "Attijariwafa Bank Egypt": "Attijariwafa / Wafa (groupe)",
    "Attijari Bank Tunisie": "Attijariwafa / Wafa (groupe)", "CBAO (Attijariwafa bank Sénégal)": "Attijariwafa / Wafa (groupe)",
    "Attijariwafa bank Europe (Paris)": "Attijariwafa / Wafa (groupe)",
    "ONA": "ONA / SNI / Al Mada (groupe)", "SNI / Al Mada": "ONA / SNI / Al Mada (groupe)",
    "Al Mada (Onapar)": "ONA / SNI / Al Mada (groupe)",
    "Société Générale": "Société Générale (groupe)", "Société Générale Maroc": "Société Générale (groupe)",
    "Société Générale CIB": "Société Générale (groupe)", "Société Générale Assurances": "Société Générale (groupe)",
    "Bank of Africa": "Bank of Africa / BMCE (groupe)", "BMCE Capital": "Bank of Africa / BMCE (groupe)",
    "OCP": "OCP (groupe)", "OCP Green Energy": "OCP (groupe)",
    "BCP": "BCP (groupe)", "Upline Courtage (groupe BCP)": "BCP (groupe)", "BP Shore (Groupe BCP)": "BCP (groupe)",
    "Saham Group": "Saham (groupe)", "Saham Assurance": "Saham (groupe)",
    "Saham Finances": "Saham (groupe)", "Saham Assistance": "Saham (groupe)",
    "LafargeHolcim": "LafargeHolcim (groupe)", "Lafarge Maroc": "LafargeHolcim (groupe)",
    "Lafarge Turquie": "LafargeHolcim (groupe)", "LafargeHolcim Grèce": "LafargeHolcim (groupe)",
    "LafargeHolcim Russia": "LafargeHolcim (groupe)", "Holcim Outre-Mer": "LafargeHolcim (groupe)",
    "Holcim Liban": "LafargeHolcim (groupe)", "Holcim Azerbaïdjan": "LafargeHolcim (groupe)",
    "TotalEnergies": "TotalEnergies (groupe)", "TotalEnergies Tunisie": "TotalEnergies (groupe)",
    "TotalEnergies Afrique (HSE Paris)": "TotalEnergies (groupe)",
    "Total Marketing & Services (Europe de l'Est)": "TotalEnergies (groupe)",
    "Air Total International": "TotalEnergies (groupe)", "Total Eren": "TotalEnergies (groupe)",
    "Groupe Castel": "Groupe Castel", "Sodibo (Groupe Castel, Burkina Faso)": "Groupe Castel",
    "Brasseries du Burkina (Groupe Castel)": "Groupe Castel",
    "CUCA S.A. (Groupe Castel, Angola)": "Groupe Castel", "SOBEBRA (Groupe Castel, Bénin)": "Groupe Castel",
    "Veolia": "Veolia (groupe)", "Veolia Maroc": "Veolia (groupe)", "Veolia Transport": "Veolia (groupe)",
    "Veolia México": "Veolia (groupe)", "Veolia Water Middle East": "Veolia (groupe)",
    "Redal": "Veolia (groupe)", "Amendis": "Veolia (groupe)",
    "ONE": "ONEE / ONE / ONEP", "ONEP": "ONEE / ONE / ONEP", "ONEE": "ONEE / ONE / ONEP",
    "AXA": "AXA (groupe)", "AXA Assurance Maroc": "AXA (groupe)",
    "AXA Global Direct": "AXA (groupe)", "AXA Direct Korea": "AXA (groupe)", "AXA XL Asia": "AXA (groupe)",
    "Sanam Holding": "Sanam (groupe)", "Sanam Agro": "Sanam (groupe)", "Logicold (Sanam Holding)": "Sanam (groupe)",
    "Unilever": "Unilever (groupe)", "Unilever Maghreb": "Unilever (groupe)", "Unilever Tunisie": "Unilever (groupe)",
    "Renault": "Renault (groupe)", "Renault Espagne": "Renault (groupe)",
    "Renault Tanger Exploitation": "Renault (groupe)", "Renault Trucks": "Renault (groupe)",
    "PSA": "PSA / Peugeot (groupe)", "PSA Maghreb": "PSA / Peugeot (groupe)",
    "Peugeot Algérie": "PSA / Peugeot (groupe)", "Stafim (Peugeot Tunisie)": "PSA / Peugeot (groupe)",
    "CFG Bank": "CFG Bank (groupe)", "CFG Capital": "CFG Bank (groupe)",
    "CFG Finance": "CFG Bank (groupe)", "CFG Gestion": "CFG Bank (groupe)",
    "Ministère de l'Équipement": "Ministère de l'Équipement et des Transports (consolidé)",
    "Ministère de l'Équipement et du Transport": "Ministère de l'Équipement et des Transports (consolidé)",
    "Ministère des Transports": "Ministère de l'Équipement et des Transports (consolidé)",
    "Ministère de l'Équipement et de l'Eau": "Ministère de l'Équipement et des Transports (consolidé)",
}


def map_incubator_group(emp: str) -> str:
    if emp in INCUBATOR_GROUP_MAP:
        return INCUBATOR_GROUP_MAP[emp]
    if "Danone" in emp or emp == "Centrale Laitière":
        return "Danone (groupe)"
    return emp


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

    # === GRAPH 2B: Consolidated parent-group incubator view (m4_incubators_consolidated.csv) ===
    grp_indivs: dict[str, set[str]] = defaultdict(set)
    grp_regs: dict[str, Counter] = defaultdict(Counter)
    grp_subs: dict[str, set[str]] = defaultdict(set)
    for emp, iids in emp_indivs.items():
        gname = map_incubator_group(emp)
        grp_subs[gname].add(emp)
        grp_indivs[gname].update(iids)
    # Recompute regime counts over deduplicated individual sets per group
    for gname, iids in grp_indivs.items():
        for iid in iids:
            grp_regs[gname][ind_reg.get(iid, "unknown")] += 1

    top_grps = [g for g, s in grp_indivs.items() if len(s) >= 3]
    G_grp = nx.Graph()
    for g in top_grps:
        G_grp.add_node(g, count=len(grp_indivs[g]), dominant_regime=grp_regs[g].most_common(1)[0][0])
    for i in range(len(top_grps)):
        for j in range(i + 1, len(top_grps)):
            g1, g2 = top_grps[i], top_grps[j]
            shared = len(grp_indivs[g1] & grp_indivs[g2])
            if shared >= 1:
                G_grp.add_edge(g1, g2, weight=shared)

    grp_bet = nx.betweenness_centrality(G_grp) if len(G_grp) > 2 else {}
    grp_comm_map: dict[str, int] = {}
    if G_grp.number_of_edges() > 0:
        gcomms = list(nx.community.greedy_modularity_communities(G_grp, weight="weight"))
        mod_inc_cons = nx.community.modularity(G_grp, gcomms, weight="weight")
        for idx, cset in enumerate(sorted(gcomms, key=len, reverse=True), start=1):
            rmix = Counter()
            for g in cset:
                grp_comm_map[g] = idx
                rmix.update(grp_regs[g])
            comm_rows.append({
                "network": "incubator_consolidated_deg3",
                "community_id": idx,
                "n_nodes": len(cset),
                "dominant_regime": rmix.most_common(1)[0][0],
                "regime_mix": ";".join(f"{k}:{v}" for k, v in rmix.most_common(5)),
                "sample_nodes": ";".join(sorted(cset, key=lambda x: -len(grp_indivs[x]))[:10]),
            })
    else:
        mod_inc_cons = math.nan

    inc_cons_rows = []
    for g in sorted(grp_indivs.keys(), key=lambda x: -len(grp_indivs[x])):
        cnt = len(grp_indivs[g])
        probs = [v / cnt for v in grp_regs[g].values()]
        ent = abs(-sum(p * math.log(p) for p in probs if p > 0))
        if ent < 1e-12:
            ent = 0.0
        subs_sorted = sorted(grp_subs[g])
        inc_cons_rows.append({
            "incubator_group": g,
            "n_alumni": cnt,
            "n_regimes_reached": len(grp_regs[g]),
            "regime_entropy": round(ent, 3),
            "dominant_regime": grp_regs[g].most_common(1)[0][0],
            "regime_breakdown": ";".join(f"{k}:{v}" for k, v in grp_regs[g].most_common()),
            "proj_degree": G_grp.degree(g) if G_grp.has_node(g) else 0,
            "proj_betweenness": round(grp_bet.get(g, 0.0), 4),
            "community_id": grp_comm_map.get(g, 0),
            "n_sub_entities": len(subs_sorted),
            "sub_entities": ";".join(subs_sorted),
        })
    df_inc_cons = pd.DataFrame(inc_cons_rows)
    df_inc_cons.to_csv(TABLES_DIR / "m4_incubators_consolidated.csv", index=False, encoding="utf-8")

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
        "n_distinct_groups": len(grp_indivs),
        "inc_proj_nodes": G_emp.number_of_nodes(),
        "inc_proj_edges": G_emp.number_of_edges(),
        "inc_modularity": round(float(mod_inc), 3) if math.isfinite(mod_inc) else math.nan,
        "inc_cons_nodes": G_grp.number_of_nodes(),
        "inc_cons_edges": G_grp.number_of_edges(),
        "inc_cons_modularity": round(float(mod_inc_cons), 3) if math.isfinite(mod_inc_cons) else math.nan,
        "top_rd": df_rd.head(12),
        "transitions": df_tm,
        "top_incubators": df_inc.head(18),
        "top_incubators_consolidated": df_inc_cons.head(18),
        "communities": df_comms,
    }


if __name__ == "__main__":
    res = run()
    print(f"Module 4 OK: {res['n_multi_ceos']} multi-CEOs | RD giant={res['rd_giant_size']}/{res['rd_nodes']} | assort={res['rd_assortativity']} | mod={res['rd_modularity']} | inc_mod={res['inc_modularity']}")
    print(res["top_incubators"][["incubator", "n_alumni", "n_regimes_reached", "dominant_regime", "proj_betweenness", "community_id"]].head(12).to_string(index=False))
