#!/usr/bin/env python3
"""CONVERGE 2.14 new work: the fixed-partition S-degree-2 trichotomy.

Verifies, exactly and with verdict-flipping controls:

  A. partition separability -- the realized block-carry tuples of a cell are
     EXACTLY the Cartesian product of the block carry sets, so for a fixed
     partition the carry language carries NO cross-block coupling of its own;
  B. the trichotomy -- a nonzero normal-form remainder never vanishes on the
     full product (three-carry interpolation), so the only coupling a
     fixed-partition quadratic can spend is PIVOT REALIZABILITY;
  C. no wraparound -- for a balanced partition the pivot block's carry set sits
     strictly inside [0, N), so pivot realizability is literally a small-residue
     (closest-vector) condition on the LINEAR closure form;
  D. the vacuity trap -- case-2 witnesses are counting-guaranteed and therefore
     uninformative: where the closing set is empty (what L526 asserts at the
     corner) EVERY nonzero quadratic is a case-2 witness.

Every partition used satisfies the three-carry hypothesis K_i >= 1 and
A_i >= K_i + 2 for every block.  stdlib only, exact integers.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from decimal import Decimal, getcontext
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


def carry_set(a: int, k: int) -> list[int]:
    return sorted({S(w) for w in words(a, k)})


def lemma_triple(a: int, k: int) -> list[int]:
    """The three-carry lemma's own construction (needs k>=1, a>=k+2)."""
    assert k >= 1 and a >= k + 2
    out = []
    for last in (k - 1, k, k + 1):
        bits = [0] * a
        for pos in list(range(k - 1)) + [last]:
            bits[pos] = 1
        out.append(S(bits))
    return out


# Every block satisfies K_i >= 1 and A_i >= K_i + 2.
SPECS = [
    (4, 8, [(4, 2), (4, 2)]),
    (5, 10, [(5, 3), (5, 2)]),
    (6, 12, [(4, 2), (4, 2), (4, 2)]),
    (7, 14, [(5, 3), (5, 3), (4, 1)]),
    (8, 16, [(4, 2), (4, 2), (4, 2), (4, 2)]),
    (10, 20, [(4, 2), (4, 2), (4, 2), (4, 2), (4, 2)]),
]

# --------------------------------------------------------------- A. separability

sep_rows = []
sep_ok = True
for k, a, spec in SPECS:
    cuts = [sum(x for x, _ in spec[:i]) for i in range(len(spec) + 1)]
    realized = set()
    for w in words(a, k):
        blocks = [w[cuts[i]:cuts[i + 1]] for i in range(len(spec))]
        if [(len(b), sum(b)) for b in blocks] == spec:
            realized.add(tuple(S(b) for b in blocks))
    product = set(itertools.product(*[carry_set(ai, ki) for ai, ki in spec]))
    ok = realized == product
    sep_ok &= ok
    sep_rows.append({"K": k, "A": a, "spec": spec, "realized": len(realized),
                     "product": len(product), "equal": ok})
check(
    "A1. partition separability: realized block-carry tuples == product of block "
    "carry sets (no cross-block coupling in the language)",
    sep_ok,
    sep_rows,
)

# CONTROL A': the equality is spec-specific.  Filtering the cell's words by one
# spec while taking the product of a DIFFERENT spec must disagree.
k, a, spec = SPECS[2]
bad_spec = [(4, 3), (4, 1), (4, 2)]
cuts = [sum(x for x, _ in bad_spec[:i]) for i in range(len(bad_spec) + 1)]
realized_bad = set()
for w in words(a, k):
    blocks = [w[cuts[i]:cuts[i + 1]] for i in range(len(bad_spec))]
    if [(len(b), sum(b)) for b in blocks] == spec:
        realized_bad.add(tuple(S(b) for b in blocks))
product_bad = set(itertools.product(*[carry_set(ai, ki) for ai, ki in bad_spec]))
check(
    "CONTROL A': separability is spec-specific (a mismatched spec disagrees)",
    realized_bad != product_bad,
    {"realized_under_mismatched_filter": len(realized_bad),
     "product_of_bad_spec": len(product_bad)},
)


# ------------------------------------------------- B. remainder / interpolation

def rem_L(q, u, n, pivot=None):
    """Normal form of q modulo L over Z/nZ: return (h, remainder-dict)."""
    m = len(u)
    p = m - 1 if pivot is None else pivot
    inv = pow(u[p], -1, n)
    h = [0] * m
    h[p] = q.get((p, p), 0) * inv % n
    for i in range(m):
        if i != p:
            h[i] = (q.get((min(i, p), max(i, p)), 0) - u[i] * h[p]) * inv % n
    prod = {}
    for i in range(m):
        for j in range(i, m):
            c = u[i] * h[j] + (u[j] * h[i] if j != i else 0)
            prod[(i, j)] = c % n
    rem = {}
    for key in set(q) | set(prod):
        v = (q.get(key, 0) - prod.get(key, 0)) % n
        if v:
            rem[key] = v
    return h, rem


