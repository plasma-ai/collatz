#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13500 (fast height crossings).

The claim rests on Evertse and Ferretti (2013), Theorem 3.1, which this run
does not rerun. It checks the arithmetic around that theorem: the
identities and inequalities on windows of orbits, the determinant step on
chains, the constants of the proof, and the count F(r) behind the constant
A = 95/2. Integer and rational arithmetic is exact; logarithms are taken in
ball arithmetic (python-flint arb, 256 bits), where a comparison counts only
when it is certain for every real number in the balls.

Checks:

1. Constants of the selection and of the size estimates: b = log2(3/2) <
   3/5, the margins of (C2), (S1), (S2), (S3) and (S6) of the proof page,
   the bound 22 on the variation (L3), the bound 1/16 on the truncated
   sum (G3), and 16^q(r) >= 16 * 48 r^2 for the class modulus q(r) =
   1 + ceil(log16(48 r^2)), r = 2..4000.
2. Windows built from prescribed parity words, with shallow runs and long
   gaps absorbed between the kept runs (400 windows, 2 to 7 kept runs, the
   least positive realizer of each word): the hop identity, the toll is
   odd and positive with B 2^o <= 2^G 3^o, the partial sums of Z and their
   2-adic valuations, the total 2^N a_(s-1), the gcd, H s >= 2^N, the
   saving in the form N - log2 a_0 - sum log2 B_i >= D - h_f - b sum o_i,
   the even-step count, the exact three-place product, and the variation
   of the three exponent profiles in the form the proof bounds.
3. Chains of windows whose smallest hop exceeds the largest hop of the
   window before (200 chains, 2 to 6 rows): det Z != 0 and v2(det Z) is
   the reverse-diagonal sum of the prefix-sum valuations.
4. Control, separation dropped: for 200 pairs of two-run windows with
   equal hops, v2(det) exceeds the reverse-diagonal sum in every pair, so
   the valuation argument needs strictly separated hops.
5. Control, integrality dropped: on the rational two-circuit cycles of
   the words 1^k 0 1 0^(n-k-2) (k = 3..80 with n - (k+1) log2 3 >= 1/2),
   the vector cleared of its denominator q has 2^N < (q a_0)(q B_0), so
   the saving (S1) is negative.
6. Real orbits from every odd start below 2^18 (2^14 with --quick): at
   every circuit start d <= h and h' <= h + b d, and no orbit reaches a
   circuit start of 16 times the starting bit height. The lemma is an upper
   bound, so no real fast crossing is tested.
7. The count. With P(s) = (800s+1) 2^(s-1) C(2202s-2, s-1), the count
   N_EF(s) of Theorem 3.1 at n = s, eps = 1/16, R = s+1, D = 1, and
   F(r) = ceil(log16(100 r log2(2r))) + q(r) sum_(s=2..r) (s-1) P(s)^3 N_EF(s):
   ln F(r) < 95 r/2 for r = 2..60 (2..20 with --quick); ln F(r)/r below
   47.44, 43.95, 41.59, 39.94 at r = 2, 3, 4, 5; ln F(2)/2 in
   (47.43, 47.44) and above ln F(r)/r for r = 3..60; the constants of the
   bound used for r >= 6, that bound against g(s) for s = 2..60, and that
   bound at r = 6.

What the run does not check: Theorem 3.1 itself, which is consumed as
published; and the lemma's statement for all orbits, which the proof
establishes. Finite checks accompany the proof and do not replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13500_fast_height_crossing_count/evidence/main.py

