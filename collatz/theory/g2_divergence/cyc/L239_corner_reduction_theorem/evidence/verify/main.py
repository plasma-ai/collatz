#!/usr/bin/env python3
"""V12 independent attack harness for L239 (corner reduction theorem).

Legs (all my own code, no imports from the claim's evidence):
 A. Independent certification of every headline constant via the
    CLASSIC atanh route ln2 = 2 atanh(1/3), ln3 = 2 atanh(1/2) --
    exactly the series path the filed evidence declares it avoids.
    Verifies: Lambda display bracket, sign anchor, floor(x_c),
    2^-73.2505 <= Lambda < 2^-73.2504, 2^79.773 <= x_c < 2^79.774,
    107 < 2^80 Lambda < 108, 6.523 < log2 92 < 6.524.
 B. My own CF layer from my own enclosure: q_42/q_43/p_43/q_44,
    a_44 = 37, a_45 = 4, gcd, consecutive-convergent identity,
    side alternation at 43.
 C. END-TO-END Theorem E* schema test at toy cells (the filed
    evidence checks engine lemmas; it never tests the full iff as a
    set identity). Plus side (Delta > 0): cells (2,1), (8,5).
    Mirrored side: cell (11,7) where the realized 3n-1 17-cycle
    lives. At each cell and each run-count m: exhaustively compare
      LHS = { n in (0, x_c) : C^p(n) = n, word(n) in class(q, m) }
      RHS = { r_V : V in class(q, m), r_V in (0, x_c), C^p(r_V) = r_V }
    as SETS, and empirically verify Part II: for all n in (0, x_c)
    and all V in the class with ell(W(n), V^inf) >= p + t:
    j := (Delta n - c(V))/2^p is an integer with 2^t | j,
    |j| <= Jmax (my certified bound), and t >= tau forces j = 0
    (tau = my computed threshold analogue of the p'+7).
    c(V) is computed by direct affine composition (NOT the page's
    sigma formula), so a convention error in the formula would split.
 D. Twin gate fresh: my own mirrored walker, exhaustive odd minima
    sweep <= 200 finds exactly {1, 5, 17}; per-cycle (A, K, m),
    Delta, c(V), x_d found, ledger product, mirrored window margins
    to my own enclosures.

Exact Fraction/integer arithmetic in every decided comparison.
Exit 0 iff all checks pass.
"""

import sys
from fractions import Fraction
from math import gcd

FAILURES = []


def check(label, ok):
    print(("  [ok] " if ok else "  [FAIL] ") + label)
    if not ok:
        FAILURES.append(label)


QP = 205632218873398596256
PP = 325919355854421968365
Q42 = 127940101513462006853
Q44 = 7736332199829210068325
XC_FLOOR = 1033620155580557955671778


# ---------------------------------------------------------------- leg A

def my_atanh(inv_num, inv_den, terms):
    """Certified (lo, hi) for atanh(inv_num/inv_den) by partial sum +
    geometric tail (works for any 0 < z < 1)."""
    z = Fraction(inv_num, inv_den)
    z2 = z * z
    total, zpow = Fraction(0), z
    for k in range(terms):
        total += zpow / (2 * k + 1)
        zpow *= z2
    tail = zpow / ((2 * terms + 1) * (1 - z2))
    return (total, total + tail)


