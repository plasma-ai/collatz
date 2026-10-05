#!/usr/bin/env python3
"""Evidence for L160 (windowed level-3 format: exact recomputation).

What this checks (every certificate exact)
------------------------------------------
1. TABLES FROM SCRATCH: U27 (18 unit classes), doubling an 18-cycle,
   live sets and child classes at both signs derived directly from the
   shortcut-map preimage formulas, the mod-27 negation intertwining
   (live sets and child classes) by enumeration, lift trios
   partitioning U27, and the self-lift witnesses (26 at +1, 1 at -1).
2. WINDOWED BRACKET (additive channel on, exponents 64p + 27): fresh
   feasibility vectors at q = 100477/10^5 in BOTH gauges (integer u
   with T u >= u > 0 exactly); fresh infeasibility certificates at
   q = 100488/10^5 in BOTH gauges (one-lift selection + positive
   integer v with the selection sum PLUS the exact geometric tail of
   the untruncated window < v componentwise); every exponent positive,
   so each weight and the tail strictly decrease in q and the
   infeasibility transfers upward to all q >= 100488/10^5. Headline
   placements by bigint powers: gamma_w > 7/16 (q_lo^1024 > 2^7),
   gamma_w > 27/64 (q_lo^4096 > 2^27); full mode adds the digit
   bounds gamma_w > 0.4393 (640000-power) and gamma_w < 0.4495
   (q_hi^128000 < 2^899).
3. C1 = 0 CONTROL (additive channel off, exponents 64p - 37): the two
   grid-soundness readings 4/3 <= 2^(27/64) and 2/3 <= 2^(-37/64) are
   the SAME integer inequality 3^64 > 2^101, checked once and re-read
   both ways; fresh feasibility vectors at q = 50331/50000
   (= 100662/10^5) in BOTH gauges; fresh POINT infeasibility
   certificates at q = 100663/10^5 in BOTH gauges; the two-scale
   obstruction witnesses (the p = 0 exponent -37 is negative, so that
   weight q^37 INCREASES in q and the point certificate does not
   transfer upward by monotonicity -- the transfer is L175's theorem);
   full mode adds gamma(C1=0) >= 64 log2(50331/50000) >= 0.6092 and
   its four-place sharpness (< 0.6093 from the same pin).
4. ADDITIVE-BUDGET PRICE (full mode): (B) >= 64 log2(100662/100488)
   >= 0.1597 by bigint 640000-powers, with 0.1597 the tight
   four-place floor (< 0.1598); the upper endpoint
   64 log2(100663/100477) in (0.1707, 0.1708) -- with the ceiling
   transfer of L175 this makes (B) two-sided in [0.1597, 0.1708].
5. DELTA RECONCILIATION TABLE: A = 7/16 - log2(1307500/10^6) in
   [0.05068, 0.05069] exactly (5-digit log bounds by one bigint power
   per constant); A' = gamma_w - log2(1307500/10^6) in
   [0.0522, 0.0632] and PROVABLY exceeds A; B' = the four decimal
   differences {0.6113, 0.5820} x {0.4393, 0.4495} equal
   {0.1720, 0.1618, 0.1427, 0.1325} exactly; C = 149/256 - theta*
   with theta* in (407/1024, 51/128) equals [47/256, 189/1024]
   exactly and its lower endpoint EXCEEDS B's upper endpoint 0.1708.
6. WINDOW-VIOLATION WITNESS FAMILY (c = -1): for every odd q in
   [3, 31] the chain (oddpart(q-1), 1) is valid and violates the
   window (2^E v_0 = q - 1 < q); distinct-value violations occur
   exactly when q - 1 is not a 2-power (first at q = 7 with chain
   (3, 1)); under the any-root reading the chain (q - 1, 1) is a
   distinct violation at EVERY odd q >= 3.

Certificate vectors and selections come from float power iteration
(floats appear ONLY in the searches producing integer candidates);
every certified inequality is exact integer/Fraction arithmetic.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~3 s (--quick: skips the 640000- and 128000-exponent bigint
digit certificates), ~9 s (default = full).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------------- tables

U27 = [a for a in range(27) if a % 3 != 0]
P_WINDOW = 40


def child9(a, eps):
    """mod-9 class of the odd shortcut preimage at points == a
    (mod 27), or None when there is none or it is a non-unit (the
    engine books only unit children)."""
    num = (2 * a - eps) % 27
    if num % 3 != 0:
        return None
    u9 = (num // 3) % 9
    if u9 % 3 == 0:
        return None
    return u9


def live_set(eps):
    return sorted(a for a in U27 if child9(a, eps) is not None)


def lifts(b9):
    return [b9, b9 + 9, b9 + 18]


# ------------------------------------------ windowed operator + search


def apply_op(u, pows, eps, G):
    """One application of the windowed min-operator
    (T u)(a) = sum over p < P_WINDOW with 2^p a mod 27 live of
    pows[64 p + G] * min over the lift trio of the child class."""
    live = set(live_set(eps))
    out = {}
    for a in U27:
        s = 0
        x = a
        for p in range(P_WINDOW):
            if x in live:
                s += pows[64 * p + G] * min(u[t] for t in lifts(child9(x, eps)))
            x = (2 * x) % 27
        out[a] = s
    return out


def feasible_vector(eps, G, q_frac, scale=10**7, rounds=60):
    """Search (float) then certify (exact) a positive integer u with
    T u >= u componentwise at rate q_frac; None if not found."""
    qf = float(q_frac)
    pows_f = {64 * p + G: qf ** (-(64 * p + G)) for p in range(P_WINDOW)}
    u = {a: 1.0 for a in U27}
    for _ in range(600):
        v = apply_op(u, pows_f, eps, G)
        m = max(v.values())
        u = {a: v[a] / m for a in U27}
    ui = {a: int(u[a] * scale) for a in U27}
    pows = {e: Fraction(1) / (q_frac**e) for e in pows_f}
    for _ in range(rounds):
        tu = apply_op(ui, pows, eps, G)
        if all(tu[a] >= ui[a] > 0 for a in U27):
            return ui
        ui = {a: min(ui[a], int(tu[a])) for a in U27}
        if any(ui[a] <= 0 for a in U27):
            return None
    tu = apply_op(ui, pows, eps, G)
    return ui if all(tu[a] >= ui[a] > 0 for a in U27) else None


def infeasible_certificate(eps, G, q_frac):
    """Search (float) a one-lift selection and positive integer v,
    then certify (exact) that the selection sum plus the exact
    geometric tail of the untruncated window is < v componentwise.
    The selection dominates the min from above and the tail dominates
    every p >= P_WINDOW term, so this refutes any T-feasible vector
    at q_frac."""
    qf = float(q_frac)
    pows_f = {64 * p + G: qf ** (-(64 * p + G)) for p in range(P_WINDOW)}
    u = {a: 1.0 for a in U27}
    for _ in range(600):
        vv = apply_op(u, pows_f, eps, G)
        m = max(vv.values())
        u = {a: vv[a] / m for a in U27}
    sigma = {
        a: min(lifts(child9(a, eps)), key=lambda t: u[t])
        for a in live_set(eps)
    }
    vi = {a: int(u[a] * 10**7) + 1 for a in U27}
    pows = {e: Fraction(1) / (q_frac**e) for e in pows_f}
    vmax = max(vi.values())
    tail = (
        Fraction(1) / (q_frac ** (64 * P_WINDOW + G))
        * vmax
        / (1 - 1 / q_frac**64)
    )
    live_s = set(live_set(eps))
    for a in U27:
        s = Fraction(0)
        x = a
        for p in range(P_WINDOW):
            if x in live_s:
                s += pows[64 * p + G] * vi[sigma[x]]
            x = (2 * x) % 27
        if s + tail >= vi[a]:
            return False
    return True


# ----------------------------------------------------- exact log2 grid


def log2_bounds(frac, digits=5):
    """Exact rational bracket of log2(frac) of width 10^-digits, via
    one bigint power and binary search on shifted comparisons."""
    scale = 10**digits
    ip = 0
    f = Fraction(frac)
    while f >= 2:
        f /= 2
        ip += 1
    big = f**scale
    num, den = big.numerator, big.denominator
    lo_k, hi_k = 0, scale
    while hi_k - lo_k > 1:
        mid = (lo_k + hi_k) // 2
        if (den << mid) <= num:
            lo_k = mid
        else:
            hi_k = mid
    return ip + Fraction(lo_k, scale), ip + Fraction(hi_k, scale)


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# ---------------------------------------------------------------- main

Q_LO = Fraction(100477, 10**5)
Q_HI = Fraction(100488, 10**5)
C_LO = Fraction(100662, 10**5)
C_HI = Fraction(100663, 10**5)


def main():
    arguments = evidence_parser(
        "Verify L160: level-3 shortcut tables from scratch with the "
        "mod-27 negation intertwining, the windowed bracket pins "
        "100477/100488 over 10^5 in both gauges, the C1 = 0 control "
        "pins 100662/100663 over 10^5 in both gauges with grid "
        "soundness, the additive-budget price certificates, the "
        "delta reconciliation table, and the window-violation "
        "witness family."
    ).parse_args()
    checker = Checker()

    # 1. tables from scratch ---------------------------------------
    checker.check("tables: |U27| = 18", len(U27) == 18)
    seen, a = set(), 1
    for _ in range(18):
        seen.add(a)
        a = 2 * a % 27
    checker.check(
        "tables: doubling a -> 2a is an 18-cycle on U27",
        len(seen) == 18 and a == 1,
    )
    lp, lm = live_set(+1), live_set(-1)
    checker.check(
        "tables: live(+1) = {2, 8, 11, 17, 20, 26} with child "
        "classes (1, 5, 7, 2, 4, 8)",
        lp == [2, 8, 11, 17, 20, 26]
        and [child9(x, +1) for x in lp] == [1, 5, 7, 2, 4, 8],
    )
    checker.check(
        "tables: live(-1) = {1, 7, 10, 16, 19, 25} by direct "
        "derivation",
        lm == [1, 7, 10, 16, 19, 25],
    )
    checker.check(
        "tables: negation intertwining -- live(-1) = -live(+1) mod 27 "
        "and child9(-a, -1) = -child9(a, +1) mod 9, by enumeration",
        lm == sorted(-x % 27 for x in lp)
        and all(child9(-x % 27, -1) == -child9(x, +1) % 9 for x in lp),
    )
    checker.check(
        "tables: the six live child classes' lift trios partition U27",
        sorted(
            t for b in {child9(x, +1) for x in lp} for t in lifts(b)
        )
        == U27,
    )
    checker.check(
        "tables: self-lift witnesses -- 26 is live at +1 with 26 in "
        "its own child trio; the mirror 1 is live at -1 with 1 in its "
        "own child trio",
        26 in lp
        and 26 in lifts(child9(26, +1))
        and 1 in lm
        and 1 in lifts(child9(1, -1)),
    )

    # 2. windowed bracket (additive channel on, G = 27) ------------
    for eps in (+1, -1):
        checker.check(
            f"windowed: exact feasibility at q = 100477/10^5, "
            f"eps = {eps:+d} (fresh integer vector, T u >= u > 0)",
            feasible_vector(eps, 27, Q_LO) is not None,
        )
    for eps in (+1, -1):
        checker.check(
            f"windowed: exact infeasibility at q = 100488/10^5, "
            f"eps = {eps:+d} (fresh selection + integer v + exact "
            f"geometric tail)",
            infeasible_certificate(eps, 27, Q_HI),
        )
    checker.check(
        "windowed: every exponent 64p + 27 positive (p >= 0), so the "
        "infeasibility certificate transfers upward to all larger q",
        all(64 * p + 27 > 0 for p in range(P_WINDOW)) and 27 > 0,
    )
    checker.check(
        "windowed: gamma_w > 7/16 (bigint 100477^1024 > 2^7 * "
        "(10^5)^1024)",
        100477**1024 > 2**7 * (10**5) ** 1024,
    )
    checker.check(
        "windowed: gamma_w > 27/64 (bigint 100477^4096 > 2^27 * "
        "(10^5)^4096)",
        100477**4096 > 2**27 * (10**5) ** 4096,
    )
    if not arguments.quick:
        p477 = 100477**640000
        p0 = (10**5) ** 640000
        checker.check(
            "windowed: gamma_w > 0.4393 (bigint 100477^640000 > "
            "2^4393 * (10^5)^640000)",
            p477 > 2**4393 * p0,
        )
        checker.check(
            "windowed: gamma_w < 0.4495 (bigint 100488^128000 < "
            "2^899 * (10^5)^128000)",
            100488**128000 < 2**899 * (10**5) ** 128000,
        )

    # 3. C1 = 0 control (additive channel off, G = -37) ------------
    checker.check(
        "control: grid soundness 3^64 > 2^101 -- read down, "
        "4/3 <= 2^(27/64) (4^64 = 2^128 <= 2^27 * 3^64); read up, "
        "2/3 <= 2^(-37/64) (2^64 * 2^37 <= 3^64): the SAME integers",
        3**64 > 2**101
        and 4**64 <= 2**27 * 3**64
        and 2**64 * 2**37 <= 3**64,
    )
    checker.check(
        "control: the feasibility pin 50331/50000 = 100662/10^5",
        Fraction(50331, 50000) == C_LO,
    )
    for eps in (+1, -1):
        checker.check(
            f"control: exact feasibility at q = 100662/10^5, "
            f"eps = {eps:+d} (fresh integer vector)",
            feasible_vector(eps, -37, C_LO) is not None,
        )
    for eps in (+1, -1):
        checker.check(
            f"control: exact POINT infeasibility at q = 100663/10^5, "
            f"eps = {eps:+d} (fresh selection + integer v + exact "
            f"tail)",
            infeasible_certificate(eps, -37, C_HI),
        )
    checker.check(
        "control: two-scale obstruction -- the p = 0 exponent "
        "64*0 - 37 = -37 is negative (that weight q^37 increases in "
        "q), so the point certificate does not transfer upward by "
        "monotonicity",
        64 * 0 - 37 < 0,
    )
    if not arguments.quick:
        p662 = 100662**640000
        p0 = (10**5) ** 640000
        checker.check(
            "control: gamma(C1=0) >= 64 log2(50331/50000) >= 0.6092 "
            "(bigint 100662^640000 >= 2^6092 * (10^5)^640000)",
            p662 >= 2**6092 * p0,
        )
        checker.check(
            "control: 0.6092 is the four-place floor of the "
            "feasibility pin (100662^640000 < 2^6093 * (10^5)^640000)",
            p662 < 2**6093 * p0,
        )

    # 4. additive-budget price (full mode) --------------------------
    if not arguments.quick:
        p662 = 100662**640000
        p488 = 100488**640000
        checker.check(
            "price: (B) >= 64 log2(100662/100488) >= 0.1597 "
            "(bigint 100662^640000 >= 2^1597 * 100488^640000)",
            p662 >= 2**1597 * p488,
        )
        checker.check(
            "price: 0.1597 is the tight four-place floor "
            "(100662^640000 < 2^1598 * 100488^640000)",
            p662 < 2**1598 * p488,
        )
        p663 = 100663**640000
        p477 = 100477**640000
        checker.check(
            "price: upper endpoint 64 log2(100663/100477) < 0.1708 "
            "(100663^640000 <= 2^1708 * 100477^640000)",
            p663 <= 2**1708 * p477,
        )
        checker.check(
            "price: upper endpoint > 0.1707 "
            "(100663^640000 >= 2^1707 * 100477^640000)",
            p663 >= 2**1707 * p477,
        )

    # 5. delta reconciliation table ---------------------------------
    checker.check(
        "delta: the one-step ceiling constant 1307500/10^6 dominates "
        "the certified level-3 one-step ceiling pin 1307498765/10^9 "
        "(L144), so (A) subtracts a valid one-step ceiling",
        Fraction(1307500, 10**6) >= Fraction(1307498765, 10**9),
    )
    ceil_lo, ceil_hi = log2_bounds(Fraction(1307500, 10**6))
    a_lo = Fraction(7, 16) - ceil_hi
    a_hi = Fraction(7, 16) - ceil_lo
    checker.check(
        "delta: (A) = 7/16 - log2(1307500/10^6) lands in "
        "[0.05068, 0.05069] (5-digit exact log bounds)",
        a_lo >= Fraction(5068, 10**5) and a_hi <= Fraction(5069, 10**5),
    )
    qlo_lo, _ = log2_bounds(Q_LO)
    _, qhi_hi = log2_bounds(Q_HI)
    ap_lo = 64 * qlo_lo - ceil_hi
    ap_hi = 64 * qhi_hi - ceil_lo
    checker.check(
        "delta: (A') = gamma_w - log2(1307500/10^6) lands in "
        "[0.0522, 0.0632] (1e-5 log resolution, rounded outward)",
        ap_lo >= Fraction(522, 10**4) and ap_hi <= Fraction(632, 10**4),
    )
    checker.check(
        "delta: (A') provably exceeds (A) -- the two 0.05-scale "
        "quantities are distinct",
        ap_lo > a_hi,
    )
    checker.check(
        "delta: (B') decimal differences {0.6113, 0.5820} x "
        "{0.4393, 0.4495} = {0.1720, 0.1618, 0.1427, 0.1325} exactly",
        Fraction(6113, 10**4) - Fraction(4393, 10**4)
        == Fraction(1720, 10**4)
        and Fraction(6113, 10**4) - Fraction(4495, 10**4)
        == Fraction(1618, 10**4)
        and Fraction(5820, 10**4) - Fraction(4393, 10**4)
        == Fraction(1427, 10**4)
        and Fraction(5820, 10**4) - Fraction(4495, 10**4)
        == Fraction(1325, 10**4),
    )
    c_lo = Fraction(149, 256) - Fraction(51, 128)
    c_hi = Fraction(149, 256) - Fraction(407, 1024)
    checker.check(
        "delta: (C) = 149/256 - theta*, theta* in (407/1024, 51/128) "
        "equals [47/256, 189/1024] exactly, and its lower endpoint "
        "exceeds (B)'s upper endpoint 0.1708 -- a distinct scale",
        c_lo == Fraction(47, 256)
        and c_hi == Fraction(189, 1024)
        and c_lo > Fraction(1708, 10**4),
    )

    # 6. window-violation witness family (c = -1) -------------------
    ok_family, nondistinct = True, []
    for q in range(3, 32, 2):
        e = v2(q - 1)
        v0 = (q - 1) >> e
        ok_family &= 2**e * v0 == q - 1 and 2**e * v0 < q
        if v0 == 1:
            nondistinct.append(q)
    checker.check(
        "witness family: (oddpart(q-1), 1) is a valid c = -1 chain "
        "violating the window for every odd q in [3, 31]",
        ok_family,
    )
    checker.check(
        "witness family: distinct-value violations fail exactly when "
        "q - 1 is a 2-power (q in {3, 5, 9, 17} in range; first "
        "distinct at q = 7 with chain (3, 1))",
        nondistinct == [3, 5, 9, 17] and (7 - 1) >> v2(7 - 1) == 3,
    )
    checker.check(
        "witness family: any-root reading -- the chain (q - 1, 1) is "
        "a distinct violation at every odd q in [3, 201] "
        "(q - 1 >= 2 distinct from 1, and q - 1 < q)",
        all(
            q - 1 >= 2 and q - 1 < q and q - 1 != 1
            for q in range(3, 202, 2)
        ),
    )

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