Runtime: about 1 s with --quick, about 2 s full.
"""

import random
import sys
from fractions import Fraction
from math import comb, gcd, prod

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

SEED = 13500
# windows and chains of checks 2-4
WINDOWS = 400
CHAINS = 200
PAIRS = 200
# real orbits of check 6: odd starts below 2^ORBIT_BITS
ORBIT_BITS = 18
QUICK_ORBIT_BITS = 14
MAX_STEPS = 5000
# levels r of the count, check 7
COUNT_R = range(2, 61)
QUICK_COUNT_R = range(2, 21)
# the constant of the claim and the constants of the bound for r >= 6
A_CLAIM = fmpq(95, 2)
G0_BOUND = fmpq(54762, 1000)
G1_BOUND = fmpq(29558, 1000)
# the proof page's values of ln F(r)/r at the levels checked by evaluation
SMALL_LEVELS = {2: fmpq(4744, 100), 3: fmpq(4395, 100), 4: fmpq(4159, 100),
                5: fmpq(3994, 100)}


def v2(n: int) -> int:
    """Return the 2-adic valuation of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def vp(n: int, p: int) -> int:
    """Return the p-adic valuation of the nonzero integer n."""
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def realize(word: list[int]) -> int:
    """Return the least positive integer whose orbit has the given parity word."""
    x = 0
    for i, bit in enumerate(word):
        y = x
        for _ in range(i):
            y = step(y)
        if (y & 1) != bit:
            x += 1 << i
    return x if x > 0 else 1 << len(word)


def orbit(x: int, length: int) -> list[int]:
    """Return x, T(x), ..., T^length(x)."""
    out = [x]
    for _ in range(length):
        x = step(x)
        out.append(x)
    return out


def shallow_gap(rng: random.Random, g: int, cap: int) -> list[int]:
    """Return a stretch of g letters, first and last even, inner runs below cap."""
    if g == 1:
        return [0]
    out = [0]
    run = 0
    for _ in range(g - 2):
        bit = rng.randint(0, 1)
        if bit and run + 1 >= cap:
            bit = 0
        run = run + 1 if bit else 0
        out.append(bit)
    return out + [0]


def make_window(
    depths: list[int], gaps: list[list[int]]
) -> tuple[list[int], list[int]]:
    """Return the orbit of the least realizer and the kept run starts."""
    word = [0]
    starts = []
    for i, depth in enumerate(depths):
        starts.append(len(word))
        word += [1] * depth
        word += gaps[i] if i < len(gaps) else [0]
    xs = orbit(realize(word), len(word))
    if [x & 1 for x in xs[: len(word)]] != word:
        raise ArithmeticError("realizer does not follow its word")
    return xs, starts


def window_data(xs: list[int], starts: list[int]) -> dict:
    """Return the exact data of the kept runs starting at the given positions."""
    s = len(starts)
    d = [v2(xs[c] + 1) for c in starts]
    a = [(xs[c] + 1) >> dc for c, dc in zip(starts, d)]
    exits = [c + dc for c, dc in zip(starts, d)]
    G, o, tolls, L, E = [], [], [], [], []
    for i in range(s - 1):
        g = starts[i + 1] - exits[i]
        oi = sum(xs[t] & 1 for t in range(exits[i], starts[i + 1]))
        tolls.append((1 << g) * (xs[starts[i + 1]] + 1) - 3**oi * (xs[exits[i]] + 1))
        G.append(g)
        o.append(oi)
        L.append(g + d[i + 1])
        E.append(d[i] + oi)
    S = [sum(L[:i]) for i in range(s)]
    Z = [3 ** sum(E) * a[0]]
    for i in range(s - 1):
        Z.append((1 << S[i]) * 3 ** sum(E[i + 1 :]) * tolls[i])
    return {"s": s, "d": d, "a": a, "exits": exits, "G": G, "o": o, "B": tolls,
            "L": L, "E": E, "S": S, "N": S[s - 1], "Z": Z, "starts": starts}


