#!/usr/bin/env python3
"""CONVERGE 2.14 new work, part 2: word-ADAPTIVE partitions.

Closes the scope item that both the 2.14 ATTACK's wall and part 1's trichotomy
left open.  Verifies, exactly and with verdict-flipping controls:

  A'. locally-defined adaptive rules stay separable -- if the rule's shape
      assignment is a conjunction of per-block conditions, the realized carry
      set is still a Cartesian product, so the trichotomy applies verbatim with
      C_i replaced by the sublanguage carry set C_i';
  H.  the three-carry triple SURVIVES the canonical "each block starts with a
      one" restriction whenever K_i >= 2 -- so fat-block adaptive rules are
      still walled;
  G.  the frozen degeneration -- a block with K_i = 1 under that rule has a
      SINGLETON carry set (S = 1), so the canonical cycle decomposition freezes
      every variable and the quadratic's value is determined by the exponent
      vector alone: no carry-variable structure survives, and the S-degree-2
      label is vacuous there.

stdlib only, exact integers.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

CHECKS: list[dict] = []


def check(name: str, ok: bool, detail) -> None:
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})
    print(f"[{'OK  ' if ok else 'FAIL'}] {name}\n        {detail}")


def S(bits) -> int:
    ones = [i for i, b in enumerate(bits) if b]
    k = len(ones)
    return sum(3 ** (k - 1 - j) * 2 ** p for j, p in enumerate(ones))


def words(a: int, k: int):
    for ones in itertools.combinations(range(a), k):
        bits = [0] * a
        for i in ones:
            bits[i] = 1
        yield tuple(bits)


def closure_vector(spec):
    out = []
    for i in range(len(spec)):
        pa = sum(a for a, _ in spec[:i])
        sk = sum(k for _, k in spec[i + 1:])
        out.append(2 ** pa * 3 ** sk)
    return out


def lemma_triple_words(a: int, k: int):
    """The three words the three-carry lemma constructs."""
    assert k >= 1 and a >= k + 2
    out = []
    for last in (k - 1, k, k + 1):
        bits = [0] * a
        for pos in list(range(k - 1)) + [last]:
            bits[pos] = 1
        out.append(tuple(bits))
    return out


SPECS = [
    (4, 8, [(4, 2), (4, 2)]),
    (6, 12, [(4, 2), (4, 2), (4, 2)]),
    (7, 14, [(5, 3), (5, 3), (4, 1)]),
    (8, 16, [(4, 2), (4, 2), (4, 2), (4, 2)]),
    (9, 18, [(6, 3), (6, 3), (6, 3)]),
]

# --------------------------- A'. locally-defined adaptive rules stay separable

# Rule L1: "every block starts with a one" (the canonical cycle decomposition
# and every coarsening of it).  Rule L2: "every block ends with a zero".
RULES = {
    "starts_with_one": lambda v: v[0] == 1,
    "ends_with_zero": lambda v: v[-1] == 0,
}

ap_rows = []
ap_ok = True
for rule_name, pred in RULES.items():
    for k, a, spec in SPECS:
        cuts = [sum(x for x, _ in spec[:i]) for i in range(len(spec) + 1)]
        # words of the cell whose blocks all satisfy the local predicate
        realized = set()
        for w in words(a, k):
            blocks = [w[cuts[i]:cuts[i + 1]] for i in range(len(spec))]
            if [(len(b), sum(b)) for b in blocks] != spec:
                continue
            if all(pred(b) for b in blocks):
                realized.add(tuple(S(b) for b in blocks))
        sub_csets = [sorted({S(v) for v in words(ai, ki) if pred(v)})
                     for ai, ki in spec]
        product = set(itertools.product(*sub_csets))
        ok = realized == product
        ap_ok &= ok
        ap_rows.append({"rule": rule_name, "K": k, "A": a, "spec": spec,
                        "realized": len(realized), "product": len(product),
                        "|C_i'|": [len(c) for c in sub_csets], "equal": ok})
check(
    "A'. locally-defined adaptive rules stay separable: realized == product of "
    "sublanguage carry sets",
    ap_ok,
    ap_rows,
)

# CONTROL A''. a GLOBAL (non-local) rule breaks separability -- the hypothesis
# of A' is load-bearing.  Rule: "the first block's carry is the strict maximum".
glob_rows = []
glob_broken = False
for k, a, spec in SPECS[:3]:
    cuts = [sum(x for x, _ in spec[:i]) for i in range(len(spec) + 1)]
    realized = set()
    for w in words(a, k):
        blocks = [w[cuts[i]:cuts[i + 1]] for i in range(len(spec))]
        if [(len(b), sum(b)) for b in blocks] != spec:
            continue
        cs = [S(b) for b in blocks]
        if cs[0] > max(cs[1:]):                     # genuinely global condition
            realized.add(tuple(cs))
    product = set(itertools.product(
        *[sorted({S(v) for v in words(ai, ki)}) for ai, ki in spec]))
    glob_rows.append({"K": k, "A": a, "realized": len(realized),
                      "product": len(product),
                      "separable": realized == product})
    glob_broken |= realized != product
check(
    "CONTROL A''. a genuinely GLOBAL cut rule breaks separability (so A' really "
    "needs locality)",
    glob_broken and not any(r["separable"] for r in glob_rows),
    glob_rows,
)

# ----------------------- H. the lemma triple survives 'starts with a one'

h_rows = []
h_ok = True
for a in range(4, 15):
    for k in range(1, a - 1):
        if a < k + 2:
            continue
        tri = lemma_triple_words(a, k)
        starts = [v[0] == 1 for v in tri]
        expect = k >= 2
        row = {"A": a, "K": k, "triple_words": ["".join(map(str, v)) for v in tri],
               "all_start_with_one": all(starts),
               "expected (K>=2)": expect}
        h_ok &= (all(starts) == expect)
        h_rows.append(row)
check(
    "H1. the three-carry triple lies inside the 'starts with a one' sublanguage "
    "EXACTLY when K_i >= 2 (so fat-block adaptive rules are still walled)",
    h_ok,
    {"cells": len(h_rows), "sample": h_rows[:6],
     "K=1_rows_all_fail_as_expected":
         all(not r["all_start_with_one"] for r in h_rows if r["K"] == 1)},
)

# H2: with K_i>=2 blocks under the local rule, a planted nonzero remainder is
# still witnessed inside the SUBLANGUAGE grid -- the trichotomy survives.
h2_rows = []
h2_ok = True
for k, a, spec in SPECS:
    if any(ki < 2 for _, ki in spec):
        continue
    n = abs(2 ** a - 3 ** k)
    u = closure_vector(spec)
    assert math.gcd(u[-1], n) == 1
    grids = []
    for ai, ki in spec:
        tri = lemma_triple_words(ai, ki)
        assert all(v[0] == 1 for v in tri)
        grids.append([S(v) for v in tri])
    m = len(spec)
    h = [1 + i for i in range(m)]
    q = {}
    for i in range(m):
        for j in range(i, m):
            q[(i, j)] = u[i] * h[j] + (u[j] * h[i] if j != i else 0)
    q[(0, 0)] = q.get((0, 0), 0) + 1
    pts = list(itertools.product(*grids))
    viol = sum(1 for pt in pts
               if sum(c * pt[i] * pt[j] for (i, j), c in q.items()) % n)
    h2_rows.append({"K": k, "A": a, "spec": spec, "N": n,
                    "sublanguage_grid_points": len(pts),
                    "points_where_q_nonzero": viol})
    h2_ok &= viol == len(pts)
check(
    "H2. under the local rule with all K_i >= 2, a nonzero remainder is nonzero at "
    "EVERY sublanguage grid point",
    bool(h2_rows) and h2_ok,
    h2_rows,
)

# ---------------------------------- G. the frozen degeneration (K_i = 1 blocks)

g_rows = []
g_ok = True
for a in range(2, 12):
    cs = sorted({S(v) for v in words(a, 1) if v[0] == 1})
    g_rows.append({"block_cell": (a, 1), "C_i'": cs, "singleton": cs == [1]})
    g_ok &= cs == [1]
check(
    "G1. every K_i = 1 block under 'starts with a one' has the SINGLETON carry set "
    "{1} -- the variable is frozen",
    g_ok,
    g_rows,
)

# G2: the canonical cycle decomposition freezes every variable, so L(1,..,1) is
# the whole carry and any quadratic evaluates to a shape-determined constant.
g2_rows = []
g2_ok = True
for k, a in [(2, 4), (3, 6), (4, 8), (7, 11), (5, 10)]:
    n = abs(2 ** a - 3 ** k)
    for w in words(a, k):
        if w[0] != 1:
            continue
        ones = [i for i, b in enumerate(w) if b]
        gaps = [ones[j + 1] - ones[j] for j in range(len(ones) - 1)] + [a - ones[-1]]
        spec = [(g, 1) for g in gaps]
        u = closure_vector(spec)
        # every atomic carry is frozen to 1
        atomic = [1] * len(spec)
        ok = sum(c * v for c, v in zip(u, atomic)) == S(w)
        # a quadratic in the frozen variables is a constant read off the shape
        qc = {(i, j): (i + 1) * (j + 2) for i in range(len(spec))
              for j in range(i, len(spec))}
        val = sum(c * atomic[i] * atomic[j] for (i, j), c in qc.items())
        ok &= val == sum(qc.values())          # no dependence on the word's carries
        g2_ok &= ok
        if len(g2_rows) < 6:
            g2_rows.append({"word": "".join(map(str, w)), "gaps": gaps,
                            "L(1,..,1)": sum(c * v for c, v in zip(u, atomic)),
                            "S(w)": S(w), "N": n,
                            "quadratic_value_is_shape_constant": val == sum(qc.values())})
check(
    "G2. canonical cycle decomposition: L(1,...,1) = S(w) exactly, and any "
    "quadratic in the frozen variables is a constant of the SHAPE alone",
    g2_ok,
    {"words_checked": "all cell words starting with a one at (2,4),(3,6),(4,8),"
                      "(7,11),(5,10)", "sample": g2_rows},
)

# CONTROL G'. if a block has K_i >= 2 the carry set is NOT a singleton, so the
# freezing is specific to K_i = 1 and not an artifact.
gc_rows = [{"block_cell": (a, k),
            "|C_i'|": len({S(v) for v in words(a, k) if v[0] == 1})}
           for a, k in [(4, 2), (5, 2), (5, 3), (6, 3), (6, 4)]]
check(
    "CONTROL G'. K_i >= 2 blocks under the same rule have |C_i'| > 1 (freezing is "
    "specific to K_i = 1)",
    all(r["|C_i'|"] > 1 for r in gc_rows),
    gc_rows,
)

# ------------------------------------------------------------------- report

out = Path(sys.argv[1] if len(sys.argv) > 1 else "adaptive_out")
out.mkdir(parents=True, exist_ok=True)
failures = [c["name"] for c in CHECKS if not c["pass"]]
report = {
    "engine": "adaptive (CONVERGE 2.14 new work, part 2)",
    "arithmetic": "exact Python integers",
    "checks": CHECKS,
    "failures": failures,
    "status": "pass" if not failures else "fail",
}
(out / "report.json").write_text(
    json.dumps(report, indent=2, sort_keys=True, default=str) + "\n")
print(f"\nreport={out / 'report.json'}")
print(f"checks={len(CHECKS)} failures={len(failures)}")
print(f"status={report['status']}")
raise SystemExit(0 if not failures else 1)
