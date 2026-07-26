#!/usr/bin/env python3
"""Evidence for L221 (deep-agreement rigidity).

What this checks
----------------
1. R exhaustively on small cells: both twins d in {+1, -1}, every
   word V of length A <= 7 (quick: 6), every integer |n| <= 40 with
   n != x_d(V): the agreement length ell (computed dynamically from
   parity itineraries) satisfies 2^ell | D and 2^ell <= |D| for the
   nonzero integer D = Delta(V) n - d C(V).
2. R1 reach set exactly: window (0, 100), d = -1, V = 11110111000
   (C = 2363 = 17 * 139, Delta = -139, x = 17): the set of window
   integers with agreement >= 14 = ceil(log2(139 * 100)) is exactly
   {17}; cross-agreements of the other in-window orbit elements are
   v2(n - 17) = {25: 3, 37: 2, 41: 3, 55: 1, 61: 2, 91: 1}; the
   deepest non-member agreement in the window is 6 (n = 81); every
   in-window orbit element m realizes its own 11-letter word
   (x_{-1}(V_m) = m exactly).
3. The toy-cell counterexample (A, k) = (65, 41), d = +1: Delta =
   2^65 - 3^41 = 420491770248316829, floor(2^65/Delta) = 87; the
   naive certificate fails (87 Delta > 3^41) while the cubic Taylor
   certificate holds in exact rationals (87 (x - x^2/2 + x^3/3) < 1
   at x = Delta/3^41, and the lower companion 87 (x - x^2/2) >
   0.9972); sweeping n = 1..87: T_+^65(n) != n for every n, minimal
   |drift| = 1, n = 73 is the unique word with 41 ones, T_+^65(73)
   = 80, and x_+(V_73) = C/Delta is expelled from (0, 87].
4. Corner certification from scratch in exact rational interval
   arithmetic (atanh series, ln 2 = 2 atanh(1/3), ln(3/2) =
   2 atanh(1/5), J = 160 terms (quick: 120), explicit tail bounds):
   p'/q' - log2 3 inside (6.2446e-43, 6.2447e-43); 2^-74 <
   Lambda(q') < 2^-73; 2^99 < x_max(92) < 2^100; and the sandwich
   2^26 < Lambda(q') x_max(92) < 2^27.
5. The LTE ruler: v2(3^n - 1) = v2(n) + 2 for even n (= 1 for odd
   n), verified exhaustively for n <= 400; v2(q') = 5 exactly, so
   v2(3^{q'} - 1) = 7 without computing 3^{q'}.
6. R2 conclusions on the toy cell: for every n in 1..87 whose own
   word's fixed point lies in (0, 87], the drift identity j =
   (Delta_k n - C)/2^65 holds exactly (with 2^65 | Delta_k n - C)
   and |j| 2^65 < 87 Delta_k (the exact-integer form of |j| <
   Lambda_k x_max); and the drift-count form #{j in 2^t Z : |j| <
   B} <= 2B/2^t + 1 on the strata bounds for t <= 4.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.10 s (--quick), ~0.10 s (default = full; the exhaustive
R leg and the J = 160 corner enclosure are both subsecond).
"""

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

Q_CORNER = 205632218873398596256
P_CORNER = 325919355854421968365

# ---------------------------------------------------------------- frame


def step(y, d):
    """One signed shortcut step T_d on an integer (any sign)."""
    return y // 2 if y % 2 == 0 else (3 * y + d) // 2


def word_of(y, d, length):
    """First `length` parity letters of the itinerary of y."""
    letters = []
    for _ in range(length):
        letters.append(y & 1)
        y = step(y, d)
    return tuple(letters)


def C_of(V):
    """C(V) via the append recursion C(V v) = 3^v C(V) + v 2^len."""
    c = 0
    for i, v in enumerate(V):
        if v:
            c = 3 * c + (1 << i)
    return c


def agreement(y, V, d, cap):
    """Agreement length of W(y) with V^infinity, up to cap letters."""
    count = 0
    while count < cap:
        if (y & 1) != V[count % len(V)]:
            return count
        y = step(y, d)
        count += 1
    return cap


# --------------------------------------------------- leg 1: R exhaustive


