#!/usr/bin/env python3
"""CONVERGE 133.1 -- independent verification of the 133.1 ATTACK's claims.

Written from the DEFINITIONS in tmp/attack/residual_tail_frontier.md, not from
the attack's engine.  Every routine here is this seat's own implementation.
Exact integer arithmetic throughout; no third-party package.

Checks, in the draft's numbering:

  (3)  S(UV) = 3^k S(U) + 2^n S(V)                       -- exhaustive, small
  (5)  crossing-prefix target for U = 1^s 0^d            -- randomized identity
  A    mixed 3-part/invertible-part saturation           -- exhaustive cells
  A-i  the 3-adic lift ingredient (padic_depth_wall Th 6) -- exhaustive b<=4
  A-ii the cube ingredient (padic_depth_wall Th 7)        -- exhaustive cells
  A-bar beyond-bar non-cover exists                       -- exhaustive search
  A1   finite single-tail residue language (lcm form)     -- exhaustive cells
  C    2^n D_n = 3^f D, and (13)/(14) cofactor collapse   -- real trajectories
  D    2^{d+h}u2 = 3^s u + (2^d-1), gcd(u,u2) | 2^d-1     -- many real starts
  (8)(9) the corner numerics and the three margins        -- exact integers
"""

import itertools
import random
from decimal import Decimal, getcontext
from math import gcd

FAIL = []
NCHECK = 0


def check(name, cond, detail=""):
    global NCHECK
    NCHECK += 1
    print(f"CHECK {name}: {'PASS' if cond else 'FAIL'}{(' ' + detail) if detail else ''}", flush=True)
    if not cond:
        FAIL.append(name)


# ---------------------------------------------------------------- coordinates

def S_of_positions(positions):
    """S(W) = sum_{j=1..K} 3^{K-j} 2^{q_j}, q_1 < ... < q_K the one-positions."""
    qs = sorted(positions)
    K = len(qs)
    return sum(3 ** (K - j) * 2 ** qs[j - 1] for j in range(1, K + 1))


def S_of_word(word):
    """word[i] is the letter at position i (low position first)."""
    return S_of_positions([i for i, c in enumerate(word) if c])


def v2(m):
    e = 0
    while m % 2 == 0:
        m //= 2
        e += 1
    return e


def v3(m):
    e = 0
    while m % 3 == 0:
        m //= 3
        e += 1
    return e


def actual_word(x, steps):
    """Letters of the actual trajectory: '1' = x -> (3x+1)/2, '0' = x -> x/2."""
    word, vals = [], [x]
    for _ in range(steps):
        if x % 2:
            word.append(1)
            x = (3 * x + 1) // 2
        else:
            word.append(0)
            x //= 2
        vals.append(x)
    return word, vals


# ------------------------------------------------------- (3) concatenation

def check_concat():
    ok = True
    for n in range(1, 9):
        for a in range(1, 9):
            for U in itertools.product((0, 1), repeat=n):
                for V in itertools.product((0, 1), repeat=a):
                    k = sum(V)
                    if S_of_word(U + V) != 3 ** k * S_of_word(U) + 2 ** n * S_of_word(V):
                        ok = False
    check("own_concat_exhaustive_n_a_le_8", ok, "(all 2^n x 2^a pairs, n,a<=8)")


# ------------------------------------------------ (5) crossing-prefix target

def check_crossing_target(trials=4000):
    """For every odd u, every x = -1 mod u, and every word W = 1^s 0^d V:

        x*Delta = S(W) mod u   <==>   S(V) = 2^{-d} 3^{K-s} - 2^{A-s-d} mod u.

    This is the exact congruence content of (4)-(5); no closure is assumed.
    """
    rng = random.Random(20260731)
    ok = True
    for _ in range(trials):
        s = rng.randint(1, 6)
        d = rng.randint(1, 6)
        a = rng.randint(1, 10)
        u = 2 * rng.randint(1, 40) + 1
        V = tuple(rng.randint(0, 1) for _ in range(a))
        U = (1,) * s + (0,) * d
        W = U + V
        A, K = len(W), sum(W)
        if 2 ** A <= 3 ** K:
            continue
        Delta = 2 ** A - 3 ** K
        x = -1 + u * rng.randint(1, 50)          # any x = -1 mod u
        lhs = (x * Delta - S_of_word(W)) % u
        inv2 = pow(2, -1, u) if u > 1 else 0
        rhs_target = (pow(inv2, d, u) * pow(3, K - s, u) - pow(2, A - s - d, u)) % u if u > 1 else 0
        rhs = (S_of_word(V) - rhs_target) % u
        if (lhs == 0) != (rhs == 0):
            ok = False
        # also verify S(1^s 0^d) = 3^s - 2^s, the closed form (5) rests on
        if S_of_word(U) != 3 ** s - 2 ** s:
            ok = False
    check("own_crossing_target_equivalence", ok, f"({trials} random (s,d,a,u,V,x) rows)")