def my_logs(digits):
    """Classic route: ln2 = 2 atanh(1/3), ln3 = 2 atanh(1/2)."""
    bits = int(digits * 3.33) + 8
    # atanh(1/3): width ~ 9^-T -> T ~ bits/3.17; atanh(1/2): 4^-T
    a3 = my_atanh(1, 3, bits // 3 + 4)
    a2 = my_atanh(1, 2, bits // 2 + 4)
    ln2 = (2 * a3[0], 2 * a3[1])
    ln3 = (2 * a2[0], 2 * a2[1])
    return ln2, ln3


def my_pow2_bracket(x_iv, lo_tenths, hi_tenths, den_pow, scale):
    """Certify 2^(lo/10^den_pow) <= x < 2^(hi/10^den_pow) using my
    own floor/ceil snap at 10^scale and exact integer powering."""
    s = 10 ** scale
    a = (x_iv[0] * s).numerator // (x_iv[0] * s).denominator      # floor
    b = -((-(x_iv[1] * s)).numerator // (x_iv[1] * s).denominator)  # ceil
    if not (0 < a <= b):
        return False
    d = 10 ** den_pow

    def cmp_lower(n_int, e):   # certify n_int/10^scale >= 2^(e/d)
        lhs, rhs = n_int ** d, s ** d
        if e >= 0:
            rhs *= 2 ** e
        else:
            lhs *= 2 ** (-e)
        return lhs >= rhs

    def cmp_upper(n_int, e):   # certify n_int/10^scale < 2^(e/d)
        lhs, rhs = n_int ** d, s ** d
        if e >= 0:
            rhs *= 2 ** e
        else:
            lhs *= 2 ** (-e)
        return lhs < rhs

    return cmp_lower(a, lo_tenths) and cmp_upper(b, hi_tenths)


def leg_a():
    ln2, ln3 = my_logs(170)
    assert ln2[1] - ln2[0] < Fraction(1, 10 ** 165)
    lam = (PP * ln2[0] - QP * ln3[1], PP * ln2[1] - QP * ln3[0])
    check("A1 sign anchor: Lambda > 0 on my classic-route enclosure",
          lam[0] > 0)
    check("A2 Lambda display bracket [8.900755224e-23, 8.900755225e-23]",
          Fraction(8900755224, 10 ** 32) < lam[0]
          and lam[1] < Fraction(8900755225, 10 ** 32))
    check("A3 2^-73.2505 <= Lambda < 2^-73.2504 (my powering)",
          my_pow2_bracket(lam, -732505, -732504, 4, 33))
    x_c = (Fraction(92) / lam[1], Fraction(92) / lam[0])
    check("A4 floor(x_c) = 1033620155580557955671778 (both ends)",
          x_c[0].numerator // x_c[0].denominator == XC_FLOOR
          and x_c[1].numerator // x_c[1].denominator == XC_FLOOR)
    check("A5 2^79.773 <= x_c < 2^79.774 (my powering)",
          my_pow2_bracket(x_c, 79773, 79774, 3, 8))
    fence = (2 ** 80 * lam[0], 2 ** 80 * lam[1])
    check("A6 fence 107 < 2^80 Lambda < 108 (m <= 107 exact)",
          107 < fence[0] and fence[1] < 108)
    check("A7 6.523 < log2 92 < 6.524 and 92 < 2^7, 2^7 > 91",
          2 ** 6523 < 92 ** 1000 < 2 ** 6524 and 92 < 128 > 91)
    return ln2, ln3, lam


# ---------------------------------------------------------------- leg B

def my_cf(lo, hi):
    out = []
    while True:
        fl = lo.numerator // lo.denominator
        fh = hi.numerator // hi.denominator
        if fl != fh:
            return out
        out.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)


def leg_b(ln2, ln3):
    delta = (ln3[0] / ln2[1], ln3[1] / ln2[0])
    qts = my_cf(*delta)
    check(f"B1 my certified quotient chain reaches 46+ (got {len(qts)})",
          len(qts) >= 46)
    ps, qs = [qts[0]], [1]
    pprev, qprev = 1, 0
    for a in qts[1:]:
        ps.append(a * ps[-1] + pprev)
        qs.append(a * qs[-1] + qprev)
        pprev, qprev = ps[-2], qs[-2]
    check("B2 q_43 = q', p_43 = p' from MY continued fraction",
          qs[43] == QP and ps[43] == PP)
    check("B3 q_42, q_44 match pins", qs[42] == Q42 and qs[44] == Q44)
    check("B4 a_44 = 37, a_45 = 4", qts[44] == 37 and qts[45] == 4)
    check("B5 gcd(p', q') = 1 and |p_43 q_42 - p_42 q_43| = 1",
          gcd(PP, QP) == 1 and abs(ps[43] * qs[42] - ps[42] * qs[43]) == 1)
    check("B6 side alternation at 43: p' - q' delta > 0 (upper side)",
          QP * delta[1] - PP < 0)


# ---------------------------------------------------------------- leg C

def step(x, minus):
    """Shortcut step on Q with odd denominator; minus=True is 3n-1."""
    if x.numerator % 2 == 0:
        return x / 2, 0
    return ((3 * x - 1) / 2, 1) if minus else ((3 * x + 1) / 2, 1)


def word_of(x, length, minus=False):
    w = []
    for _ in range(length):
        x, b = step(x, minus)
        w.append(b)
    return w, x


def c_by_composition(word, minus=False):
    """Signed c via direct affine composition x -> (3^v x + s v)/2
    (s = -1 mirrored): after A steps x_A = (3^k x + c_signed)/2^A.
    Independent of the page's sigma formula; on the plus side
    c_signed = c(V), mirrored c_signed = -c(V)."""
    s = -1 if minus else 1
    mul, add = Fraction(1), Fraction(0)
    for v in word:
        if v:
            mul, add = 3 * mul / 2, (3 * add + s) / 2
        else:
            mul, add = mul / 2, add / 2
    k, A = sum(word), len(word)
    assert mul == Fraction(3 ** k, 2 ** A)
    c = add * 2 ** A
    assert c.denominator == 1
    return int(c), k


def cyclic_runs(word):
    n = len(word)
    if all(word):
        return 1
    if not any(word):
        return 0
    shift = next(i for i in range(n) if word[i] == 0)
    rot = word[shift:] + word[:shift]
    runs, i = 0, 0
    while i < n:
        if rot[i]:
            runs += 1
            while i < n and rot[i]:
                i += 1
        else:
            i += 1
    return runs


def words_with(p, q):
    """All words of length p with q ones (only for small p)."""
    out = []
    for bits in range(2 ** p):
        w = [(bits >> i) & 1 for i in range(p)]
        if sum(w) == q:
            out.append(w)
    return out


def toy_cell(label, p, q, minus, ln2, ln3, m_list):
    """End-to-end Theorem E* schema test at cell (p, q)."""
    sign = -1 if minus else 1
    delta_cell = 2 ** p - 3 ** q
    lam = (p * ln2[0] - q * ln3[1], p * ln2[1] - q * ln3[0])
    if minus:
        lam = (-lam[1], -lam[0])          # |Lambda'|
        delta_eff = -delta_cell           # |Delta|
    else:
        delta_eff = delta_cell
    assert lam[0] > 0 and delta_eff > 0
    all_words = words_with(p, q)
    ok_all = True
    for m in m_list:
        x_c = (Fraction(m) / lam[1], Fraction(m) / lam[0])
        ceiling = x_c[0].numerator // x_c[0].denominator  # floor, both ends
        assert ceiling == x_c[1].numerator // x_c[1].denominator
        cls = [w for w in all_words if cyclic_runs(w) == m]
        # LHS: brute-force cycles in the window with the class word
        lhs = set()
        for n in range(1, ceiling + 1):
            w, endv = word_of(Fraction(n), p, minus)
            if endv == n and sum(w) == q and cyclic_runs(w) == m:
                lhs.add(n)
        # RHS: form (d) over the class
        rhs = set()
        jmax_seen = 0
        # certified drift cap: |j| < |Delta| x_c / 2^p
        jcap_frac = Fraction(delta_eff) * x_c[1] / 2 ** p
        jcap = jcap_frac.numerator // jcap_frac.denominator
        if jcap_frac == jcap:
            jcap -= 1
        tau = 0
        while 2 ** tau <= jcap:
            tau += 1
        part2_ok = True
        for w in cls:
            c_val, k = c_by_composition(w, minus)
            # fixed point x = c_signed/Delta uniformly on both sides
            x_fix = Fraction(c_val, delta_cell)
            # class membership (the V_92 analogue): x_fix in (0, x_c)
            if not (0 < x_fix and x_fix < x_c[0]):
                if not (x_fix <= 0 or x_fix > x_c[1]):
                    raise RuntimeError("x_fix vs x_c undecided at toy cell")
                continue
            r_v = (c_val * pow(delta_cell, -1, 2 ** p)) % 2 ** p
            if 0 < r_v <= ceiling:
                wv, endv = word_of(Fraction(r_v), p, minus)
                if endv == r_v:
                    rhs.add(r_v)
            # Part II sweep for this word
            for n in range(1, ceiling + 1):
                # agreement to depth p + tau + 3
                depth = p + tau + 3
                wn, _ = word_of(Fraction(n), depth, minus)
                wx, _ = word_of(x_fix, depth, minus)
                ell = 0
                while ell < depth and wn[ell] == wx[ell]:
                    ell += 1
                if ell < p:
                    continue
                t = min(ell - p, tau + 2)
                _, endn = word_of(Fraction(n), p, minus)
                j = n - endn
                part2_ok &= j == Fraction(delta_cell) * n / 2 ** p - Fraction(c_val, 2 ** p)
                part2_ok &= j.denominator == 1
                j = int(j)
                jmax_seen = max(jmax_seen, abs(j))
                part2_ok &= j % 2 ** t == 0
                part2_ok &= abs(j) <= jcap
                if ell >= p + tau:
                    part2_ok &= j == 0
                part2_ok &= (j == 0) == (Fraction(n) == x_fix)
        check(f"C {label} m={m}: iff as SET equality, LHS={sorted(lhs)} "
              f"== RHS={sorted(rhs)} (window <= {ceiling})", lhs == rhs)
        check(f"C {label} m={m}: Part II schema (|j| <= {jcap}, 2^t | j, "
              f"t >= {tau} forces j = 0; max |j| seen {jmax_seen})",
              part2_ok)
        ok_all &= lhs == rhs and part2_ok
    return ok_all


# ---------------------------------------------------------------- leg D

def twin_cycle_data(seed):
    word, vals, n = [], [], seed
    while True:
        vals.append(n)
        if n % 2:
            word.append(1)
            n = (3 * n - 1) // 2
        else:
            word.append(0)
            n //= 2
        if n == seed:
            return word, vals


def leg_d(ln2, ln3):
    # exhaustive minima sweep <= 200 (my own walker)
    minima = set()
    for start in range(1, 201, 2):
        n, seen = start, set()
        while n not in seen:
            seen.add(n)
            n = (3 * n - 1) // 2 if n % 2 else n // 2
        # walk the cycle from n to find its minimum
        cyc_min, x = n, (3 * n - 1) // 2 if n % 2 else n // 2
        while x != n:
            cyc_min = min(cyc_min, x)
            x = (3 * x - 1) // 2 if x % 2 else x // 2
        minima.add(cyc_min)
    check(f"D1 exhaustive 3n-1 sweep <= 200: cycle minima exactly "
          f"{{1, 5, 17}} (got {sorted(minima)})", minima == {1, 5, 17})
    specs = {1: (1, 1, 1, -1, 1, Fraction(24, 10), Fraction(25, 10)),
             5: (3, 2, 1, -1, 5, Fraction(169, 100), Fraction(171, 100)),
             17: (11, 7, 2, -139, 2363, Fraction(178, 100), Fraction(180, 100))}
    for seed, (A, K, m, dlt, cv, mlo, mhi) in specs.items():
        word, vals = twin_cycle_data(seed)
        c_val, k = c_by_composition(word, minus=True)
        # my c_by_composition returns c with x_A = (3^k x - c)/2^A,
        # i.e. c matches the page's mirrored c(V) up to sign fold:
        got_c = -c_val
        ok = (len(word) == A and k == K and cyclic_runs(word) == m
              and 2 ** A - 3 ** K == dlt and got_c == cv
              and Fraction(-cv, dlt) == seed and min(vals) == seed)
        check(f"D2 twin {seed}: (A,K,m,Delta,c) = "
              f"({A},{K},{m},{dlt},{cv}) all reproduced by my walker", ok)
        lamm = (A * ln2[0] - K * ln3[1], A * ln2[1] - K * ln3[0])
        lamm = (-lamm[1], -lamm[0])
        margin = (Fraction(m, seed) / lamm[1], Fraction(m, seed) / lamm[0])
        check(f"D3 twin {seed}: |Lambda'| < {m}/{seed}, margin in "
              f"[{float(mlo)}, {float(mhi)}]",
              lamm[1] < Fraction(m, seed) and mlo < margin[0]
              and margin[1] < mhi)


def main():
    print("== leg A: independent constants (classic atanh route) ==")
    ln2, ln3, lam = leg_a()
    print("== leg B: my CF layer ==")
    leg_b(ln2, ln3)
    print("== leg C: end-to-end Theorem E* schema at toy cells ==")
    toy_cell("plus (2,1)", 2, 1, False, ln2, ln3, [1])
    toy_cell("plus (8,5)", 8, 5, False, ln2, ln3, [1, 2])
    toy_cell("minus (11,7) [17-cycle cell]", 11, 7, True, ln2, ln3, [1, 2, 3])
    print("== leg D: twin gate, my walker ==")
    leg_d(ln2, ln3)
    if FAILURES:
        print(f"\n{len(FAILURES)} FAILURES")
        return 1
    print("\nALL ATTACK CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
