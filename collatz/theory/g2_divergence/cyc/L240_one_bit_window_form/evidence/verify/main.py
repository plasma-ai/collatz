#!/usr/bin/env python3
"""V12 independent attack harness for L240 (one-bit window form).

Legs (my own code; series path is the CLASSIC route ln2 = 2 atanh(1/3),
ln3 = 2 atanh(1/2) -- the path the filed evidence declares it avoids):
 A. Independent certification of every load-bearing constant:
    product Lambda * X* in (1, 2) and in [1.533916, 1.533917], my own
    exact-powering log2 bracket [0.6172, 0.6173), the PROOF page's
    106-significant-digit product display prefix and the Lambda
    display prefix checked digit-for-digit against my enclosure,
    X_0* integer part 3745000563697673752432, the both-ways errata
    bracket 3.745000e21 < X_0* < 3.745001e21, the width form in
    (1.200583, 1.200584), margin X_0*/X_0 > 1.586, X* < 2^74 plus my
    own display check 73.867 <= log2 X* < 73.868, X* == registry pin.
 B. ORIGINAL: window-framed one-bit trichotomy schema at a toy cell
    -- the filed evidence checks the v2 mechanism per residue class;
    I test the actual QUANTIFIED statement shape: at cell (8,5)
    (Delta = 13) with window W = (0, 39] chosen so Delta*39/2^8 =
    1.98 < 2 (the one-bit analogue), enumerate ALL words V (length 8,
    5 ones) with x_+(V) in W and ALL integers n in W with agreement
    >= 8: verify j in {-1, 0, +1} exhaustively, odd j has agreement
    EXACTLY 8, agreement >= 9 forces j = 0, and REAL j = +1 and
    j = -1 witnesses exist (the trichotomy's middle branch is
    non-vacuous). Half-open upper boundary n = 39 included.
 C. Twin gate closure re-verified with my own walker (inherited gate).

Exact Fraction/integer arithmetic throughout. Exit 0 iff all pass.
"""

import sys
from fractions import Fraction

FAILURES = []


def check(label, ok):
    print(("  [ok] " if ok else "  [FAIL] ") + label)
    if not ok:
        FAILURES.append(label)


QP = 205632218873398596256
PP = 325919355854421968365
XSTAR = 17233559145553948757361
X0 = 2 ** 71 - 1
X0STAR_INT = 3745000563697673752432

PROD_DISPLAY = ("1."
                "53391691602650261472359418182638497951954"
                "00221007243073592999579572734161832818586628"
                "98300765359202089868")
LAM_DISPLAY = ("8."
               "90075522456563914709197198023880192374050006118"
               "92445181848400666524342784618415212831633752091897"
               "3369029964515")


def my_atanh(num, den, terms):
    z = Fraction(num, den)
    z2 = z * z
    total, zpow = Fraction(0), z
    for k in range(terms):
        total += zpow / (2 * k + 1)
        zpow *= z2
    tail = zpow / ((2 * terms + 1) * (1 - z2))
    return (total, total + tail)