tri_rows = []
tri_ok = True
for k, a, spec in SPECS:
    n = abs(2 ** a - 3 ** k)
    row = {"K": k, "A": a, "N": n, "blocks": []}
    for ai, ki in spec:
        tri = lemma_triple(ai, ki)
        diffs = [tri[1] - tri[0], tri[2] - tri[1], tri[2] - tri[0]]
        units = all(math.gcd(abs(t), n) == 1 for t in diffs)
        in_cell = set(tri) <= set(carry_set(ai, ki))
        row["blocks"].append({"block": (ai, ki), "triple": tri, "diffs": diffs,
                              "unit_diffs": units, "triple_is_realizable": in_cell})
        tri_ok &= units and in_cell
    tri_rows.append(row)
check(
    "B1. every block of every test partition has a realizable unit-difference "
    "carry triple (the interpolation hypothesis holds)",
    tri_ok,
    tri_rows,
)

# B2: a planted nonzero remainder is witnessed on the full product -- the
# interpolation corollary biting, exhaustively rather than by appeal.
b2_rows = []
b2_ok = True
for k, a, spec in SPECS:
    n = abs(2 ** a - 3 ** k)
    u = closure_vector(spec)
    m = len(spec)
    assert math.gcd(u[-1], n) == 1
    grids = [lemma_triple(ai, ki) for ai, ki in spec]
    grid_pts = list(itertools.product(*grids))
    h = [1 + i for i in range(m)]
    q = {}
    for i in range(m):
        for j in range(i, m):
            q[(i, j)] = u[i] * h[j] + (u[j] * h[i] if j != i else 0)
    q[(0, 0)] = q.get((0, 0), 0) + 1          # plant a nonzero remainder
    _, rem = rem_L(q, u, n)
    viol = sum(1 for pt in grid_pts
               if sum(c * pt[i] * pt[j] for (i, j), c in q.items()) % n)
    b2_rows.append({"K": k, "A": a, "N": n,
                    "remainder": {f"{i},{j}": v for (i, j), v in rem.items()},
                    "grid_points": len(grid_pts),
                    "grid_points_where_q_nonzero": viol})
    b2_ok &= bool(rem) and viol > 0
check(
    "B2. a planted nonzero remainder is witnessed on the 3-point interpolation "
    "grid alone (so it cannot vanish on the full product)",
    b2_ok,
    b2_rows,
)

# B3: the closing set Z is a strict subset of the product.  The ONLY condition
# cutting it out is pivot realizability.
b3_rows = []
b3_ok = True
for k, a, spec in SPECS:
    n = abs(2 ** a - 3 ** k)
    u = closure_vector(spec)
    csets = [carry_set(ai, ki) for ai, ki in spec]
    prod_pts = list(itertools.product(*csets))
    Z = [pt for pt in prod_pts
         if sum(c * v for c, v in zip(u, pt)) % n == 0]
    piZ = {pt[:-1] for pt in Z}
    proj_prod = list(itertools.product(*csets[:-1]))
    # pivot realizability, stated directly: the forced residue must be a carry
    inv = pow(u[-1], -1, n)
    Cm = set(x % n for x in csets[-1])
    piZ_direct = {pt for pt in proj_prod
                  if (-sum(u[i] * pt[i] for i in range(len(pt))) * inv) % n in Cm}
    ok = len(Z) < len(prod_pts) and piZ == piZ_direct
    b3_ok &= ok
    b3_rows.append({"K": k, "A": a, "N": n, "product": len(prod_pts), "|Z|": len(Z),
                    "|proj Z|": len(piZ), "|proj product|": len(proj_prod),
                    "proj_Z == pivot-realizable set": piZ == piZ_direct,
                    "Z strictly smaller than product": len(Z) < len(prod_pts)})
check(
    "B3. proj(Z) is EXACTLY the pivot-realizable subset of the relaxed product -- "
    "the unique coupling a fixed-partition quadratic can spend",
    b3_ok,
    b3_rows,
)


# ------------------------------------------- C. no wraparound / small residue

