#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13550 (deepest-half crossing count).

The claim rests on Evertse and Ferretti (2013), Theorem 3.1, and on L328,
which this run does not rerun. It checks the arithmetic around them: the
rule that retains the deepest half of the runs, the identities and
inequalities on windows of orbits, the determinant step, the constants of
the proof, the count F(r) with its bound, and the numbers behind the
thresholds. Integer and rational arithmetic is exact; logarithms are taken
in ball arithmetic (python-flint arb, 256 bits), where a comparison counts
only when it is certain for every real number in the balls.

Checks:

1. Rational constants of Sections 2 to 5 and 7 of the proof page: the
   margins of (C2), (R1), (R2), (S2), (S3), (S6), the bounds 34 and 100 on
   the exponents and their variation, the grid 150 s with its loss 12/600
   against the surplus 19/600, the hop bounds, the class modulus
   q(r) = ceil(log16(276 r^2)) for r = 2..4000, and (log2 3)^4 < 8.
2. The retention rule on 2000 lists of depths (2 to 40 runs): the deepest
   ceil(p/2) hold at least half of the depth, and with any U below W/23
   the retained runs satisfy s <= ceil(r/2), D >= W/2 - U/4 and
   V <= D + U/2. Control: retaining the shallowest ceil(p/2) breaks
   D >= W/2 - U/4 on some lists.
3. Windows of orbits (400 windows, 4 to 12 runs with depths 1 to 14, the
   least positive realizer of each parity word), with the retained runs
   chosen by the rule and every other run, deep or shallow, left in the
   stretches: the hop identity, the toll is odd and positive with
   B 2^o <= 2^G 3^o, the partial sums of Z and their 2-adic valuations,
   the total 2^N a_(s-1), the gcd, H s >= 2^N, the saving in the form
   N - log2 a_0 - sum log2 B_i >= D - h_f - b O, the even-step count, the
   exact three-place product, the variation of the three exponent
   profiles in the form the proof bounds, e_0 <= D + O and O <= V.
   Control: these windows are not fast crossings, and on every one of
   them D - h_f - b O and the saving itself are negative, so the growth
   of (C2) is what gives (R2) and (S1).
4. Families of windows whose smallest hop exceeds the largest hop of the
   window before (200 families, 2 to 6 rows): det Z != 0 and v2(det Z) is
   the reverse-diagonal sum of the prefix-sum valuations. Control: for
   200 pairs of two-run windows with equal hops, v2(det) exceeds that sum
   in every pair.
5. Real orbits from every odd start below 2^16 (2^12 with --quick): at
   every circuit start d <= h and h' <= h + b d, and no orbit reaches a
   circuit start of 16 times the starting bit height. The claim is an
   upper bound, so no real fast crossing is tested.
6. The count. With P(s) = (5100 s + 1) 2^(s-1) C(15002 s - 2, s - 1),
   N_EF(s) = 10^15 4^s s^14 ln(300 (s+1)) ln(100 ln(3 (s+1))) and
   F(r) = ceil(log16(10^4 r log2(2r)))
          + q(r) sum_(s=2..ceil(r/2)) (s-1) P(s)^3 N_EF(s):
   the enclosures of A', A, C, c_g and of the constant for the grid
   300 s; ln((s-1) P(s)^3 N_EF(s)) < g(s) for s = 2..200; q(r) <= r and
   I(r) <= r + 3 for r = 3..4000; ln F(r) < A r + 22 ln r + 81 and
   ln F(r) < 95 r/2 for r = 2..400 (2..60 with --quick); the values at
   r = 3, 4, 5, 6; the largest ln F(r) - A r - 22 ln r; the constant
   80.92; and the comparison with 95 r/2 at r = 6.
