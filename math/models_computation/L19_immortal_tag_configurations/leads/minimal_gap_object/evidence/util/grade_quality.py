#!/usr/bin/env python3
"""Are the reachability-grade witnesses degenerate?  Re-runs the q<=3,
Q in {1,2} cells and counts witnesses whose fitted GCF has NO zero-slope
(constant) rule, i.e. a genuine information-preserving compiler on the
reachable set.

Usage: python3 grade_quality.py [OUTPUT_JSON]
"""
import itertools, json, sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade_census as R


def fit(program, labels, Q, configs):
    """Return the fitted rules, or None if incompatible."""
    modulus = 6 * Q
    buckets = {}
    for state, x, y in configs:
        n = Q * (R.C + 2**x * 3**y) + labels[state]
        target, xx, yy = R.machine_step(program, state, x, y)
        out = Q * (R.C + 2**xx * 3**yy) + labels[target]
        seen = buckets.setdefault(n % modulus, {})
        if seen.setdefault(n, out) != out:
            return None
    rules = {}
    for r, seen in buckets.items():
        pts = sorted(seen.items())
        if len(pts) == 1:
            rules[r] = (Fraction(1), Fraction(pts[0][1] - pts[0][0]))
            continue
        (n0, o0), (n1, o1) = pts[0], pts[1]
        a = Fraction(o1 - o0, n1 - n0)
        b = Fraction(o0) - a * n0
        for n, out in pts[2:]:
            if Fraction(out) != a * n + b:
                return None
        rules[r] = (a, b)
    return rules


def run(out: Path) -> tuple[int, dict]:
    totals = {}
    best = None
    for q in (2, 3):
        descs = R.descriptors(q)
        for Q in (1, 2):
            radius = 6 * Q
            labels_grid = list(itertools.product(range(-radius, radius + 1), repeat=q - 1))
            strict = 0
            loose = 0
            for program in itertools.product(descs, repeat=q):
                blocks = R.bisimulation_blocks(program)
                if len(set(blocks)) <= Q:
                    continue
                configs, truncated = R.reachable(program)
                if truncated or len({s for s, _, _ in configs}) != q:
                    continue
                found_strict = None
                found_any = False
                for rest in labels_grid:
                    labels = (0,) + rest
                    rules = fit(program, labels, Q, configs)
                    if rules is None:
                        continue
                    found_any = True
                    if all(a != 0 for a, _ in rules.values()):
                        found_strict = (labels, rules)
                        break
                if found_any:
                    loose += 1
                if found_strict:
                    strict += 1
                    cand = (q, Q, len(configs), program, found_strict[0],
                            len(set(blocks)), found_strict[1])
                    if best is None or (cand[0], cand[1], cand[2]) < (best[0], best[1], best[2]):
                        best = cand
            totals[f"q{q}_Q{Q}"] = {"witnesses": loose, "nondegenerate": strict}
            print(f"  q={q} Q={Q} m={6*Q}: {loose} witnesses, {strict} with NO "
                  "constant (zero-slope) rule")
    print()
    if best:
        q, Q, size, program, labels, b, rules = best
        print(f"  smallest NON-DEGENERATE witness: q={q} Q={Q} m={6*Q} b(P)={b} "
              f"|R|={size}")
        print(f"    program = {list(program)}")
        print(f"    labels  = {list(labels)}")
        print(f"    rules   = { {r: (str(a), str(bb)) for r, (a, bb) in sorted(rules.items())} }")
    else:
        print("  NO non-degenerate witness on the declared grid: every "
              "reachability-restricted\n  compression found needs a constant "
              "rule on some residue class.")
    report = {"cells": totals, "smallest_nondegenerate": None if not best else {
        "q": best[0], "Q": best[1], "reachable_size": best[2],
        "program": [list(d) for d in best[3]], "labels": list(best[4]),
        "b_of_P": best[5],
        "rules": {str(r): [str(a), str(bb)] for r, (a, bb) in best[6].items()},
    }}
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return 0, report


def main() -> int:
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "grade_quality.json"
    )
    return run(out)[0]


if __name__ == "__main__":
    raise SystemExit(main())