# ------------------------------------------------------------- Theorem A

_CARRY_CACHE = {}


def carry_values(a, k):
    """All S(V) for V of length a with k ones, by definition of C(a,k)."""
    key = (a, k)
    if key not in _CARRY_CACHE:
        _CARRY_CACHE[key] = [S_of_positions(qs) for qs in itertools.combinations(range(a), k)]
    return _CARRY_CACHE[key]


def carry_set_mod(a, k, m):
    """{S(V) mod m : V of length a with k ones}, by definition of C(a,k)."""
    return {v % m for v in carry_values(a, k)}


def theorem_A_hypotheses(a, k, u):
    b, M = v3(u), u // 3 ** v3(u)
    if not (u > 1 and u % 2 == 1 and 1 <= k < a):
        return None
    if not (a >= 6 * b and k >= b and a - k >= 5 * b):
        return None
    if M > 1 and not (k > b and M <= min(k - b, a - k - 5 * b) + 1):
        return None
    return b, M


def check_theorem_A():
    """Every cell satisfying the hypotheses covers exactly the set (7)."""
    cells = [(18, 9, 15), (18, 7, 21), (12, 2, 9), (16, 8, 5), (16, 8, 7),
             (18, 9, 11), (18, 9, 13), (16, 6, 25), (18, 9, 35), (14, 6, 27),
             (20, 10, 45), (20, 11, 63), (15, 5, 3), (16, 4, 81), (18, 9, 5)]
    ok, tested = True, 0
    for (a, k, u) in cells:
        hyp = theorem_A_hypotheses(a, k, u)
        if hyp is None:
            continue
        b, M = hyp
        img = carry_set_mod(a, k, u)
        want = set(range(u)) if b == 0 else {r for r in range(u) if r % 3}
        if img != want:
            ok = False
            print(f"  MISMATCH (a,k,u)=({a},{k},{u}) b={b} M={M} "
                  f"missing={sorted(want - img)[:6]} extra={sorted(img - want)[:6]}")
        tested += 1
    check("own_theoremA_cells_cover_exactly", ok, f"({tested} in-hypothesis cells, exhaustive)")

    # search for in-hypothesis counterexamples over a whole small range
    ok2, n_in = True, 0
    for a in range(2, 16):
        for k in range(1, a):
            for u in range(3, 48, 2):
                hyp = theorem_A_hypotheses(a, k, u)
                if hyp is None:
                    continue
                b, _ = hyp
                img = carry_set_mod(a, k, u)
                want = set(range(u)) if b == 0 else {r for r in range(u) if r % 3}
                n_in += 1
                if img != want:
                    ok2 = False
                    print(f"  COUNTEREXAMPLE (a,k,u)=({a},{k},{u})")
    check("own_theoremA_sweep_no_counterexample", ok2,
          f"({n_in} in-hypothesis cells, a<=15, u<48, exhaustive)")


def check_theoremA_ingredients():
    """(i) the 3-adic lift and (ii) the cube argument, both from scratch."""
    ok = True
    for b in range(1, 5):
        mod = 3 ** b
        vals = set()
        for ds in itertools.combinations(range(1, 6 * b + 1), b):
            vals.add(sum(3 ** i * pow(pow(2, ds[i], mod), -1, mod) for i in range(b)) % mod)
        units = {r for r in range(mod) if r % 3}
        if vals != units:
            ok = False
            print(f"  lift b={b}: missing {sorted(units - vals)[:5]}")
    check("own_ingredient_3adic_lift_units", ok, "(b=1..4, d_i in [1,6b], exhaustive)")

    ok2, rows = True, 0
    for M in (5, 7, 11, 13):
        for k in range(M - 1, M + 2):
            a = k + max(M - 1, 1)
            if a > 24 or k < 1:
                continue
            if M <= min(k, a - k) + 1:
                rows += 1
                if carry_set_mod(a, k, M) != set(range(M)):
                    ok2 = False
                    print(f"  cube M={M} (a,k)=({a},{k}) does not cover")
    check("own_ingredient_cube_covers_modM", ok2, f"({rows} in-hypothesis (a,k,M) rows)")


