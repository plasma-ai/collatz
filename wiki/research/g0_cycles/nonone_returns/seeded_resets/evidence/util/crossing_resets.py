"""First crossing rows with v2(U_new)>=new debt: exact finite test."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from exact_checks import U
from graphs import component, longest
from outputs import output_path
from seed_ledger import valuation
from util.order_grammar import edges


def catalogue():
    found = {}
    for d in range(3, 17):
        for L in range(1, (2**d - 2) // 3 + 1, 2):
            for p in range(4):
                for q in range(4):
                    s = (d, L, p, q)
                    for t, a, b in edges(s):
                        if q not in (0, 1) or b != 2:
                            continue
                        if t[1] >= 0 or valuation(U(t), 2) < t[0]:
                            continue
                        Cnumer = 17 * -t[1] - 103
                        if t[3] != 3 or Cnumer % 2 ** t[0]:
                            raise RuntimeError(
                                ("unclassified high reset", s, t, a, b, U(t))
                            )
                        C = Cnumer // 2 ** t[0]
                        if C not in (1, 2, 4):
                            raise RuntimeError(("new C", s, t, C))
                        found[C, t[2]] = found.get((C, t[2]), 0) + 1
    return [
        {"C": k[0], "left_phase": k[1], "edges": v} for k, v in sorted(found.items())
    ]


def test(C, e, p):
    N = C * 2**e + 103
    if N % 17:
        raise RuntimeError("nonintegral root")
    s = (e, -N // 17, p, 3)
    g = component(s, reverse=False, inside=False)
    es = [
        (v, t, a, b)
        for v, tt in g.items()
        for t, a, b in tt
        if t[0] <= 0 or -t[1] >= 4 ** t[0]
    ]
    if es:
        raise RuntimeError(("cone exit", es))
    try:
        length, _path = longest(g, s)
        depth = {"all_path_bound": length}
    except ValueError as ex:
        depth = {"cycle": ex.args}
    row = dict(
        C=C, e=e, p=p, states=len(g), exits=es, min_debt=min(t[0] for t in g), **depth
    )
    print(json.dumps(row), flush=True)
    return row


def main():
    cat = catalogue()
    print(json.dumps(cat), flush=True)
    rows = []
    for C, base, phases in [(1, 4, (1, 2)), (4, 10, (1, 2)), (2, 11, (0, 3))]:
        for r in range(4):
            for p in phases:
                rows.append(test(C, base + 8 * r, p))
    output_path("crossing_resets.json").write_text(
        json.dumps({"catalogue": cat, "rows": rows}, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