7. The thresholds. The numbers of (T1): 2 ln 16 A + 1 < 99,
   22 ln A > 63.16, ln(4 ln 16) < 2.41, 30000/99 > 303,
   23 ln 30000 < 237.2; (T1) and (T2) in their sufficient forms at
   x = T(delta), 2 T(delta), 10 T(delta) for five values of delta; (T1)
   with the exact F(r) at delta = 1, x = T(1) = 30000; for (c2),
   lam_0 - (ln 16)/7 > 0.0644 > 0 > lam_0 - (ln 16)/6 and
   psi(159) > 0 > psi(158) with the exact F(6); for (c3), 2 lam_0 < 1,
   C + 1 < 50, and C + 1/25 < 49 with T(1/25) < 3.17 * 10^6.

What the run does not check: Theorem 3.1 and L328, which are consumed as
stated; and the claim for all orbits, which the proof establishes. Finite
checks accompany the proof and do not replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence/main.py

Runtime: about 1 s, with or without --quick.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from math import comb, gcd, prod

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

SEED = 13550
# lists of depths of check 2, windows of check 3, families and pairs of check 4
LISTS = 2000
WINDOWS = 400
FAMILIES = 200
PAIRS = 200
# real orbits of check 5: odd starts below 2^ORBIT_BITS
ORBIT_BITS = 16
QUICK_ORBIT_BITS = 12
MAX_STEPS = 5000
# levels r of the count, check 6
COUNT_R = range(2, 401)
QUICK_COUNT_R = range(2, 61)
# the constants of the proof page
GRID = 150
EXPONENT_BOUND = 34
VARIATION_BOUND = 100
C_G_BOUND = fmpq(69479, 1000)
MAJORANT_CONSTANT = 81
SMALL_LEVELS = {3: fmpq(11242, 100), 4: fmpq(11271, 100), 5: fmpq(15510, 100),
                6: fmpq(15510, 100)}
LARGEST_GAP = fmpq(3528, 100)
DELTAS = (fmpq(1), fmpq(1, 2), fmpq(1, 10), fmpq(1, 25), fmpq(1, 1000))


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
    power, shift = 1, 0
    for i, bit in enumerate(word):
        # for x in its class modulo 2^i, T^i(x) = (power x + shift) / 2^i
        if (((power * x + shift) >> i) & 1) != bit:
            x += 1 << i
        if bit:
            power, shift = 3 * power, 3 * shift + (1 << i)
    return x if x > 0 else 1 << len(word)


def orbit(x: int, length: int) -> list[int]:
    """Return x, T(x), ..., T^length(x)."""
    out = [x]
    for _ in range(length):
        x = step(x)
        out.append(x)
    return out


def circuits_window(depths: list[int], evens: list[int]) -> tuple[list[int], list[int]]:
    """Return the orbit of the least realizer of the circuits and its run starts."""
    word = [0]
    starts = []
    for depth, even in zip(depths, evens):
        starts.append(len(word))
        word += [1] * depth + [0] * even
    xs = orbit(realize(word), len(word))
    if [x & 1 for x in xs[: len(word)]] != word:
        raise ArithmeticError("realizer does not follow its word")
    return xs, starts


