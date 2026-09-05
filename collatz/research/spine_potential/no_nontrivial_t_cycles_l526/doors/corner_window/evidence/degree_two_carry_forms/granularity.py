"""RESOLVE 2.14: the conditioning-granularity closure of the S-degree-2
class -- predicate-completeness and residue factorization.

Verifies, exactly and with verdict-flipping controls:

  E  (word-conditioned degeneration / predicate-completeness).
     For ANY predicate P on the cell's words containing every
     congruence-closing word ({w : Delta | S(w)} <= P), the
     word-conditioned family
         q_w = c(w) * L_w * X_1,   c(w) = [not P(w)],
     over the "cut after the first one" partition of each word, is a
     valid S-degree-2 carry-form instrument whose exclusion set is
     EXACTLY the complement of P; and each q_w with c(w)=1 lies in the
     universal (wall) class of its own partition fiber
     (Rem_{L_w}(q_w) = 0).  The first block has K=1 and carry 2^z, a
     unit mod N, so the teeth are exact.  All instrument content lives
     in the conditioning rule c; the quadratic layer is dressing.

  E' (cut-conditioned form).  The same degeneration with a
     fiber-fixed recipe: the conditioning enters ONLY through the cut
     rule (P(w) -> trivial cut m=1 with fiber multiplier 0; not P(w) ->
     first-one cut with fiber multiplier 1).  Global cut rules with
     fiber-fixed coefficients are exactly as predicate-complete.

  F  (residue factorization).  On ANY fiber -- including a genuinely
     GLOBAL (non-local, non-product) rule fiber -- an S-degree-<=2
     congruence's validity on the fiber's closing set is equivalent to
     its normal-form remainder Rem_L(q) vanishing mod N on the
     projection of that closing set.  All mod-N content of the class
     factors through the single linear congruence x_m = g(x') (mod N).

Controls: flipped conditioning breaks exclusion exactness; dropping the
L factor breaks fiber-universality; puncturing "P contains the closing
words" breaks exactness at the punctured word; a perturbed closure
vector breaks the S(w)=L(X(w)) invariant; a perturbed pivot breaks the
F-equivalence.

Usage: python granularity.py [OUTPUT_DIR]
"""

import json
import sys
from itertools import combinations, product
from math import gcd
from pathlib import Path

CHECKS = []


def check(name, ok, detail=None):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name)


def carry(bits):
    K = sum(bits)
    s = 0
    j = 0
    for p, b in enumerate(bits):
        if b:
            s += 3 ** (K - 1 - j) * 2 ** p
            j += 1
    return s


def words(a, k):
    for pos in combinations(range(a), k):
        bits = [0] * a
        for p in pos:
            bits[p] = 1
        yield tuple(bits)


CELLS = [(2, 4), (3, 6), (5, 8), (7, 11)]  # (K, A); (7,11) is the twin


def first_one_partition(w):
    """Cut after the first one: B1 = w[:z+1] (cell (z+1,1), carry 2^z),
    B2 = w[z+1:].  Returns (blocks, cells, closure units as exact ints)."""
    z = w.index(1)
    b1, b2 = w[: z + 1], w[z + 1:]
    k = sum(w)
    u1 = 3 ** (k - 1)          # 2^0 * 3^(K2)
    u2 = 2 ** (z + 1)          # 2^(A1) * 3^0
    return (b1, b2), ((z + 1, 1), (len(w) - z - 1, k - 1)), (u1, u2)


def rem_coeff(q00, q01, q11, u1, u2, N):
    """Normal-form remainder of q00 X1^2 + q01 X1X2 + q11 X2^2 modulo
    L = u1 X1 + u2 X2 over Z/N, pivot X2: r(X1) = r11 X1^2."""
    g = (-pow(u2, -1, N) * u1) % N       # X2 := g * X1 on the hyperplane
    return (q00 + q01 * g + q11 * g * g) % N


def theorem_e_family(cell_words, P, N, flip=False, drop_L=False,
                     perturb_u=0):
    """Build the Theorem-E family; return (exclusion set, invariant_ok,
    fiber_universal_ok, unit_ok)."""
    exclusion = set()
    invariant_ok = True
    fiber_universal_ok = True
    unit_ok = True
    for w in cell_words:
        cond = (w in P) if flip else (w not in P)
        c = 1 if cond else 0
        (b1, b2), _, (u1, u2) = first_one_partition(w)
        u2 = u2 + perturb_u
        x1, x2 = carry(b1), carry(b2)
        invariant_ok &= (u1 * x1 + u2 * x2) == carry(w)
        unit_ok &= gcd(x1, N) == 1
        if c:
            if drop_L:
                q00, q01, q11 = c, 0, 0            # q = c * X1^2
            else:
                q00, q01, q11 = c * u1, c * u2, 0  # q = c * L * X1
            fiber_universal_ok &= rem_coeff(q00, q01, q11, u1, u2, N) == 0
            val = q00 * x1 * x1 + q01 * x1 * x2 + q11 * x2 * x2
            if val % N != 0:
                exclusion.add(w)
    return exclusion, invariant_ok, fiber_universal_ok, unit_ok