def window_holds(xs: list[int], w: dict) -> bool:
    """Return whether every identity and general inequality of a window holds."""
    s, d, a, G, o, tolls = w["s"], w["d"], w["a"], w["G"], w["o"], w["B"]
    L, E, S, N, Z, starts = w["L"], w["E"], w["S"], w["N"], w["Z"], w["starts"]
    ok = all(t & 1 for t in a)
    for i in range(s - 1):
        ok &= (1 << L[i]) * a[i + 1] == 3 ** E[i] * a[i] + tolls[i]
        ok &= (tolls[i] > 0) and (tolls[i] & 1 == 1)
        ok &= tolls[i] * 2 ** o[i] <= 2 ** G[i] * 3 ** o[i]
        ok &= xs[w["exits"][i]] % 2 == 0
    partial = 0
    for i in range(s):
        partial += Z[i]
        ok &= partial == (1 << S[i]) * 3 ** sum(E[i:]) * a[i]
        ok &= v2(partial) == S[i]
    total = sum(Z)
    ok &= total == (1 << N) * a[s - 1]
    g = 0
    for t in Z:
        g = gcd(g, t)
    ok &= (g & 1 == 1) and (a[s - 1] % g == 0)
    height = Fraction(max(Z), g)
    ok &= height * s >= (1 << N)
    D = sum(d)
    odd_between = sum(o)
    z_first = xs[starts[0]]
    tolls_product = prod(tolls)
    # saving: N - log2 a_0 - sum log2 B >= D - log2(z_first + 1) - b sum o
    ok &= (1 << N) * (z_first + 1) * 3**odd_between >= (
        a[0] * tolls_product * 2 ** (D + odd_between)
    )
    # letters from the first kept start to the last kept exit
    segment = xs[starts[0] : w["exits"][s - 1]]
    odd = sum(t & 1 for t in segment)
    even = len(segment) - odd
    ok &= odd == D + odd_between
    ok &= even == sum(G) - odd_between
    ok &= (1 << even) <= (1 << odd) * z_first
    ok &= N == len(segment) - d[0]
    # the three-place product, exactly
    sum_form = [total] + Z[1:]
    numerator = Fraction(1)
    for j in range(s):
        numerator *= Fraction(Z[j], 3 ** vp(Z[j], 3) * 2 ** v2(sum_form[j]))
    norm = Fraction(max(Z), 3 ** min(vp(t, 3) for t in Z))
    ok &= norm >= height
    ok &= numerator / norm**s <= Fraction(a[0] * tolls_product, (1 << N)) / height**s
    # variation at infinity: prod of the larger ratio <= 2^N 3^(sum E) (a_0 prod B)^2
    ratio = Fraction(1)
    for j in range(s - 1):
        ratio *= max(Fraction(Z[j + 1], Z[j]), Fraction(Z[j], Z[j + 1]))
    ok &= ratio <= (1 << N) * 3 ** sum(E) * (a[0] * tolls_product) ** 2
    # variation at 3 and at 2
    v3s = [vp(t, 3) for t in Z]
    tv3 = sum(abs(v3s[j + 1] - v3s[j]) for j in range(s - 1))
    ok &= 3**tv3 <= 3 ** sum(E) * (a[0] * tolls_product) ** 2
    v2s = [v2(t) for t in sum_form]
    ok &= v2s == [N] + S[: s - 1]
    ok &= sum(abs(v2s[j + 1] - v2s[j]) for j in range(s - 1)) <= 2 * N
    return ok


def bareiss(matrix: list[list[int]]) -> int:
    """Return the determinant of an integer matrix by exact elimination."""
    m = [row[:] for row in matrix]
    n = len(m)
    sign = 1
    previous = 1
    for i in range(n - 1):
        if m[i][i] == 0:
            for r in range(i + 1, n):
                if m[r][i] != 0:
                    m[i], m[r] = m[r], m[i]
                    sign = -sign
                    break
            else:
                return 0
        for r in range(i + 1, n):
            for c in range(i + 1, n):
                m[r][c] = (m[r][c] * m[i][i] - m[r][i] * m[i][c]) // previous
        previous = m[i][i]
    return sign * m[n - 1][n - 1]


def chain_row(rng: random.Random, s: int, low: int) -> dict:
    """Return a window of s kept runs whose hops all exceed low."""
    depths = [rng.randint(2, 6)]
    gaps = []
    for _ in range(s - 1):
        hop = rng.randint(low + 2, low + 9)
        nxt = rng.randint(1, hop - 1)
        gaps.append(shallow_gap(rng, hop - nxt, 3))
        depths.append(nxt)
    xs, starts = make_window(depths, gaps)
    w = window_data(xs, starts)
    w["holds"] = window_holds(xs, w)
    return w