def check_beyond_bar():
    """The bar is not vacuous: in-range cells past it genuinely fail to cover."""
    a, k, u = 8, 5, 13
    img = carry_set_mod(a, k, u)
    past_bar = u > min(k, a - k) + 1
    check("own_beyond_bar_noncover_8_5_13", past_bar and img != set(range(u)),
          f"(|image|={len(img)} of {u}; bar={min(k, a - k) + 1})")


def check_corollary_A1():
    """Joint conductor form: compatible target vectors all occur."""
    ok, rows = True, 0
    for (a, k, mods) in [(18, 9, (5, 7)), (18, 9, (9, 5)), (18, 7, (3, 7)),
                         (16, 8, (5, 11)), (20, 10, (9, 5))]:
        Q = 1
        for m in mods:
            Q = Q * m // gcd(Q, m)
        hyp = theorem_A_hypotheses(a, k, Q)
        if hyp is None:
            continue
        rows += 1
        b, _ = hyp
        img_joint = {tuple(S_of_positions(qs) % m for m in mods)
                     for qs in itertools.combinations(range(a), k)}
        want = set()
        for t in range(Q):
            if b > 0 and t % 3 == 0:
                continue
            want.add(tuple(t % m for m in mods))
        if img_joint != want:
            ok = False
            print(f"  A1 mismatch (a,k,mods)=({a},{k},{mods}) "
                  f"missing={sorted(want - img_joint)[:4]}")
    check("own_corollaryA1_joint_vectors", ok, f"({rows} joint-modulus cells, exhaustive)")


# ------------------------------------------------------------- Theorem C

def check_theorem_C(trials=600):
    rng = random.Random(31072026)
    ok12 = ok13 = ok14 = True
    n_odd_endpoints = 0
    for _ in range(trials):
        x = 2 * rng.randint(1, 10 ** 6) + 1
        n = rng.randint(2, 40)
        U, vals = actual_word(x, n)
        f = sum(U)
        a = rng.randint(1, 30)
        V = tuple(rng.randint(0, 1) for _ in range(a))
        k = sum(V)
        W = tuple(U) + V
        A, K = len(W), f + k
        if 2 ** A <= 3 ** K:
            continue
        Delta = 2 ** A - 3 ** K
        D = S_of_word(W) - x * Delta
        x_n = vals[n]
        D_n = S_of_word(V + tuple(U)) - x_n * Delta
        if 2 ** n * D_n != 3 ** f * D:                       # (12)
            ok12 = False
        # (13) at every actual odd endpoint of the prefix
        endpoints = []
        for m in range(1, n + 1):
            if vals[m] % 2 == 1 and vals[m] > 0:
                f_m = sum(U[:m])
                u_m = (vals[m] + 1) // 2 ** v2(vals[m] + 1)
                c_m = u_m // 3 ** min(v3(u_m), f_m)
                W_rot = tuple(U[m:]) + V + tuple(U[:m])
                lhs = (S_of_word(W_rot) + Delta) % u_m == 0
                rhs = (D % c_m == 0)
                if lhs != rhs:
                    ok13 = False
                endpoints.append(c_m)
                n_odd_endpoints += 1
        if endpoints:                                        # (14)
            L = 1
            for c in endpoints:
                L = L * c // gcd(L, c)
            conj = all(D % c == 0 for c in endpoints)
            if conj != (D % L == 0):
                ok14 = False
    check("own_theoremC_rotation_identity_12", ok12, f"({trials} real-prefix rows)")
    check("own_theoremC_cofactor_equiv_13", ok13, f"({n_odd_endpoints} odd endpoints)")
    check("own_theoremC_lcm_conjunction_14", ok14, "(same rows)")


# ------------------------------------------------------------- Theorem D