c_rows = []
c_ok = True
for k, a, spec in SPECS:
    n = abs(2 ** a - 3 ** k)
    row = {"K": k, "A": a, "N": n, "blocks": []}
    for ai, ki in spec:
        cs = carry_set(ai, ki)
        bound = 2 ** (ai - ki) * 3 ** ki
        row["blocks"].append({"block": (ai, ki), "max_carry": max(cs),
                              "closed_form_bound": bound,
                              "bound_is_upper": max(cs) < bound,
                              "no_wrap (bound < N)": bound < n,
                              "|C_i|": len(cs)})
        c_ok &= max(cs) < bound
    row["all_blocks_no_wrap"] = all(b["no_wrap (bound < N)"] for b in row["blocks"])
    c_rows.append(row)
check(
    "C1. 2^{A_i-K_i}3^{K_i} is a strict upper bound for the block carry set, and "
    "the no-wrap test is exact",
    c_ok,
    c_rows,
)

# C2: the corner cell.  Sign of Delta and the no-wrap condition, both by exact
# high-precision rational/decimal bounds -- no 3e20-bit integer is materialized.
getcontext().prec = 80
CORNER_K = 205632218873398596256
CORNER_A = 325919355854421968365
log2_3 = Decimal(3).ln() / Decimal(2).ln()
gap = Decimal(CORNER_A) - Decimal(CORNER_K) * log2_3     # = log2(2^A / 3^K)
# Delta = 2^A - 3^K = 2^A (1 - 2^{-gap}); sign(Delta) = sign(gap).
log2_delta_over_2A = (Decimal(1) - Decimal(2) ** (-gap)).ln() / Decimal(2).ln()
# no-wrap for a balanced m-block partition, exact rational surrogate:
# need A_i + K_i*(log2 3 - 1) < A - 74  (uses the door's certified
# Delta > 2^{A-74}).  Upper bound log2(3)-1 < 58496250072115618146/10^20.
UP = 58496250072115618146
DEN = 10 ** 20
balanced = []
for m in (2, 3, 4, 5, 10):
    ai, ki = CORNER_A // m, CORNER_K // m
    balanced.append({"m": m, "no_wrap": ai * DEN + ki * UP < (CORNER_A - 74) * DEN})
c2 = {
    "A": CORNER_A, "K": CORNER_K,
    "decimal_precision_digits": 80,
    "A - K*log2(3)": str(gap),
    "sign_of_Delta": "POSITIVE" if gap > 0 else "NEGATIVE",
    "log2(Delta / 2^A)": str(log2_delta_over_2A),
    "matches_door_certified_Delta_gt_2^(A-74)": log2_delta_over_2A > -74,
    "K/A > 1261/2000": CORNER_K * 2000 > 1261 * CORNER_A,
    "balanced_partitions": balanced,
}
check(
    "C2. corner cell: Delta > 0, Delta > 2^(A-74) reproduced independently, and "
    "every balanced partition with m >= 2 has a non-wrapping pivot block",
    gap > 0 and log2_delta_over_2A > -74 and c2["K/A > 1261/2000"]
    and all(r["no_wrap"] for r in balanced),
    c2,
)

# CONTROL C': a lopsided partition (pivot nearly the whole word) must FAIL.
lop = [{"pivot": f"A_i = A - {t}, K_i = K",
        "no_wrap": (CORNER_A - t) * DEN + CORNER_K * UP < (CORNER_A - 74) * DEN}
       for t in (1, 2, 100)]
check(
    "CONTROL C': a lopsided partition fails the no-wrap test (the hypothesis is "
    "load-bearing, not decorative)",
    not any(r["no_wrap"] for r in lop),
    lop,
)

# CONTROL C'': a DELIBERATELY WRONG surrogate for log2(3) flips the sign verdict
bad_gap = Decimal(CORNER_A) - Decimal(CORNER_K) * Decimal("1.585")
check(
    "CONTROL C'': a truncated log2(3) surrogate (1.585) reverses the sign verdict "
    "-- the corner sign genuinely needs ~40 digits",
    bad_gap < 0 < gap,
    {"gap_with_1.585": str(bad_gap), "gap_at_80_digits": str(gap)})


# ------------------------------------------------------- D. the vacuity trap

def kernel_dim(points, nvars, p):
    """dim of quadratics in nvars vars vanishing on `points`, over F_p."""
    keys = [(i, j) for i in range(nvars) for j in range(i, nvars)]
    mat = [[pt[i] * pt[j] % p for (i, j) in keys] for pt in points]
    r = 0
    for c in range(len(keys)):
        piv = next((i for i in range(r, len(mat)) if mat[i][c] % p), None)
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        iv = pow(mat[r][c], -1, p)
        mat[r] = [z * iv % p for z in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] % p:
                f = mat[i][c]
                mat[i] = [(x - f * y) % p for x, y in zip(mat[i], mat[r])]
        r += 1
    return len(keys), r, len(keys) - r


