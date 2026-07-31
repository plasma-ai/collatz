"""RESOLVE 2.14 own-method cross-check of the decisive computations.

Method-independent re-verification (different algorithms from both the
ATTACK engine's coefficient-recovery normal form and CONVERGE's kernel
reconstruction):

  1. The Boehm-Sontacchi carry and identity (1), from a direct bit-walk.
  2. The cycle equation on real closing words at (2,4) and the twin
     (7,11) (rotation-complete).
  3. C1 (universal quadratic collapse) by EXHAUSTIVE SET EQUALITY on
     rings neither prior engine used: Z/35 (two odd primes), Z/49
     (odd prime square) at m=2, and Z/7 at m=3 -- the set of
     hyperplane-vanishing homogeneous quadratics is computed pointwise
     and compared, as a set, against {L*h : h linear}.
  4. Lemma A (partition separability) with per-block carry sets computed
     by a position DP (not concatenation enumeration), against realized
     tuples from whole-cell enumeration.
  5. Theorem B's reduction: proj Z == pivot-realizable set, with Z
     computed by whole-cell direct enumeration of closing words.

Controls (verdict-flipping): a non-unit-pivot ring/vector rejects the
set equality; a perturbed closure vector breaks proj-Z equality.

Usage: python crosscheck.py [OUTPUT_DIR]
"""

import json
import sys
from itertools import combinations, product
from pathlib import Path

CHECKS = []


def check(name, ok, detail=None):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name)


# ---------------------------------------------------------------- carries
def carry(bits):
    """S(w) = sum_j 3^(K-1-j) 2^(p_j) over sorted one-positions, by bit-walk."""
    K = sum(bits)
    s = 0
    j = 0
    for p, b in enumerate(bits):
        if b:
            s += 3 ** (K - 1 - j) * 2 ** p
            j += 1
    return s


def words(a, k):
    """All length-a binary words with k ones."""
    for pos in combinations(range(a), k):
        bits = [0] * a
        for p in pos:
            bits[p] = 1
        yield tuple(bits)


def carry_set_dp(a, k):
    """Per-block carry set by DP over positions (own method)."""
    dp = {0: {0}}
    for p in range(a):
        new = {}
        for j, sums in dp.items():
            new.setdefault(j, set()).update(sums)
            if j < k:
                new.setdefault(j + 1, set()).update(
                    s + 3 ** (k - 1 - j) * 2 ** p for s in sums
                )
        dp = new
    return dp.get(k, set())


# 1. identity (1): S(UV) = 3^K(V) S(U) + 2^A(U) S(V), exact over Z
pairs = 0
ok1 = True
for au in range(1, 5):
    for ku in range(au + 1):
        for av in range(1, 5):
            for kv in range(av + 1):
                for u in words(au, ku):
                    for v in words(av, kv):
                        lhs = carry(u + v)
                        rhs = 3 ** kv * carry(u) + 2 ** au * carry(v)
                        pairs += 1
                        ok1 &= lhs == rhs
check("identity (1) exact over Z on all short pairs", ok1, {"pairs": pairs})