def check_theorem_D(starts=5000):
    ok15 = ok16 = True
    shared = 0
    biggest = 1
    for x in range(1, 2 * starts, 2):
        s = v2(x + 1)
        u = (x + 1) // 2 ** s
        t = 3 ** s * u - 1
        d = v2(t)
        y = t // 2 ** d
        if y % 2 == 0 or y < 1:
            ok15 = False
            continue
        h = v2(y + 1)
        u2 = (y + 1) // 2 ** h
        if 2 ** (d + h) * u2 != 3 ** s * u + (2 ** d - 1):
            ok15 = False
        g = gcd(u, u2)
        if (2 ** d - 1) % g != 0:
            ok16 = False
        if g > 1:
            shared += 1
            biggest = max(biggest, g)
    check("own_theoremD_identity_15", ok15, f"({starts} odd starts)")
    check("own_theoremD_gcd_divides_2d_minus_1", ok16,
          f"({shared} rows with nontrivial gcd, largest gcd {biggest})")


# --------------------------------------------------------- corner numerics

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
X_STAR = 17233559145553948757361


def check_corner():
    H = A_CORNER - K_CORNER
    check("own_corner_H", H == 120287136981023372109, f"H={H}")
    # s <= 73 : 2^s | x+1 <= X*+1
    max_s = max(s for s in range(1, 200) if 2 ** s <= X_STAR + 1)
    check("own_corner_max_s_73", max_s == 73, f"max_s={max_s}")
    # d = v2(3^s u - 1) <= log2(3^s u_max(s)) over all admissible (s,u)
    worst_d = 0
    for s in range(1, max_s + 1):
        u_max = (X_STAR + 1) // 2 ** s
        if u_max < 1:
            continue
        worst_d = max(worst_d, (3 ** s * u_max - 1).bit_length() - 1)
    check("own_corner_max_d_115", worst_d == 115, f"worst-case d bound={worst_d}")
    # u <= floor((X*+1)/2^8) for s >= 8, and v3(u) <= 41
    u8 = (X_STAR + 1) // 2 ** 8
    check("own_corner_u8", u8 == 67318590412320112333, f"u8={u8}")
    b_max = max(b for b in range(0, 100) if 3 ** b <= u8)
    check("own_corner_v3_le_41", b_max == 41, f"max v3={b_max}")
    # the three margins of Corollary B, with z,f <= 122 and b <= 41
    slack = H - 122 - 5 * 41 + 1 - u8
    ones = K_CORNER - 122 - 41 + 1 - u8
    positions = A_CORNER - 244 - 6 * 41
    check("own_corner_slack_margin", slack == 52968546568703259450, f"slack={slack}")
    check("own_corner_ones_margin", ones == 138313628461078483761, f"ones={ones}")
    check("own_corner_positions_margin", positions == 325919355854421967875,
          f"positions={positions}")
    check("own_corner_all_margins_positive", slack > 0 and ones > 0 and positions > 0)
    # Delta = 2^A - 3^K.  Delta has ~1e20 bits, so decide its two needed
    # properties without materialising it:
    #  - Delta = 2^A - 3^K = (-1)^A mod 3, never 0 mod 3 (exact, modular);
    #  - Delta > 0 iff A/K > log2 3.  The cell's positivity is corpus ground
    #    (the L526/L369 corner cell); here it is only CONFIRMED numerically at
    #    50-digit precision, which is not a certificate and is not claimed as
    #    one -- the gap A/K - log2 3 is ~1e-41, far past double precision.
    check("own_corner_delta_unit_mod3",
          (pow(2, A_CORNER, 3) - pow(3, K_CORNER, 3)) % 3 == pow(2, A_CORNER, 3) % 3 != 0,
          f"Delta = {(pow(2, A_CORNER, 3) - pow(3, K_CORNER, 3)) % 3} mod 3")
    getcontext().prec = 60
    log2_3 = Decimal(3).ln() / Decimal(2).ln()
    ratio = Decimal(A_CORNER) / Decimal(K_CORNER)
    check("own_corner_ratio_above_log2_3_numeric", ratio > log2_3,
          f"A/K - log2(3) = {ratio - log2_3:.3E} (50-digit numeric, not a certificate)")


if __name__ == "__main__":
    check_concat()
    check_crossing_target()
    check_theorem_A()
    check_theoremA_ingredients()
    check_beyond_bar()
    check_corollary_A1()
    check_theorem_C()
    check_theorem_D()
    check_corner()
    print(f"TOTAL {NCHECK} checks, {len(FAIL)} failures {FAIL if FAIL else ''}")
    print("RESULT:", "PASS" if not FAIL else "FAIL")
    raise SystemExit(0 if not FAIL else 1)