def check_constants(checker: Checker) -> None:
    """Check 1: the rational constants of the proof."""
    checker.check("b < 3/5, that is 3^5 < 2^8", 3**5 < 2**8)
    checker.check("14/b > 23 from b < 3/5: 70/3 > 23", Fraction(70, 3) > 23)
    checker.check("D - 3U > (4/5) D when D > 22U: 19/22 > 4/5",
                  Fraction(19, 22) > Fraction(4, 5))
    checker.check("N < 2D + 5U < 3D when D > 22U: 2 + 5/22 < 3",
                  2 + Fraction(5, 22) < 3)
    checker.check("log2 of the sum < 2D + 21U < 3D: 2 + 21/22 < 3",
                  2 + Fraction(21, 22) < 3)
    checker.check("log2 H > D - 3U - U/100 > D/2: 1 - 301/2200 > 1/2",
                  1 - Fraction(301, 2200) > Fraction(1, 2))
    checker.check("log2 H > 18U when D > 22U: (1 - 301/2200) 22 > 18",
                  (1 - Fraction(301, 2200)) * 22 > 18)
    tv_inf = (9 + Fraction(8, 5) * Fraction(23, 22)) * 2
    tv_3 = (6 + Fraction(8, 5) * Fraction(23, 22)) * 2
    checker.check("variation at infinity, at 3 and at 2 below 22",
                  (tv_inf < 22) and (tv_3 < 22) and (6 * 2 < 22))
    checker.check("truncated sum: 1/5 - 3/100 > 1/16",
                  Fraction(1, 5) - Fraction(3, 100) > Fraction(1, 16))
    # a later scale of one class is >= 16^q U; its hops are >= 16^q U / r,
    # which must exceed the earlier window's hops, all below 48 r U
    bad = sum(not (16 ** class_modulus(r) >= 16 * 48 * r * r) for r in range(2, 4001))
    checker.check("class modulus: 16^q(r) >= 16 * 48 r^2 for r = 2..4000", bad == 0,
                  f"{bad} values failed")


def check_windows(checker: Checker, rng: random.Random) -> None:
    """Check 2: identities and general inequalities on prescribed windows."""
    bad = 0
    for _ in range(WINDOWS):
        s = rng.randint(2, 7)
        depths = [rng.randint(4, 14) for _ in range(s)]
        gaps = [shallow_gap(rng, rng.randint(1, 30), 4) for _ in range(s - 1)]
        xs, starts = make_window(depths, gaps)
        w = window_data(xs, starts)
        bad += not ((w["d"] == depths) and window_holds(xs, w))
    checker.check(
        f"{WINDOWS} windows with absorbed shallow runs and gaps up to 30 letters:"
        " identities, saving, even-step count, product, variation",
        bad == 0,
        f"{bad} windows failed",
    )


def check_chains(checker: Checker, rng: random.Random) -> None:
    """Checks 3 and 4: the determinant on separated chains, and its control."""
    bad = 0
    for _ in range(CHAINS):
        s = rng.randint(2, 6)
        rows, valuations, previous_max, ok = [], [], 0, True
        for _ in range(s):
            w = chain_row(rng, s, previous_max)
            ok &= w["holds"] and min(w["L"]) > previous_max
            previous_max = max(w["L"])
            rows.append(w["Z"])
            valuations.append(w["S"])
        det = bareiss(rows)
        reverse = sum(valuations[a][s - 1 - a] for a in range(s))
        bad += not (ok and det != 0 and v2(det) == reverse)
    checker.check(
        f"{CHAINS} chains with separated hops: det != 0 and v2(det) is the"
        " reverse-diagonal sum",
        bad == 0,
        f"{bad} chains failed",
    )
    attained = 0
    for _ in range(PAIRS):
        hop = rng.randint(4, 30)
        rows, valuations = [], []
        for _ in range(2):
            nxt = rng.randint(1, hop - 1)
            depths = [rng.randint(2, 8), nxt]
            xs, starts = make_window(depths, [shallow_gap(rng, hop - nxt, 3)])
            w = window_data(xs, starts)
            rows.append(w["Z"])
            valuations.append(w["S"])
        det = bareiss(rows)
        attained += (det != 0) and (v2(det) == valuations[0][1] + valuations[1][0])
    checker.check(
        f"control: {PAIRS} pairs with equal hops never attain the"
        " reverse-diagonal valuation",
        attained == 0,
        f"{attained} pairs attained it",
    )