for (K, A) in CELLS:
    delta = 2 ** A - 3 ** K
    N = abs(delta)
    assert N > 1, "degenerate cell"
    cw = list(words(A, K))
    allw = set(cw)
    closing = {w for w in cw if carry(w) % N == 0}
    # predicate battery: every P must contain the closing words
    preds = {
        "P=closing": set(closing),
        "P=all": set(allw),
        "P=closing|starts1": closing | {w for w in cw if w[0] == 1},
        "P=closing|possum0mod3": closing
        | {w for w in cw if sum(p for p, b in enumerate(w) if b) % 3 == 0},
    }
    noncl = sorted(allw - closing)
    preds["P=closing|one_extra"] = closing | {noncl[0]}
    ok_all = True
    detail = {}
    for pname, P in preds.items():
        excl, inv_ok, fu_ok, unit_ok = theorem_e_family(cw, P, N)
        exact = excl == (allw - P)
        ok_all &= exact and inv_ok and fu_ok and unit_ok
        detail[pname] = {"excluded": len(excl), "complement": len(allw - P),
                         "exact": exact}
    check(
        f"E: predicate-completeness at (K,A)=({K},{A}), N={N}: "
        f"exclusion == complement(P) for {len(preds)} predicates; "
        f"S(w)=L(X) invariant; fiber-universal; unit first carry",
        ok_all,
        {"words": len(cw), "closing": len(closing), **detail},
    )

# CONTROL E1: flipped conditioning c=[P] breaks exactness (at (2,4), P=closing)
K, A = 2, 4
N = abs(2 ** A - 3 ** K)
cw = list(words(A, K))
allw = set(cw)
closing = {w for w in cw if carry(w) % N == 0}
excl, _, _, _ = theorem_e_family(cw, set(closing), N, flip=True)
check(
    "CONTROL E1: flipped conditioning breaks exclusion exactness",
    excl != (allw - closing) and excl == set(),
    {"excluded": len(excl), "complement": len(allw - closing)},
)

# CONTROL E2: dropping the L factor breaks fiber-universality
excl, inv_ok, fu_ok, unit_ok = theorem_e_family(
    cw, set(closing), N, drop_L=True
)
check(
    "CONTROL E2: q = c*X1^2 (no L factor) fails fiber-universality",
    not fu_ok,
    {"fiber_universal": fu_ok},
)

# CONTROL E3: puncturing P >= closing breaks exactness at the punctured word
wstar = sorted(closing)[0]
P_punct = (closing | set()) - {wstar}
excl, _, _, _ = theorem_e_family(cw, P_punct, N)
check(
    "CONTROL E3: removing a closing word from P breaks exactness exactly there",
    excl == (allw - P_punct) - {wstar} and wstar not in excl,
    {"punctured": "".join(map(str, wstar)), "excluded": len(excl),
     "complement": len(allw - P_punct)},
)

# CONTROL E4: perturbed closure vector breaks the S(w) = L(X(w)) invariant
excl, inv_ok, _, _ = theorem_e_family(cw, set(closing), N,
                                      perturb_u=1)
check(
    "CONTROL E4: perturbed closure vector breaks the exact-carry invariant",
    not inv_ok,
    {"invariant": inv_ok},
)

# ---- E': cut-conditioned form (fiber-fixed recipe, conditioning in the cut)
def eprime(cell_words, P, N):
    """Rule: P(w) -> trivial cut (m=1 fiber, multiplier 0);
    not P(w) -> first-one cut (m=2 fibers, multiplier 1, recipe L*X1).
    The recipe is a function of the FIBER only; return exclusion set."""
    exclusion = set()
    for w in cell_words:
        if w in P:
            # m=1 fiber: recipe multiplier 0 -> q = 0, no exclusion
            continue
        (b1, b2), _, (u1, u2) = first_one_partition(w)
        x1, x2 = carry(b1), carry(b2)
        val = u1 * x1 * x1 + u2 * x1 * x2   # L * X1 at the realized tuple
        if val % N != 0:
            exclusion.add(w)
    return exclusion


for (K_, A_) in [(2, 4), (7, 11)]:
    N_ = abs(2 ** A_ - 3 ** K_)
    cw_ = list(words(A_, K_))
    allw_ = set(cw_)
    closing_ = {w for w in cw_ if carry(w) % N_ == 0}
    P_ = closing_ | {w for w in cw_ if w[0] == 1}
    excl_ = eprime(cw_, P_, N_)
    check(
        f"E': cut-conditioned (fiber-fixed recipe) exclusion == complement(P) "
        f"at (K,A)=({K_},{A_})",
        excl_ == allw_ - P_,
        {"excluded": len(excl_), "complement": len(allw_ - P_)},
    )