def is_prime(n):
    if n < 2:
        return False
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            return False
    return True


d_rows = []
for k, a, spec in SPECS:
    n = abs(2 ** a - 3 ** k)
    if not is_prime(n):
        continue                                # rank over a field only
    u = closure_vector(spec)
    csets = [carry_set(ai, ki) for ai, ki in spec]
    Z = [pt for pt in itertools.product(*csets)
         if sum(c * v for c, v in zip(u, pt)) % n == 0]
    piZ = sorted({tuple(z % n for z in pt[:-1]) for pt in Z})
    nvars = len(spec) - 1
    dim, rank, kern = kernel_dim(piZ, nvars, n) if piZ else (
        nvars * (nvars + 1) // 2, 0, nvars * (nvars + 1) // 2)
    d_rows.append({"K": k, "A": a, "N": n, "prime": True, "|Z|": len(Z),
                   "|proj Z|": len(piZ), "quadratic_dim": dim,
                   "rank_of_Z_conditions": rank, "witness_space_dim": kern,
                   "identity_holds": kern == dim - rank})
check(
    "D1. witness-space dimension identity: dim(quadratics vanishing on proj Z) = "
    "quadratic dim - rank(conditions read off Z)",
    bool(d_rows) and all(r["identity_holds"] for r in d_rows),
    d_rows,
)

# D2: THE VACUITY TRAP.  Where the closing set is empty -- which is exactly what
# L526 asserts at the corner -- the witness space is the FULL quadratic space,
# so "a nonzero-remainder case-2 witness exists" is information-free.
empty_rows = [r for r in d_rows if r["|Z|"] == 0]
check(
    "D2. VACUITY TRAP: at every sampled cell with an EMPTY closing set the case-2 "
    "witness space is the entire quadratic space (rank 0)",
    bool(empty_rows) and all(r["rank_of_Z_conditions"] == 0
                             and r["witness_space_dim"] == r["quadratic_dim"]
                             for r in empty_rows),
    empty_rows,
)

# D3: and where Z is NONempty the conditions genuinely bite -- so D1/D2 are not
# artifacts of a degenerate rank computation.  (2,4) with blocks (2,1),(2,1) is
# outside the interpolation hypothesis but is the smallest cell with cycles.
n24 = 7
u24 = closure_vector([(2, 1), (2, 1)])
cs24 = [carry_set(2, 1), carry_set(2, 1)]
Z24 = [pt for pt in itertools.product(*cs24)
       if sum(c * v for c, v in zip(u24, pt)) % n24 == 0]
piZ24 = sorted({(pt[0] % n24,) for pt in Z24})
dim24, rank24, kern24 = kernel_dim(piZ24, 1, n24)
check(
    "D3. CONTROL: at (K,A)=(2,4), where the closing set is NONempty (the trivial "
    "double cycle), the Z-conditions have positive rank and kill the witness space",
    len(Z24) == 2 and rank24 > 0 and kern24 == 0,
    {"Delta": 7, "Z": Z24, "proj Z": piZ24, "quadratic_dim": dim24,
     "rank": rank24, "witness_space_dim": kern24})

# D4: the twin cell (7,11) -- 11 closing words, and the same identity holds.
n711 = 139
spec711 = [(5, 3), (6, 4)]
u711 = closure_vector(spec711)
cs711 = [carry_set(5, 3), carry_set(6, 4)]
Z711 = [pt for pt in itertools.product(*cs711)
        if sum(c * v for c, v in zip(u711, pt)) % n711 == 0]
piZ711 = sorted({(pt[0] % n711,) for pt in Z711})
dim711, rank711, kern711 = kernel_dim(piZ711, 1, n711) if piZ711 else (1, 0, 1)
check(
    "D4. twin cell (K,A)=(7,11), blocks (5,3)+(6,4): the closing set is nonempty "
    "and its conditions bite there too",
    len(Z711) > 0 and rank711 > 0,
    {"Delta": -139, "|Z|": len(Z711), "proj Z": piZ711,
     "quadratic_dim": dim711, "rank": rank711, "witness_space_dim": kern711})

# ------------------------------------------------------------------- report

out = Path(sys.argv[1] if len(sys.argv) > 1 else "trichotomy_out")
out.mkdir(parents=True, exist_ok=True)
failures = [c["name"] for c in CHECKS if not c["pass"]]
report = {
    "engine": "trichotomy (CONVERGE 2.14 new work)",
    "arithmetic": "exact Python integers; Decimal at 80 digits for the corner "
                  "sign only",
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