def check_rational_family(checker: Checker) -> None:
    """Check 5: the saving is negative on rational cycles cleared of q."""
    log2_3 = arb(3).log() / arb(2).log()
    hits = bad = 0
    for k in range(3, 81):
        K = k + 1
        n = (3**K).bit_length()
        word = [1] * k + [0, 1] + [0] * (n - k - 2)
        delta = (1 << n) - 3**K
        z = Fraction(3 ** (k + 1) - (1 << k), delta)
        x = z
        for bit in word:
            if not (x.denominator & 1 and (x.numerator & 1) == bit):
                raise ArithmeticError(f"word not realized at k = {k}")
            x = (3 * x + 1) / 2 if bit else x / 2
        if x != z:
            raise ArithmeticError(f"no cycle at k = {k}")
        if not bool(n - K * log2_3 >= fmpq(1, 2)):
            continue
        hits += 1
        a0 = (z + 1) / 2**k
        z1 = z
        for bit in word[: k + 1]:
            z1 = (3 * z1 + 1) / 2 if bit else z1 / 2
        # one even letter after the first run, then one odd letter
        gap, depth1 = 1, v2((z1 + 1).numerator)
        q = a0.denominator
        cleared_bank, cleared_toll = a0.numerator, q * ((1 << gap) - 1)
        saving_negative = (1 << (gap + depth1)) < cleared_bank * cleared_toll
        bad += not (v2((z + 1).numerator) == k and depth1 == 1 and saving_negative)
    checker.check(
        f"control: {hits} rational two-circuit cycles cleared of their"
        " denominator have negative saving",
        (hits > 0) and (bad == 0),
        f"{bad} of {hits} failed",
    )


def check_real_orbits(checker: Checker, bits: int) -> None:
    """Check 6: one-circuit bounds and the absence of real crossings."""
    bad = crossings = starts = 0
    for z0 in range(3, 1 << bits, 2):
        top = (z0 + 1) ** 16
        x, previous, steps = z0, None, 0
        while x != 1 and steps < MAX_STEPS:
            if x & 1 and (previous is None or previous % 2 == 0):
                depth = v2(x + 1)
                bad += not ((1 << depth) <= x + 1)
                if previous is not None:
                    # h at this start <= h at the last start + b (its depth)
                    bad += not ((x + 1) * (1 << last_depth)
                                <= (last + 1) * 3**last_depth)
                    bad += not (x + 1 < (last + 1) ** 2)
                crossings += x + 1 >= top
                last, last_depth = x, depth
                starts += 1
            previous = x
            x = step(x)
            steps += 1
    checker.check(
        f"odd starts below 2^{bits}: d <= h and h' <= h + b d at {starts}"
        " circuit starts",
        bad == 0,
        f"{bad} failures",
    )
    checker.check(
        f"odd starts below 2^{bits}: no circuit start reaches 16 times the"
        " starting bit height",
        crossings == 0,
        f"{crossings} crossings",
    )


def log_terms(s: int) -> arb:
    """Return ln of (s-1) P(s)^3 N_EF(s) as a ball."""
    ln2 = arb(2).log()
    profiles = (arb(800 * s + 1).log() + (s - 1) * ln2
                + arb(comb(2202 * s - 2, s - 1)).log())
    eps_inv = 16
    count = (arb(10**9).log() + 2 * s * ln2 + 14 * arb(s).log()
             + 3 * arb(eps_inv).log()
             + (3 * eps_inv * arb(s + 1)).log().log()
             + (eps_inv * arb(3 * (s + 1)).log()).log().log())
    return arb(s - 1).log() + 3 * profiles + count