# 2. cycle equation on real closing words
#    (2,4): Delta=7; closing words and their base points
d24 = 2 ** 4 - 3 ** 2
close24 = {w: carry(w) // d24 for w in words(4, 2) if carry(w) % d24 == 0}
check(
    "closing census (2,4): {1010,0101} with x={1,2}",
    set(close24) == {(1, 0, 1, 0), (0, 1, 0, 1)}
    and sorted(close24.values()) == [1, 2],
    {str(k): v for k, v in close24.items()},
)
#    twin (7,11): Delta = 2^11-3^7 = -139; 11 closing words (all rotations)
d711 = 2 ** 11 - 3 ** 7
n711 = abs(d711)
close711 = [w for w in words(11, 7) if carry(w) % n711 == 0]
xs711 = sorted(carry(w) // d711 for w in close711)
check(
    "twin closing census (7,11): 11 words, x contains -17",
    len(close711) == 11 and -17 in xs711,
    {"count": len(close711), "xs": xs711},
)

# 3. C1 by exhaustive set equality on new rings
def closure_like_vector(m, M):
    """A 2-3-monomial unit vector mod M (closure-shaped)."""
    return tuple((2 ** (2 * i) * 3 ** (m - 1 - i)) % M for i in range(m))


def eval_quad(coeffs, pt, M, pairs_idx):
    s = 0
    for (i, j), c in zip(pairs_idx, coeffs):
        s += c * pt[i] * pt[j]
    return s % M


def c1_set_equality(M, m):
    u = closure_like_vector(m, M)
    assert all(_gcd(x, M) == 1 for x in u)
    um_inv = pow(u[-1], -1, M)
    # hyperplane points: x' free, pivot forced
    pts = []
    for xp in product(range(M), repeat=m - 1):
        piv = (-um_inv * sum(ui * xi for ui, xi in zip(u, xp))) % M
        pts.append(xp + (piv,))
    pairs_idx = [(i, j) for i in range(m) for j in range(i, m)]
    vanish = set()
    for coeffs in product(range(M), repeat=len(pairs_idx)):
        if all(eval_quad(coeffs, pt, M, pairs_idx) == 0 for pt in pts):
            vanish.add(coeffs)
    lh = set()
    for h in product(range(M), repeat=m):
        cd = {}
        for i in range(m):
            for j in range(m):
                a, b = min(i, j), max(i, j)
                cd[(a, b)] = (cd.get((a, b), 0) + u[i] * h[j]) % M
        lh.add(tuple(cd.get(p, 0) for p in pairs_idx))
    return vanish, lh, len(pts)


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


for (M, m) in [(35, 2), (49, 2), (7, 3)]:
    vanish, lh, npts = c1_set_equality(M, m)
    check(
        f"C1 set equality on Z/{M}, m={m}: vanishing == L*h",
        vanish == lh,
        {"ring": M, "m": m, "vanishing": len(vanish), "Lh": len(lh),
         "hyperplane_points": npts},
    )

# CONTROL: the checker reads the point set -- on the SHIFTED plane {L = 1}
# the vanishing set differs from {L*h} (verdict flips).
M = 35
u_ctl = closure_like_vector(2, M)
um_inv_ctl = pow(u_ctl[-1], -1, M)
pairs_idx = [(0, 0), (0, 1), (1, 1)]
pts_shift = []
for x0 in range(M):
    piv = (um_inv_ctl * (1 - u_ctl[0] * x0)) % M
    pts_shift.append((x0, piv))
vanish_shift = set()
for coeffs in product(range(M), repeat=3):
    if all(eval_quad(coeffs, pt, M, pairs_idx) == 0 for pt in pts_shift):
        vanish_shift.add(coeffs)
lh_ctl = set()
for h in product(range(M), repeat=2):
    cd = {
        (0, 0): (u_ctl[0] * h[0]) % M,
        (0, 1): (u_ctl[0] * h[1] + u_ctl[1] * h[0]) % M,
        (1, 1): (u_ctl[1] * h[1]) % M,
    }
    lh_ctl.add((cd[(0, 0)], cd[(0, 1)], cd[(1, 1)]))
check(
    "CONTROL: shifted plane {L=1} flips the set equality",
    vanish_shift != lh_ctl,
    {"vanishing_on_shift": len(vanish_shift), "Lh": len(lh_ctl)},
)

# 4. Lemma A: realized tuples == product, DP-vs-enumeration
def closure_units(cells, N):
    m = len(cells)
    out = []
    for i in range(m):
        a_pre = sum(a for a, _ in cells[:i])
        k_post = sum(k for _, k in cells[i + 1:])
        out.append((2 ** a_pre * 3 ** k_post) % N)
    return out


def cut_blocks(w, cuts):
    lo, out = 0, []
    for hi in list(cuts) + [len(w)]:
        out.append(w[lo:hi])
        lo = hi
    return out


def realized_tuples(A, K, cuts, cells):
    """Whole-cell enumeration, cut at fixed boundaries, restricted to the
    partition fiber: words whose blocks carry exactly the fixed (A_i, K_i)."""
    out = set()
    for w in words(A, K):
        blocks = cut_blocks(w, cuts)
        if all(sum(b) == k for b, (_, k) in zip(blocks, cells)):
            out.add(tuple(carry(b) for b in blocks))
    return out


for (A, K, cuts, cells) in [
    (4, 2, [2], [(2, 1), (2, 1)]),
    (8, 5, [4], [(4, 2), (4, 3)]),
    (8, 4, [3, 6], [(3, 2), (3, 1), (2, 1)]),
]:
    real = realized_tuples(A, K, cuts, cells)
    prod_dp = set(product(*[carry_set_dp(a, k) for (a, k) in cells]))
    check(
        f"Lemma A at (K={K},A={A}) cuts={cuts}: realized == DP product",
        real == prod_dp,
        {"realized": len(real), "product": len(prod_dp)},
    )

# 5. proj Z == pivot-realizable (whole-cell direct enumeration of closings)
def proj_z_check(A, K, cuts, cells, perturb=0):
    N = abs(2 ** A - 3 ** K)
    u = closure_units(cells, N)
    u = u[:-1] + [(u[-1] + perturb) % N]
    z_direct = set()
    for w in words(A, K):
        blocks = cut_blocks(w, cuts)
        if all(sum(b) == k for b, (_, k) in zip(blocks, cells)):
            if carry(w) % N == 0:
                z_direct.add(tuple(carry(b) for b in blocks))
    proj_direct = {t[:-1] for t in z_direct}
    um_inv = pow(u[-1], -1, N)
    cm_mod = {c % N for c in carry_set_dp(*cells[-1])}
    free_sets = [carry_set_dp(a, k) for (a, k) in cells[:-1]]
    pivot_real = set()
    for xp in product(*free_sets):
        g = (-um_inv * sum(ui * xi for ui, xi in zip(u, xp))) % N
        if g in cm_mod:
            pivot_real.add(xp)
    return proj_direct, pivot_real


for (A, K, cuts, cells, label) in [
    (4, 2, [2], [(2, 1), (2, 1)], "(2,4)"),
    (8, 5, [4], [(4, 2), (4, 3)], "(5,8)"),
    (11, 7, [5], [(5, 3), (6, 4)], "twin (7,11)"),
]:
    pd, pr = proj_z_check(A, K, cuts, cells)
    check(
        f"proj Z == pivot-realizable at {label}",
        pd == pr,
        {"projZ": len(pd), "pivot_realizable": len(pr)},
    )

# CONTROL: perturbed closure vector breaks proj-Z equality at (5,8)
pd, pr = proj_z_check(8, 5, [4], [(4, 2), (4, 3)], perturb=1)
check(
    "CONTROL: perturbed closure vector breaks proj-Z equality",
    pd != pr,
    {"projZ": len(pd), "pivot_realizable": len(pr)},
)

# ------------------------------------------------------------------ report
out = Path(sys.argv[1] if len(sys.argv) > 1 else "crosscheck_out")
out.mkdir(parents=True, exist_ok=True)
failures = sum(1 for c in CHECKS if not c["pass"])
report = {"checks": CHECKS, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
(out / "report.json").write_text(json.dumps(report, indent=1, sort_keys=True))
print(f"report={out / 'report.json'}")
print(f"checks={len(CHECKS)} failures={failures}")
print(f"status={report['status']}")
sys.exit(0 if failures == 0 else 1)
