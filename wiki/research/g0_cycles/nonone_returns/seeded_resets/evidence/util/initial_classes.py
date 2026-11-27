"""Classify every first crossing with v2(U_new)>=new debt, d>=9.

The lower d range is kept separately. No general internal-reset
classification follows. All eight parameter/phase classes are tested
by source-consistent exact arithmetic and left-cylinder covers.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from cylinders import H, cover
from exact_checks import U
from graphs import component
from outputs import output_path
from seed_ledger import valuation
from util.order_grammar import edges

CLASSES = [
    (1, 1, 8, (1, 2)),
    (1, 4, 6, (1, 2)),
    (1, 2, 7, (0, 3)),
    (2, 7, 12, (1, 2)),
    (0, 7, 7, (1, 2)),
    (3, 1, 4, (1, 2)),
    (3, 4, 10, (1, 2)),
    (3, 2, 11, (0, 3)),
]


def main():
    classified = {}
    small = set()
    for d in range(3, 17):
        for L in range(1, (2**d - 2) // 3 + 1, 2):
            for p in range(4):
                for q in range(4):
                    s = (d, L, p, q)
                    for t, a, b in edges(s):
                        if t[1] >= 0 or valuation(U(t), 2) < t[0]:
                            continue
                        if d < 9:
                            small.add(t)
                            continue
                        e, LL, pp, qq = t
                        num = 17 * -LL - H[qq]
                        if num % 2**e:
                            raise RuntimeError("C not integral")
                        C = num // 2**e
                        match = [
                            z
                            for z in CLASSES
                            if z[0] == qq
                            and z[1] == C
                            and (e % 8 == z[2] % 8)
                            and (pp in z[3])
                        ]
                        if len(match) != 1:
                            raise RuntimeError(("missing family", s, t, a, b, C))
                        key = (qq, C, pp)
                        classified[key] = classified.get(key, 0) + 1
    small_checks = []
    for s in sorted(small):
        g = component(s, reverse=False, inside=False)
        if any(t[0] <= 0 or -t[1] >= 4 ** t[0] for t in g):
            raise RuntimeError(("small debt counterexample", s))
        small_checks.append({"root": s, "states": len(g)})
    rows = []
    for q, C, base, ps in CLASSES:
        family = []
        for r in range(100):
            e = base + 8 * r
            if (C * 2**e + H[q]) % 17:
                raise RuntimeError("nonintegral family")
            for p in ps:
                family.append(cover(e, C, p, max_depth=30, q0=q))
        rows.extend(family)
        print(
            json.dumps(
                {
                    "q": q,
                    "C": C,
                    "base": base,
                    "cases": len(family),
                    "complete": sum(z["complete"] for z in family),
                    "max_left_rows": max(z["max_left_rows"] for z in family),
                    "max_nodes": max(z["nodes"] for z in family),
                    "incomplete": [z for z in family if not z["complete"]],
                }
            ),
            flush=True,
        )
    if len(small) != 14 or sum(z["complete"] for z in rows) != 1599:
        raise RuntimeError("initial-class coverage changed")
    unresolved = [z for z in rows if not z["complete"]]
    if [(z["e"], z["C"], z["p"], z["q"]) for z in unresolved] != [(6, 4, 1, 1)]:
        raise RuntimeError("unexpected unresolved cylinder")
    out = {
        "classes": CLASSES,
        "classified": [
            {"q": k[0], "C": k[1], "p": k[2], "edges": v}
            for k, v in sorted(classified.items())
        ],
        "small": small_checks,
        "rows": rows,
    }
    output_path("initial_classes.json").write_text(json.dumps(out, indent=2) + "\n")
    print("small roots", len(small), "all complete", flush=True)


if __name__ == "__main__":
    main()