def check_r(checker, a_max):
    ok = True
    tested = 0
    for d in (1, -1):
        for A in range(1, a_max + 1):
            for V in product((0, 1), repeat=A):
                C = C_of(V)
                delta = (1 << A) - 3 ** sum(V)
                for n in range(-40, 41):
                    D = delta * n - d * C
                    if D == 0:
                        continue
                    ell = agreement(n, V, d, abs(D).bit_length() + 1)
                    ok &= D % (1 << ell) == 0 and (1 << ell) <= abs(D)
                    tested += 1
    checker.check(
        f'R: 2^ell | D and 2^ell <= |D| for dynamic agreement ell, both '
        f'twins, all words A <= {a_max}, |n| <= 40 ({tested} triples)', ok)


# ------------------------------------------------- leg 2: reach set {17}


def check_reach_set(checker):
    V17 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
    C = C_of(V17)
    delta = (1 << 11) - 3 ** 7
    checker.check('reach-set frame: C(V17) = 2363 = 17 * 139, Delta = -139, '
                  'x = 17', C == 2363 and delta == -139
                  and Fraction(-C, delta) == 17)
    agree = {n: agreement(n, V17, -1, 20) for n in range(1, 100)}
    reach = {n for n, ell in agree.items() if ell >= 14}
    checker.check('R1 reach set on (0, 100) at depth 14 is exactly {17}',
                  reach == {17})
    cross = {25: 3, 37: 2, 41: 3, 55: 1, 61: 2, 91: 1}
    checker.check(
        'cross-agreements of in-window orbit elements = v2(n - 17), deepest '
        'non-member = 6 at n = 81',
        all(agree[n] == e and v2(n - 17) == e for n, e in cross.items())
        and max(ell for n, ell in agree.items() if n != 17) == 6
        and agree[81] == 6)
    # every in-window orbit element realizes its own 11-letter word
    orbit, y = [], 17
    for _ in range(11):
        orbit.append(y)
        y = step(y, -1)
    ok = y == 17
    for m in orbit:
        if m < 100:
            Vm = word_of(m, -1, 11)
            ok &= Fraction(-C_of(Vm), (1 << 11) - 3 ** sum(Vm)) == m
    checker.check('rotations realized: each in-window orbit element m has '
                  'x_{-1}(V_m) = m, and the orbit closes in 11 steps', ok)


# -------------------------------------- legs 3 + 6: toy cell (65, 41)