def retain(depths: list[int], level: Fraction, r: int, deepest: bool = True) -> list[int]:
    """Return the indices retained by the rule of Section 2 at the scale U = level."""
    p = len(depths)
    order = sorted(range(p), key=lambda i: (-depths[i] if deepest else depths[i], i))
    chosen = order[: (p + 1) // 2]
    return sorted(i for i in chosen if depths[i] * 4 * r >= level)


def window_data(xs: list[int], starts: list[int]) -> dict:
    """Return the exact data of the retained runs starting at the given positions."""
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
    # saving: N - log2 a_0 - sum log2 B >= D - log2(z_first + 1) - b O
    ok &= (1 << N) * (z_first + 1) * 3**odd_between >= (
        a[0] * tolls_product * 2 ** (D + odd_between)
    )
    # letters from the first retained start to the last retained exit
    segment = xs[starts[0] : w["exits"][s - 1]]
    odd = sum(t & 1 for t in segment)
    even = len(segment) - odd
    ok &= odd == D + odd_between
    ok &= even == sum(G) - odd_between
    ok &= (1 << even) <= (1 << odd) * z_first
    ok &= len(segment) - d[0] == N
    ok &= D + odd_between >= sum(E)
    # the three-place product, exactly
    sum_form = [total, *Z[1:]]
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
    ok &= v2s == [N, *S[: s - 1]]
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


def class_modulus(r: int) -> int:
    """Return q(r) = ceil(log16(276 r^2)), by exact integer comparison."""
    c = 0
    while 16**c < 276 * r * r:
        c += 1
    return c


def check_constants(checker: Checker) -> None:
    """Check 1: the rational constants of the proof."""
    checker.check("b < 3/5, that is 3^5 < 2^8", 3**5 < 2**8)
    checker.check("(C2): 14/b > 70/3 > 23", Fraction(70, 3) > 23)
    bad = sum(not (Fraction((r + 1) // 2, 4 * r) <= Fraction(3, 16)) for r in range(2, 4001))
    checker.check("(R1): ceil(r/2)/(4r) <= 3/16 < 1/4 for r = 2..4000", bad == 0,
                  f"{bad} values failed")
    checker.check("(R1): 23/2 - 1/4 = 45/4", Fraction(23, 2) - Fraction(1, 4) == Fraction(45, 4))
    checker.check(
        "(R2): 2/5 - (23/10)(4/45) = 44/225 > 19/100",
        (Fraction(2, 5) - Fraction(23, 10) * Fraction(4, 45) == Fraction(44, 225))
        and (Fraction(44, 225) > Fraction(19, 100)),
    )
    checker.check("(S2): 4 + 3 (4/45) = 64/15", 4 + 3 * Fraction(4, 45) == Fraction(64, 15))
    checker.check(
        "(S3): 4 + 19 (4/45) = 256/45 < 6",
        (4 + 19 * Fraction(4, 45) == Fraction(256, 45)) and (Fraction(256, 45) < 6),
    )
    checker.check("(S4): (64/15) 16 < 69 and 4 * 69 = 276",
                  (Fraction(64, 15) * 16 < 69) and (4 * 69 == 276))
    checker.check(
        "(S6): 44/225 - 1/225000 > 18/100 and (18/100)(45/4) > 2",
        (Fraction(44, 225) - Fraction(1, 225000) > Fraction(18, 100))
        and (Fraction(18, 100) * Fraction(45, 4) > 2),
    )
    checker.check("(S6): (4/45)/(2 * 10^4) = 1/225000",
                  Fraction(4, 45) / 20000 == Fraction(1, 225000))
    checker.check(
        "exponents: 6/(18/100) < 34 and (19/100)/6 = 19/600",
        (6 / Fraction(18, 100) < EXPONENT_BOUND)
        and (Fraction(19, 100) / 6 == Fraction(19, 600)),
    )
    beta = Fraction(8, 5) * Fraction(92, 45)
    at_inf = 3 * Fraction(64, 15) + beta
    at_3 = beta + 2 * Fraction(64, 15)
    at_2 = 2 * Fraction(64, 15)
    checker.check(
        "(L3): sums 3616/225 < 17, 2656/225 < 12, 128/15 < 9, and 17/(18/100) < 95 < 100",
        (at_inf == Fraction(3616, 225)) and (at_inf < 17)
        and (at_3 == Fraction(2656, 225)) and (at_3 < 12)
        and (at_2 == Fraction(128, 15)) and (at_2 < 9)
        and (17 / Fraction(18, 100) < 95 < VARIATION_BOUND),
    )
    checker.check(
        "(G1): 150 * 34 = 5100 and 150 * 100 + 1 = 15001",
        (GRID * EXPONENT_BOUND == 5100) and (GRID * VARIATION_BOUND + 1 == 15001),
    )
    checker.check(
        "(G3): 19/600 - 3/150 = 7/600 > 1/100",
        (Fraction(19, 600) - Fraction(3, GRID) == Fraction(7, 600))
        and (Fraction(7, 600) > Fraction(1, 100)),
    )
    bad = sum(
        not (16 ** class_modulus(r) >= 276 * r * r > 16 ** (class_modulus(r) - 1))
        for r in range(2, 4001)
    )
    checker.check("class modulus: 16^q(r) >= 276 r^2 > 16^(q(r)-1) for r = 2..4000",
                  bad == 0, f"{bad} values failed")
    checker.check("a crossing takes at least 5 circuits: (8/5)^4 < 8 <= 2^3",
                  Fraction(8, 5) ** 4 < 8)


def check_rule(checker: Checker, rng: random.Random) -> None:
    """Check 2: the retention rule on lists of depths, and its control."""
    bad = broken = 0
    for _ in range(LISTS):
        p = rng.randint(2, 40)
        r = p + rng.randint(0, 5)
        depths = [rng.randint(1, 60) for _ in range(p)]
        whole = sum(depths)
        level = Fraction(whole, 23) * Fraction(rng.randint(1, 99), 100)
        order = sorted(range(p), key=lambda i: (-depths[i], i))
        top = sum(depths[i] for i in order[: (p + 1) // 2])
        kept = retain(depths, level, r)
        retained = sum(depths[i] for i in kept)
        omitted = whole - retained
        ok = 2 * top >= whole
        ok &= len(kept) <= (r + 1) // 2
        ok &= retained >= Fraction(whole, 2) - level / 4
        ok &= omitted <= retained + level / 2
        ok &= all(depths[i] * 4 * r >= level for i in kept)
        bad += not ok
        shallow = retain(depths, level, r, deepest=False)
        broken += sum(depths[i] for i in shallow) < Fraction(whole, 2) - level / 4
    checker.check(
        f"{LISTS} lists of depths: the deepest half holds W/2, s <= ceil(r/2),"
        " D >= W/2 - U/4, V <= D + U/2",
        bad == 0,
        f"{bad} lists failed",
    )
    checker.check(
        "control: retaining the shallowest half breaks D >= W/2 - U/4 on some lists",
        broken > 0,
        f"{broken} lists broken",
    )


def check_windows(checker: Checker, rng: random.Random) -> None:
    """Check 3: identities and general inequalities on windows with omitted runs."""
    bad = negative = no_saving = with_omitted = 0
    for _ in range(WINDOWS):
        p = rng.randint(4, 12)
        depths = [rng.randint(1, 14) for _ in range(p)]
        evens = [rng.randint(1, 6) for _ in range(p)]
        xs, starts = circuits_window(depths, evens)
        W = sum(depths)
        level = Fraction(W, 24)
        kept = retain(depths, level, p)
        w = window_data(xs, [starts[i] for i in kept])
        D = sum(w["d"])
        omitted = sum(w["o"])
        ok = (w["d"] == [depths[i] for i in kept]) and (len(kept) >= 2)
        ok &= window_holds(xs, w)
        # O is the depth of the omitted runs between the first and the last retained
        between = sum(depths[i] for i in range(kept[0], kept[-1]) if i not in kept)
        ok &= (omitted == between) and (omitted <= W - D)
        bad += not ok
        with_omitted += omitted > 0
        # D - h_f - b O < 0, that is 2^(D + O) < (z_f + 1) 3^O
        negative += (1 << (D + omitted)) < (xs[starts[kept[0]]] + 1) * 3**omitted
        # sigma < 0, that is 2^N < a_0 prod B
        no_saving += (1 << w["N"]) < w["a"][0] * prod(w["B"])
    checker.check(
        f"{WINDOWS} windows with the deepest half retained and the other runs omitted:"
        " identities, saving, even-step count, product, variation",
        (bad == 0) and (with_omitted > WINDOWS // 2),
        f"{bad} windows failed, {with_omitted} with omitted runs between",
    )
    checker.check(
        f"control: these {WINDOWS} windows are not fast crossings, and on every one"
        " D - h_f - b O < 0 and the saving sigma < 0",
        (negative == WINDOWS) and (no_saving == WINDOWS),
        f"{negative} with D - h_f - b O < 0, {no_saving} with sigma < 0",
    )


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
    return [*out, 0]


def gapped_window(depths: list[int], gaps: list[list[int]]) -> dict:
    """Return the data of the runs of the given depths separated by the given gaps."""
    word = [0]
    starts = []
    for i, depth in enumerate(depths):
        starts.append(len(word))
        word += [1] * depth
        word += gaps[i] if i < len(gaps) else [0]
    xs = orbit(realize(word), len(word))
    if [x & 1 for x in xs[: len(word)]] != word:
        raise ArithmeticError("realizer does not follow its word")
    w = window_data(xs, starts)
    w["holds"] = (w["d"] == depths) and window_holds(xs, w)
    return w


def family_row(rng: random.Random, s: int, low: int) -> dict:
    """Return a window of s retained runs whose hops all exceed low."""
    depths = [rng.randint(2, 6)]
    gaps = []
    for _ in range(s - 1):
        hop = rng.randint(low + 2, low + 9)
        nxt = rng.randint(1, hop - 1)
        gaps.append(shallow_gap(rng, hop - nxt, 3))
        depths.append(nxt)
    return gapped_window(depths, gaps)


def check_families(checker: Checker, rng: random.Random) -> None:
    """Check 4: the determinant on separated families, and its control."""
    bad = 0
    for _ in range(FAMILIES):
        s = rng.randint(2, 6)
        rows, valuations, previous_max, ok = [], [], 0, True
        for _ in range(s):
            w = family_row(rng, s, previous_max)
            ok &= w["holds"] and min(w["L"]) > previous_max
            previous_max = max(w["L"])
            rows.append(w["Z"])
            valuations.append(w["S"])
        det = bareiss(rows)
        reverse = sum(valuations[a][s - 1 - a] for a in range(s))
        bad += not (ok and det != 0 and v2(det) == reverse)
    checker.check(
        f"{FAMILIES} families with separated hops: det != 0 and v2(det) is the"
        " reverse-diagonal sum",
        bad == 0,
        f"{bad} families failed",
    )
    attained = 0
    for _ in range(PAIRS):
        hop = rng.randint(4, 30)
        rows, valuations = [], []
        for _ in range(2):
            nxt = rng.randint(1, hop - 1)
            w = gapped_window([rng.randint(2, 8), nxt], [shallow_gap(rng, hop - nxt, 3)])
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


def check_real_orbits(checker: Checker, bits: int) -> None:
    """Check 5: one-circuit bounds and the absence of real crossings."""
    bad = crossings = starts = 0
    for z0 in range(3, 1 << bits, 2):
        top = (z0 + 1) ** 16
        x, previous, steps = z0, None, 0
        last, last_depth = z0, 0
        while x != 1 and steps < MAX_STEPS:
            if x & 1 and (previous is None or previous % 2 == 0):
                depth = v2(x + 1)
                bad += not ((1 << depth) <= x + 1)
                if previous is not None:
                    # h at this start <= h at the last start + b (its depth)
                    bad += not ((x + 1) * (1 << last_depth) <= (last + 1) * 3**last_depth)
                    bad += not (x + 1 < (last + 1) ** 2)
                crossings += x + 1 >= top
                last, last_depth = x, depth
                starts += 1
            previous = x
            x = step(x)
            steps += 1
    checker.check(
        f"odd starts below 2^{bits}: d <= h and h' <= h + b d at {starts} circuit starts",
        bad == 0,
        f"{bad} failures",
    )
    checker.check(
        f"odd starts below 2^{bits}: no circuit start reaches 16 times the"
        " starting bit height",
        crossings == 0,
        f"{crossings} crossings",
    )


def log_term(s: int) -> arb:
    """Return ln of (s-1) P(s)^3 N_EF(s) as a ball."""
    ln2 = arb(2).log()
    profiles = (arb(34 * GRID * s + 1).log() + (s - 1) * ln2
                + arb(comb((GRID * VARIATION_BOUND + 2) * s - 2, s - 1)).log())
    count = (15 * arb(10).log() + 2 * s * ln2 + 14 * arb(s).log()
             + arb(300 * (s + 1)).log().log()
             + (100 * arb(3 * (s + 1)).log()).log().log())
    return arb(s - 1).log() + 3 * profiles + count


def small_scales(r: int) -> int:
    """Return I(r) = ceil(log16(10^4 r log2(2r))) when it is certified."""
    value = 10**4 * arb(r) * (arb(2 * r).log() / arb(2).log())
    result = (value.log() / arb(16).log()).ceil().unique_fmpz()
    if result is None:
        raise ArithmeticError("ceiling of log16 is not certified")
    return int(result)


def log_counts(levels: range) -> dict[int, arb]:
    """Return ln F(r) as balls for the given levels."""
    top = (levels[-1] + 1) // 2
    partial = {1: arb(0)}
    for s in range(2, top + 1):
        partial[s] = partial[s - 1] + log_term(s).exp()
    return {r: (small_scales(r) + class_modulus(r) * partial[(r + 1) // 2]).log()
            for r in levels}


def constants() -> dict[str, arb]:
    """Return A', A, C, c_g and the constant of the grid 300 s as balls."""
    ln16 = arb(16).log()
    a_prime = 3 * (arb(2 * (GRID * VARIATION_BOUND + 2)).log() + 1) + arb(4).log()
    coarse = 3 * (arb(2 * (2 * GRID * VARIATION_BOUND + 2)).log() + 1) + arb(4).log()
    c_g = (3 * arb(fmpq(34 * GRID + 1, 2)).log() + 15 * arb(10).log()
           + 2 * arb(300).log())
    return {"a_prime": a_prime, "a": a_prime / 2, "c": a_prime / 2 * ln16,
            "coarse": coarse / 2 * ln16, "c_g": c_g, "ln16": ln16,
            "lam0": (arb(3).log() / arb(2).log()).log()}


def check_count(checker: Checker, levels: range) -> dict[int, arb]:
    """Check 6: the constants, the bound g(s), and ln F(r) against its bounds."""
    k = constants()
    a_prime, a, c, c_g = k["a_prime"], k["a"], k["c"], k["c_g"]
    checker.check(
        "35.3135 < A' < 35.3136, 17.6567 < A < 17.6568, 48.9549 < C < 48.9550",
        bool(a_prime > fmpq(353135, 10000)) and bool(a_prime < fmpq(353136, 10000))
        and bool(a > fmpq(176567, 10000)) and bool(a < fmpq(176568, 10000))
        and bool(c > fmpq(489549, 10000)) and bool(c < fmpq(489550, 10000)),
        f"A' = {a_prime}, A = {a}, C = {c}",
    )
    checker.check("the grid 300 s gives (1/2) ln 16 (3 ln(60004 e) + ln 4) < 51.84",
                  bool(k["coarse"] < fmpq(5184, 100)), f"computed {k['coarse']}")
    checker.check("c_g = 3 ln 2550.5 + 15 ln 10 + 2 ln 300 < 69.479",
                  bool(c_g < C_G_BOUND), f"computed {c_g}")
    top = min(200, levels[-1])
    over = [s for s in range(2, top + 1) if not bool(
        log_term(s) < C_G_BOUND + a_prime * s + 18 * arb(s).log() + 2 * arb(s + 1).log())]
    checker.check(f"ln((s-1) P(s)^3 N_EF(s)) < g(s) for s = 2..{top}", not over,
                  f"fails at s = {over}")
    bad = [r for r in range(3, 4001) if class_modulus(r) > r]
    checker.check("q(r) <= r for r = 3..4000", not bad, f"fails at r = {bad[:5]}")
    checker.check("3.03 + 0.73 ln 5 <= 5 and 1 + log16 276 < 3.03, 2/ln 16 < 0.73",
                  bool(fmpq(303, 100) + fmpq(73, 100) * arb(5).log() <= 5)
                  and bool(1 + arb(276).log() / k["ln16"] < fmpq(303, 100))
                  and bool(2 / k["ln16"] < fmpq(73, 100)))
    bad = [r for r in range(2, 4001) if 2 * 10**4 * r * r > 16 ** (r + 3)]
    checker.check("2 * 10^4 r^2 <= 16^(r+3) for r = 2..4000, so I(r) <= r + 3", not bad,
                  f"fails at r = {bad[:5]}")
    logs = log_counts(levels)
    gaps = {r: logs[r] - a * r - 22 * arb(r).log() for r in levels}
    bad = [r for r in levels if not bool(gaps[r] < MAJORANT_CONSTANT)]
    checker.check(
        f"ln F(r) < A r + 22 ln r + 81 for r = {levels[0]}..{levels[-1]}",
        not bad,
        f"fails at r = {bad}",
    )
    bad = [r for r in levels if not bool(logs[r] < fmpq(95, 2) * r)]
    checker.check(f"ln F(r) < 95 r/2 for r = {levels[0]}..{levels[-1]}", not bad,
                  f"fails at r = {bad}")
    above = [r for r, value in SMALL_LEVELS.items() if not bool(logs[r] < value)]
    checker.check("ln F(r) below 112.42, 112.71, 155.10, 155.10 at r = 3, 4, 5, 6",
                  not above, f"not below at r = {above}")
    checker.check("F(2) = I(2) = 4", (small_scales(2) == 4) and bool(logs[2] < arb(5).log()))
    others = [r for r in levels if r != 3 and not bool(gaps[r] < gaps[3])]
    checker.check(
        f"ln F(r) - A r - 22 ln r is largest at r = 3 on r = {levels[0]}..{levels[-1]},"
        " and below 35.28 there",
        (not others) and bool(gaps[3] < LARGEST_GAP),
        f"larger at r = {others}, value at 3 is {gaps[3]}",
    )
    checker.check(
        "A + c_g - 21 ln 2 + 25/3 < 80.92 < 81",
        bool(a + C_G_BOUND - 21 * arb(2).log() + fmpq(25, 3) < fmpq(8092, 100)),
    )
    checker.check(
        "A r + 22 ln r + 81 < 95 r/2 at r = 6, and 95/2 - A - 22/6 > 0",
        bool(a * 6 + 22 * arb(6).log() + MAJORANT_CONSTANT < fmpq(95, 2) * 6)
        and bool(fmpq(95, 2) - a - fmpq(22, 6) > 0),
    )
    return logs


def threshold(delta: fmpq) -> arb:
    """Return T(delta) = (30000/delta)(1 + ln(1/delta)) as a ball."""
    return 30000 / arb(delta) * (1 - arb(delta).log())


def sufficient_forms(delta: fmpq, x: arb, k: dict[str, arb]) -> bool:
    """Return whether the sufficient forms of (T1) and (T2) hold at x."""
    eta = arb(delta) / (2 * k["ln16"])
    big_b = k["a"] + eta
    t1 = (eta / big_b) * x >= (
        MAJORANT_CONSTANT - 22 * big_b.log() + (2 / eta).log() + 23 * x.log()
    )
    # (T2) in logarithms: ln((2x + 7/2)/ln 16 + 1) <= ln(eta/2) + x - ln x
    t2 = ((2 * x + fmpq(7, 2)) / k["ln16"] + 1).log() <= (eta / 2).log() + x - x.log()
    return bool(t1) and bool(t2)


def check_thresholds(checker: Checker, logs: dict[int, arb]) -> None:
    """Check 7: the numbers of (T1), (T2), (c2) and (c3)."""
    k = constants()
    a, c, ln16, lam0 = k["a"], k["c"], k["ln16"], k["lam0"]
    checker.check(
        "(T1): 2 ln 16 A + 1 < 99, 22 ln A > 63.16, ln(4 ln 16) < 2.41,"
        " 81 - 63.16 + 2.41 = 20.25",
        bool(2 * ln16 * a + 1 < 99) and bool(22 * a.log() > fmpq(6316, 100))
        and bool((4 * ln16).log() < fmpq(241, 100))
        and (MAJORANT_CONSTANT - fmpq(6316, 100) + fmpq(241, 100) == fmpq(2025, 100)),
    )
    checker.check(
        "(T1): 30000/99 > 303, 23 ln 30000 < 237.2, 303 - 237.2 = 65.8 >= 20.25,"
        " 303 - 46 = 257 >= 1, 23 * 99 = 2277 <= 30000",
        (Fraction(30000, 99) > 303) and bool(23 * arb(30000).log() < fmpq(2372, 10))
        and (Fraction(303) - Fraction(2372, 10) == Fraction(658, 10))
        and (Fraction(658, 10) >= Fraction(2025, 100)) and (303 - 46 == 257 >= 1)
        and (23 * 99 == 2277 <= 30000),
    )
    bad = [(delta, mult) for delta in DELTAS for mult in (1, 2, 10)
           if not sufficient_forms(delta, mult * threshold(delta), k)]
    checker.check(
        "(T1) and (T2) in their sufficient forms at x = T, 2T, 10T for"
        " delta = 1, 1/2, 1/10, 1/25, 1/1000",
        not bad,
        f"fails at {bad}",
    )
    # (T1) itself with the exact count at delta = 1, x = T(1) = 30000
    eta = 1 / (2 * ln16)
    quotient = (30000 / (a + eta)).floor().unique_fmpz()
    if quotient is None:
        raise ArithmeticError("floor of x/B is not certified")
    r = int(quotient)
    exact = log_counts(range(r, r + 1))[r]
    checker.check(
        f"(T1) with the exact F(r) at delta = 1, x = 30000, r = {r}:"
        " ln F(r) <= ln(eta/2) + x - ln x",
        bool(exact <= (eta / 2).log() + 30000 - arb(30000).log()),
        f"ln F = {exact}",
    )
    slope = lam0 - ln16 / 7
    checker.check(
        "(c2): lam_0 - (ln 16)/7 > 0.0644 and lam_0 - (ln 16)/6 < 0",
        bool(slope > fmpq(644, 10000)) and bool(lam0 - ln16 / 6 < 0),
        f"slope {slope}",
    )
    count6 = logs[6].exp()

    def psi(x: int) -> arb:
        """Return psi(x) of the proof page as a ball."""
        return slope * arb(x).exp() - 2 * x - fmpq(7, 2) - lam0.log() - ln16 * (1 + count6)

    checker.check("(c2): psi(159) > 0 > psi(158) with the exact F(6)",
                  bool(psi(159) > 0) and bool(psi(158) < 0))
    checker.check("(c2): the derivative of psi is positive from x = 4",
                  bool(slope * arb(4).exp() > 2))
    checker.check(
        "(c3): 2 lam_0 < 1, C + 1 < 50, 3 + 5/e^30000 < e^2",
        bool(2 * lam0 < 1) and bool(c + 1 < 50)
        and bool(3 + 5 * (-arb(30000)).exp() < arb(2).exp()),
    )
    checker.check(
        "(c3): C + 1/25 < 49 and T(1/25) < 3.17 * 10^6",
        bool(c + fmpq(1, 25) < 49) and bool(threshold(fmpq(1, 25)) < 3170000),
        f"T(1/25) = {threshold(fmpq(1, 25))}",
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    check_constants(checker)
    check_rule(checker, rng)
    check_windows(checker, rng)
    check_families(checker, rng)
    check_real_orbits(checker, QUICK_ORBIT_BITS if args.quick else ORBIT_BITS)
    logs = check_count(checker, QUICK_COUNT_R if args.quick else COUNT_R)
    check_thresholds(checker, logs)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