def ceil_log16(value: arb) -> int:
    """Return ceil(log16(value)) when it is certified."""
    result = (value.log() / arb(16).log()).ceil().unique_fmpz()
    if result is None:
        raise ArithmeticError("ceiling of log16 is not certified")
    return int(result)


def class_modulus(r: int) -> int:
    """Return q(r) = 1 + ceil(log16(48 r^2)), by exact integer comparison."""
    c = 0
    while 16**c < 48 * r * r:
        c += 1
    return 1 + c


def log_count(r: int, terms: dict[int, arb]) -> arb:
    """Return ln F(r) as a ball."""
    small = ceil_log16(100 * arb(r) * (arb(2 * r).log() / arb(2).log()))
    total = sum((terms[s].exp() for s in range(2, r + 1)), arb(0))
    return (small + class_modulus(r) * total).log()


def check_count(checker: Checker, levels: range) -> None:
    """Check 7: ln F(r) < 95 r/2, the value at r = 2, and the bound for r >= 6."""
    terms = {s: log_terms(s) for s in range(2, levels[-1] + 1)}
    logs = {r: log_count(r, terms) for r in levels}
    bad = [r for r in levels if not bool(logs[r] < A_CLAIM * r)]
    checker.check(
        f"ln F(r) < 95 r/2 for r = {levels[0]}..{levels[-1]}",
        not bad,
        f"fails at r = {bad}",
    )
    above = [r for r, value in SMALL_LEVELS.items() if not bool(logs[r] / r < value)]
    checker.check(
        "ln F(r)/r below 47.44, 43.95, 41.59, 39.94 at r = 2, 3, 4, 5",
        not above,
        f"not below at r = {above}",
    )
    at_two = logs[2] / 2
    checker.check(
        "ln F(2)/2 lies in (47.43, 47.44)",
        bool(at_two > fmpq(4743, 100)) and bool(at_two < fmpq(4744, 100)),
        f"computed {at_two}",
    )
    larger = [r for r in levels if r > 2 and not bool(logs[r] / r < at_two)]
    checker.check(
        f"ln F(r)/r < ln F(2)/2 for r = 3..{levels[-1]}",
        not larger,
        f"not below at r = {larger}",
    )
    ln2 = arb(2).log()
    g0 = 3 * arb(fmpq(801, 2)).log() + arb(4096 * 10**9).log() + 2 * arb(48).log()
    g1 = 3 * (arb(4404).log() + 1) + 2 * ln2
    checker.check("3 ln 400.5 + ln(4096 * 10^9) + 2 ln 48 < 54.762",
                  bool(g0 < G0_BOUND))
    checker.check("3 ln(4404 e) + 2 ln 2 < 29.558", bool(g1 < G1_BOUND))
    over = [s for s in terms if not bool(
        terms[s] < G0_BOUND + G1_BOUND * s + 18 * arb(s).log() + 2 * arb(s + 1).log())]
    checker.check(
        f"ln((s-1) P(s)^3 N_EF(s)) < g(s) for s = 2..{levels[-1]}",
        not over,
        f"fails at s = {over}",
    )
    phi6 = (A_CLAIM * 6 - ln2 - G0_BOUND - G1_BOUND * 6 - 20 * arb(6).log()
            - 2 * arb(7).log())
    checker.check("the bound for r >= 6 holds at r = 6 (phi(6) > 0)", bool(phi6 > 0))
    checker.check("q(5) <= 5, where q(r) <= r begins",
                  class_modulus(5) <= 5)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    check_constants(checker)
    check_windows(checker, rng)
    check_chains(checker, rng)
    check_rational_family(checker)
    check_real_orbits(checker, QUICK_ORBIT_BITS if args.quick else ORBIT_BITS)
    check_count(checker, QUICK_COUNT_R if args.quick else COUNT_R)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