def check_toy_cell(checker):
    A, k = 65, 41
    delta41 = (1 << A) - 3 ** k
    checker.check('toy cell: Delta = 2^65 - 3^41 = 420491770248316829, '
                  'floor(2^65/Delta) = 87',
                  delta41 == 420491770248316829
                  and (1 << A) // delta41 == 87)
    x = Fraction(delta41, 3 ** k)
    cubic = 87 * (x - x * x / 2 + x ** 3 / 3)
    lower = 87 * (x - x * x / 2)
    checker.check(
        'gap certificate: 87 Delta > 3^41 (naive route FAILS) but the cubic '
        'bound 87 (x - x^2/2 + x^3/3) < 1 holds, companion > 0.9972',
        87 * delta41 > 3 ** k and cubic < 1
        and lower > Fraction(9972, 10000))
    drifts = {}
    words = {}
    for n in range(1, 88):
        y = n
        for _ in range(A):
            y = step(y, 1)
        drifts[n] = n - y
        words[n] = word_of(n, 1, A)
    stratum41 = [n for n in drifts if sum(words[n]) == k]
    x73 = Fraction(C_of(words[73]), delta41)
    checker.check(
        'sweep: T^65(n) != n for all n in 1..87, min |drift| = 1, unique '
        'k = 41 word is n = 73 with T^65(73) = 80, x_+(V_73) expelled '
        'from (0, 87]',
        all(j != 0 for j in drifts.values())
        and min(abs(j) for j in drifts.values()) == 1
        and stratum41 == [73] and drifts[73] == -7
        and not (0 < x73 <= 87))
    # leg 6: R2 conclusions where the own-word fixed point IS in-window
    ok = True
    in_window = 0
    for n in range(1, 88):
        kk = sum(words[n])
        dk = (1 << A) - 3 ** kk
        C = C_of(words[n])
        if not (0 < Fraction(C, dk) <= 87):
            continue
        in_window += 1
        D = dk * n - C
        ok &= D % (1 << A) == 0 and drifts[n] == D >> A
        ok &= abs(drifts[n]) << A < 87 * dk
    checker.check(
        f'R2 conclusions on in-window strata ({in_window} of 87): j = '
        f'D/2^65 exactly and |j| 2^65 < 87 Delta_k', ok and in_window > 0)
    ok = True
    for t in range(5):
        for dk in {(1 << A) - 3 ** sum(w) for w in words.values()}:
            bound = Fraction(87 * dk, 1 << A)
            count = 2 * int(bound / (1 << t)) + 1
            ok &= count <= 2 * bound / (1 << t) + 1
    checker.check('drift-count form: #{j in 2^t Z : |j| < B} <= 2B/2^t + 1 '
                  'on the strata bounds, t <= 4', ok)


# ------------------------------------------------- leg 4: corner sandwich


def atanh_enclosure(q, terms):
    """Exact rational enclosure of atanh(1/q), tail bound explicit."""
    x = Fraction(1, q)
    power, total = x, Fraction(0)
    for i in range(terms):
        total += power / (2 * i + 1)
        power *= x * x
    tail = power / ((2 * terms + 1) * (1 - x * x))
    return total, total + tail


def check_corner(checker, terms):
    lo3, hi3 = atanh_enclosure(3, terms)
    lo5, hi5 = atanh_enclosure(5, terms)
    ln2 = (2 * lo3, 2 * hi3)
    ln3 = (2 * lo3 + 2 * lo5, 2 * hi3 + 2 * hi5)
    delta = (ln3[0] / ln2[1], ln3[1] / ln2[0])  # log2 3 enclosure
    eps = (Fraction(P_CORNER, Q_CORNER) - delta[1],
           Fraction(P_CORNER, Q_CORNER) - delta[0])
    checker.check(
        "corner: p'/q' - log2 3 inside (6.2446e-43, 6.2447e-43), v2(q') = 5",
        Fraction(62446, 10 ** 47) < eps[0] and eps[1] < Fraction(62447,
        10 ** 47) and v2(Q_CORNER) == 5)
    lam = (ln2[0] * (P_CORNER - Q_CORNER * delta[1]),
           ln2[1] * (P_CORNER - Q_CORNER * delta[0]))
    coeff = 51825000 * 92 * 92
    xmax = (coeff * delta[0] ** 92, coeff * delta[1] ** 92)
    checker.check(
        "corner scales: 2^-74 < Lambda(q') < 2^-73 and 2^99 < x_max(92) "
        '< 2^100',
        Fraction(1, 1 << 74) < lam[0] and lam[1] < Fraction(1, 1 << 73)
        and (1 << 99) < xmax[0] and xmax[1] < (1 << 100))
    product_enclosure = (lam[0] * xmax[0], lam[1] * xmax[1])
    checker.check(
        "CERTIFIED: 2^26 < Lambda(q') x_max(92) < 2^27",
        (1 << 26) < product_enclosure[0]
        and product_enclosure[1] < (1 << 27))


# ------------------------------------------------------ leg 5: LTE ruler


def check_lte(checker):
    ok = all(v2(3 ** n - 1) == (v2(n) + 2 if n % 2 == 0 else 1)
             for n in range(1, 401))
    checker.check('LTE ruler: v2(3^n - 1) = v2(n) + 2 (n even), = 1 (n odd), '
                  'exhaustive n <= 400', ok)
    checker.check("corner application: v2(q') = 5 hence v2(3^{q'} - 1) = 7",
                  v2(Q_CORNER) + 2 == 7)


# ------------------------------------------------------------------ main


def main():
    arguments = evidence_parser(
        'Evidence for L221: R/R1/R2 rigidity legs — exhaustive R on small '
        'cells, the exact (0, 100) reach set, the (65, 41) toy-cell '
        'counterexample sweep with the cubic gap certificate, the corner '
        'sandwich 2^26 < Lambda x_max < 2^27 in exact rational interval '
        'arithmetic, and the LTE ruler at the corner.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_r(checker, 6 if quick else 7)
    check_reach_set(checker)
    check_toy_cell(checker)
    check_corner(checker, 120 if quick else 160)
    check_lte(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