# ---- F: residue factorization on a genuinely global (non-product) fiber
def theorem_f(K, A, cut, kv, rule, perturb_pivot=0):
    """Fiber = words with block one-counts kv at fixed cut, restricted by a
    GLOBAL rule on the pair of block carries.  For a battery of quadratics,
    compare validity-on-Z_F (direct) with Rem_L(q) vanishing on proj Z_F."""
    N = abs(2 ** A - 3 ** K)
    u1 = 3 ** kv[1] % N
    u2 = 2 ** cut % N
    fiber = []
    for w in words(A, K):
        b1, b2 = w[:cut], w[cut:]
        if (sum(b1), sum(b2)) == kv and rule(carry(b1), carry(b2)):
            fiber.append((carry(b1), carry(b2)))
    zf = [(x1, x2) for (x1, x2) in fiber
          if (u1 * x1 + u2 * x2) % N == 0]
    proj = {x1 for (x1, _) in zf}
    ginv = (-pow(u2, -1, N) * u1) % N
    ginv = (ginv + perturb_pivot) % N
    palette = [0, 1, 2, u1 % N, u2 % N, N - 1]
    agree = True
    both_true = both_false = 0
    for q00, q01, q11 in product(palette, repeat=3):
        direct = all(
            (q00 * x1 * x1 + q01 * x1 * x2 + q11 * x2 * x2) % N == 0
            for (x1, x2) in zf
        )
        r11 = (q00 + q01 * ginv + q11 * ginv * ginv) % N
        via_r = all((r11 * x1 * x1) % N == 0 for x1 in proj)
        agree &= direct == via_r
        both_true += direct and via_r
        both_false += (not direct) and (not via_r)
    return agree, both_true, both_false, len(fiber), len(zf)


# twin (7,11), cut 5, one-counts (3,4); global rule: first carry strictly
# below the second (a relation between the two blocks -- non-local).
agree, bt, bf, nf, nz = theorem_f(7, 11, 5, (3, 4), lambda a, b: a < b)
check(
    "F: validity == remainder-vanishing-on-proj(Z_F), global fiber, twin "
    "(7,11)",
    agree and nz > 0 and bt > 0 and bf > 0,
    {"fiber": nf, "Z_F": nz, "both_true": bt, "both_false": bf},
)
# (2,4), cut 2, one-counts (1,1); global rule a >= b keeps both closings
agree, bt, bf, nf, nz = theorem_f(2, 4, 2, (1, 1), lambda a, b: a >= b)
check(
    "F: validity == remainder-vanishing-on-proj(Z_F), global fiber, (2,4)",
    agree and nz > 0 and bt > 0 and bf > 0,
    {"fiber": nf, "Z_F": nz, "both_true": bt, "both_false": bf},
)
# (5,8), cut 4, one-counts (2,3): Z_F is EMPTY for any rule (no closing word
# has that split) -- the vacuity trap witnessed on a global fiber: every
# quadratic is vacuously "valid" and the equivalence holds trivially.
agree, bt, bf, nf, nz = theorem_f(5, 8, 4, (2, 3), lambda a, b: a > b)
check(
    "F/D: empty global fiber at (5,8) -> every form vacuously valid "
    "(the vacuity trap, witnessed)",
    agree and nz == 0 and bf == 0 and bt == 216,
    {"fiber": nf, "Z_F": nz, "both_true": bt, "both_false": bf},
)

# CONTROL F1: perturbed pivot residue breaks the equivalence
agree, bt, bf, nf, nz = theorem_f(7, 11, 5, (3, 4), lambda a, b: a < b,
                                  perturb_pivot=1)
check(
    "CONTROL F1: perturbed pivot residue breaks the F-equivalence",
    not agree,
    {"fiber": nf, "Z_F": nz},
)

# ---- scope note check: the other inhabited twin cell (2,3) has N = 1,
# where every congruence is vacuous (the congruence layer is empty there).
check(
    "scope: twin cell (2,3) has |Delta| = 1 (congruence layer vacuous)",
    abs(2 ** 3 - 3 ** 2) == 1,
    {"delta": 2 ** 3 - 3 ** 2},
)

out = Path(sys.argv[1] if len(sys.argv) > 1 else "granularity_out")
out.mkdir(parents=True, exist_ok=True)
failures = sum(1 for c in CHECKS if not c["pass"])
report = {"checks": CHECKS, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
(out / "report.json").write_text(json.dumps(report, indent=1, sort_keys=True))
print(f"report={out / 'report.json'}")
print(f"checks={len(CHECKS)} failures={failures}")
print(f"status={report['status']}")
sys.exit(0 if failures == 0 else 1)
