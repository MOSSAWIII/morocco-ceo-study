#!/usr/bin/env python3
"""Lanceur autonome de la suite d'invariants multi-granularités (Task Packet 5F)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))

from test_data_invariants import run_all_checks  # noqa: E402


def main() -> int:
    dump_path = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--dump":
        dump_path = Path(sys.argv[2])

    res = run_all_checks()
    ack = res["ack_keys"]

    print("=== SUITE D'INVARIANTS MULTI-GRANULARITÉS (MOROCCO-CEO-STUDY) ===")
    for lvl in (1, 2, 3, 4, 5):
        items = res["by_level"][lvl]
        h = [f for f in items if f.severity == "HARD"]
        sa = [f for f in items if f.severity == "SOFT" and f.key() in ack]
        su = [f for f in items if f.severity == "SOFT" and f.key() not in ack]
        status = "PASS" if (not h and not su) else "FAIL"
        print(f"  Niveau {lvl} : {status:4s} | HARD={len(h):2d} | SOFT_ACK={len(sa):2d} | SOFT_UNACK={len(su):2d}")

    if res["exc_issues"]:
        print(f"\nPROBLÈMES REGISTRE EXCEPTIONS ({len(res['exc_issues'])}) :")
        for f in res["exc_issues"]:
            print(f"  [EXC]  {f.rule_id} ({f.entity_id}) : {f.message}")

    if res["hard_fails"]:
        print(f"\nHARD FAILS ({len(res['hard_fails'])}) :")
        for f in res["hard_fails"]:
            print(f"  [HARD] L{f.level} {f.rule_id} ({f.entity_id}) : {f.message}")

    if res["soft_unack"]:
        print(f"\nSOFT FLAGS NON ACQUITTÉS ({len(res['soft_unack'])}) :")
        for f in res["soft_unack"]:
            print(f"  [SOFT] L{f.level} {f.rule_id} ({f.entity_id}) : {f.message}")

    if dump_path is not None:
        payload = {
            "counts": {
                "hard_fails": len(res["hard_fails"]),
                "soft_ack": len(res["soft_ack"]),
                "soft_unack": len(res["soft_unack"]),
                "exc_issues": len(res["exc_issues"]),
            },
            "hard_fails": [f.__dict__ for f in res["hard_fails"]],
            "soft_ack": [f.__dict__ for f in res["soft_ack"]],
            "soft_unack": [f.__dict__ for f in res["soft_unack"]],
            "exc_issues": [f.__dict__ for f in res["exc_issues"]],
        }
        dump_path.parent.mkdir(parents=True, exist_ok=True)
        dump_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    ok = not res["hard_fails"] and not res["soft_unack"] and not res["exc_issues"]
    print(f"\nSTATUT INVARIANTS : {'OK (0 HARD, 0 SOFT non acquitté)' if ok else 'ECHEC'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