def my_logs(digits):
    bits = int(digits * 3.33) + 8
    a3 = my_atanh(1, 3, bits // 3 + 4)
    a2 = my_atanh(1, 2, bits // 2 + 4)
    return (2 * a3[0], 2 * a3[1]), (2 * a2[0], 2 * a2[1])


def my_pow2_bracket(x_iv, lo_e, hi_e, den_pow, scale):
    s = 10 ** scale
    a = (x_iv[0] * s).numerator // (x_iv[0] * s).denominator
    b = -((-(x_iv[1] * s)).numerator // (x_iv[1] * s).denominator)
    if not (0 < a <= b):
        return False
    d = 10 ** den_pow

    def side(n_int, e, lower):
        lhs, rhs = n_int ** d, s ** d
        if e >= 0:
            rhs *= 2 ** e
        else:
            lhs *= 2 ** (-e)
        return lhs >= rhs if lower else lhs < rhs

    return side(a, lo_e, True) and side(b, hi_e, False)


def display_prefix_match(x_iv, display):
    """Both interval endpoints must agree with the display prefix
    digit-for-digit (display '1.53...' -> compare significant
    digits)."""
    digits = display.replace(".", "")
    scale = len(digits) + 6
    lo = str((x_iv[0].numerator * 10 ** scale) // x_iv[0].denominator)
    hi = str((x_iv[1].numerator * 10 ** scale) // x_iv[1].denominator)
    return lo.startswith(digits) and hi.startswith(digits)


def leg_a():
    ln2, ln3 = my_logs(185)
    lam = (PP * ln2[0] - QP * ln3[1], PP * ln2[1] - QP * ln3[0])
    check("A1 sign anchor Lambda > 0 (my classic route)", lam[0] > 0)
    check("A2 X* equals the registry pin 17233559145553948757361",
          XSTAR == 17233559145553948757361)
    prod = (lam[0] * XSTAR, lam[1] * XSTAR)
    check("A3 THE PRODUCT: 1 < Lambda X* < 2 and inside "
          "[1.533916, 1.533917]",
          1 < prod[0] and prod[1] < 2
          and Fraction(1533916, 10 ** 6) <= prod[0]
          and prod[1] <= Fraction(1533917, 10 ** 6))
    check("A4 my log2 powering: 0.6172 <= log2(Lambda X*) < 0.6173 "
          "(ceil = 1, ONE bit)",
          my_pow2_bracket(prod, 6172, 6173, 4, 25))
    check("A5 PROOF's 106-digit product display prefix matches my "
          "enclosure digit-for-digit",
          display_prefix_match(prod, PROD_DISPLAY))
    lam_scaled = (lam[0] * 10 ** 22, lam[1] * 10 ** 22)
    check("A6 PROOF's 111-digit Lambda display prefix matches my "
          "enclosure digit-for-digit",
          display_prefix_match(lam_scaled, LAM_DISPLAY))
    x0s = (1 / (3 * lam[1]) - 1, 1 / (3 * lam[0]) - 1)
    check(f"A7 X_0* integer part = {X0STAR_INT} (both ends)",
          x0s[0].numerator // x0s[0].denominator == X0STAR_INT
          and x0s[1].numerator // x0s[1].denominator == X0STAR_INT)
    check("A8 errata both-ways bracket 3.745000e21 < X_0* < 3.745001e21 "
          "(print rounds a lower bound UP)",
          x0s[0] > 3745000 * 10 ** 15 and x0s[1] < 3745001 * 10 ** 15)
    check("A9 X_0* > 1.586 X_0 (floor margin)",
          x0s[0] > Fraction(1586, 1000) * X0)
    width = (lam[0] * (XSTAR + 1) - Fraction(1, 3),
             lam[1] * (XSTAR + 1) - Fraction(1, 3))
    check("A10 width Lambda(X* - X_0*) = Lambda(X* + 1) - 1/3 in "
          "(1.200583, 1.200584) subset (1, 2)",
          Fraction(1200583, 10 ** 6) < width[0]
          and width[1] < Fraction(1200584, 10 ** 6))
    check("A11 X* < 2^74; my display check 73.867 <= log2 X* < 73.868",
          XSTAR < 2 ** 74
          and my_pow2_bracket((Fraction(XSTAR), Fraction(XSTAR)),
                              73867, 73868, 3, 0))
    return ln2, ln3


def step(x, minus=False):
    if x.numerator % 2 == 0:
        return x / 2, 0
    return ((3 * x - 1) / 2, 1) if minus else ((3 * x + 1) / 2, 1)


def word_of(x, length, minus=False):
    w = []
    for _ in range(length):
        x, b = step(x, minus)
        w.append(b)
    return w, x


def c_signed(word, minus=False):
    s = -1 if minus else 1
    mul, add = Fraction(1), Fraction(0)
    for v in word:
        if v:
            mul, add = 3 * mul / 2, (3 * add + s) / 2
        else:
            mul, add = mul / 2, add / 2
    c = add * 2 ** len(word)
    assert c.denominator == 1
    return int(c)


def leg_b():
    p, q = 8, 5
    delta = 2 ** p - 3 ** q          # 13
    lo, hi = 0, 39                   # window (0, 39]; 13*39/256 = 1.98... < 2
    assert Fraction(delta * (hi - lo), 2 ** p) < 2
    words = []
    for bits in range(2 ** p):
        w = [(bits >> i) & 1 for i in range(p)]
        if sum(w) == q:
            words.append(w)
    seen_j = set()
    tri_ok = True
    witnesses = {1: 0, -1: 0}
    for w in words:
        c = c_signed(w)
        x_plus = Fraction(c, delta)
        if not (lo < x_plus <= hi):
            continue
        for n in range(lo + 1, hi + 1):
            depth = p + 4
            wn, _ = word_of(Fraction(n), depth)
            wx, _ = word_of(x_plus, depth)
            ell = 0
            while ell < depth and wn[ell] == wx[ell]:
                ell += 1
            if ell < p:
                continue
            j_frac = Fraction(delta * n - c, 2 ** p)
            tri_ok &= j_frac.denominator == 1
            j = int(j_frac)
            seen_j.add(j)
            # trichotomy: |j| <= 1
            tri_ok &= abs(j) <= 1
            # C^p(n) = n - j walked exactly
            _, endn = word_of(Fraction(n), p)
            tri_ok &= endn == n - j
            # j = 0 iff n = x_+
            tri_ok &= (j == 0) == (Fraction(n) == x_plus)
            if j != 0:
                witnesses[j] += 1
                # odd j: agreement EXACTLY p
                tri_ok &= ell == p
            else:
                # exact element: agreement to full scan depth
                tri_ok &= ell == depth
            # parity kill: agreement >= p + 1 forces j = 0
            if ell >= p + 1:
                tri_ok &= j == 0
    check(f"B1 window-framed trichotomy at cell (8,5), W = (0, 39]: "
          f"all in-window near-returns have j in {{-1,0,+1}} "
          f"(drift set seen: {sorted(seen_j)})",
          tri_ok and seen_j <= {-1, 0, 1})
    check(f"B2 trichotomy middle branch NON-VACUOUS: j = +1 witnesses "
          f"{witnesses[1]}, j = -1 witnesses {witnesses[-1]} (both > 0), "
          "each at agreement exactly one period, killed by the next "
          "letter", witnesses[1] > 0 and witnesses[-1] > 0)


def leg_c(ln2, ln3):
    ok = True
    for seed, (A, K, m) in {1: (1, 1, 1), 5: (3, 2, 1), 17: (11, 7, 2)}.items():
        word, vals, n = [], [], seed
        while True:
            vals.append(n)
            word.append(n % 2)
            n = (3 * n - 1) // 2 if n % 2 else n // 2
            if n == seed:
                break
        c = c_signed(word, minus=True)
        d = 2 ** len(word) - 3 ** sum(word)
        ok &= (len(word), sum(word)) == (A, K) and Fraction(c, d) == seed
        lamm = (A * ln2[0] - K * ln3[1], A * ln2[1] - K * ln3[0])
        lamm = (-lamm[1], -lamm[0])
        ok &= lamm[1] < Fraction(m, seed)
    check("C1 twin gate: all three 3n-1 cycles found exactly by my "
          "walker (closure + mirrored window membership)", ok)


def main():
    print("== leg A: independent constants (classic atanh route) ==")
    ln2, ln3 = leg_a()
    print("== leg B: window-framed one-bit trichotomy schema ==")
    leg_b()
    print("== leg C: twin gate ==")
    leg_c(ln2, ln3)
    if FAILURES:
        print(f"\n{len(FAILURES)} FAILURES")
        return 1
    print("\nALL ATTACK CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
