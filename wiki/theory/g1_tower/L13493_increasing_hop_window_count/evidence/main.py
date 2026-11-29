#!/usr/bin/env python3
"""Exact and certified checks of the steps in the proof of L13493.

The claim bounds the length of a sequence of admissible windows of k hops
whose hop lengths increase strictly in every position. Its proof rests on
a published theorem (Evertse and Ferretti 2013, Theorem 3.1), which this
run does not rerun, and on elementary steps, which it checks. Integer and
rational arithmetic is exact; real comparisons use ball arithmetic
(python-flint arb, 256 bits, 512 bits in part E) and count only when they
are certain for every real number in the balls.

Checks, by part (the proof page's sections are named in brackets):

A. The numeric inequalities of the count, for n = 2..4000 (2..400 with
   --quick):
   1. profiles at one place [section 7]: the exact count bound
      (2400n+1) 2^(n-1) C(7202n-1, n-1) for integer sequences with first
      entry in 0..2400n and total variation at most 7201n is at most
      (2400n+1) 2^n C(7203n, n), and that is below e^(16n);
   2. the count of Theorem 3.1 at the parameters used [section 8],
      C(n) = 10^9 2^(2n) n^14 200^3 ln(600(n+1)) ln(200 ln(3(n+1))),
      is below e^(50n), with the steps of the proof page's induction;
   3. one displayed inequality of the source at these parameters: its
      Theorem 2.1 count with R replaced by 6(n+1)^2 and delta replaced by
      eps/(n+eps) is at most C(n) (journal p533); this is not a check of
      the source's proof;
   4. the final bound [section 10]: ln k + 98(k+1) < 1000 k;
   5. the height cutoff [section 8]:
      1000 n log2(2n) - log2 n > 200 n log2 n;
   6. the constants of sections 1 and 4 to 7, and of the case k = 1
      [section 11].
B. Windows built from prescribed parity words (k = 1..7; 400 windows, 100
   with --quick; about half obey the gap rule) [sections 2 to 6]: the hop
   identity with a positive odd toll, the toll bounds, the letter count
   D <= N + d_0, the prefix identity and its 2-adic valuations, both
   height bounds, the exact three-place product
   2^(-N) prod out(x_j) H^(-n) and its bound 2^(-N) m_0 prod A_i H^(-n),
   and the three variation bounds before division by log2 H, in exact
   integer form. With the gap rule: the toll budget, and for k = 1 the
   bound N < 40 h. Control: some window without the gap rule breaks the
   toll budget.
C. Chains of windows with strictly increasing hops (300 chains, 80 with
   --quick; dimension n = 2..7; about 40% several windows on one orbit)
   [section 9]: the determinant equals that of the prefix sums, is
   nonzero, and has 2-adic valuation equal to the reverse-diagonal sum;
   for n <= 6 every permutation is enumerated and the reverse one is the
   unique minimum. Control: two windows of the cycle {1, 2}, whose hops
   are equal, have the same vector.
E. Windows on the cycle {1, 2} with k = 50, 60, 100, 200, 400 (50 and
   100 with --quick). They obey the gap rule and N >= 100 h but not
   N >= 1000 n log2(2n). On them [sections 4 to 7]: both height bounds,
   the product inequality (M), the range [0, 4] of the local exponents,
   the variation bound 12 and the grid sum of (G3), in ball arithmetic.

No window with k >= 2 that satisfies all three conditions is produced:
the least start of a prescribed parity word has a height about the
length of the word, far above N/100. The claim is an upper bound and its
proof needs no example; the checks test the proof's steps on windows
that satisfy some of the conditions. The published theorem is not rerun,
and these finite checks accompany the proof without replacing it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py

Runtime: about 10 s full, under 2 s with --quick.
"""

import itertools
import random
import sys
from fractions import Fraction
from math import comb, gcd, prod

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

# range of n in the numeric checks of part A
FULL_N = 4000
QUICK_N = 400
# constructed windows (part B) and chains (part C)
FULL_WINDOWS = 400
QUICK_WINDOWS = 100
FULL_CHAINS = 300
QUICK_CHAINS = 80
# hop counts of the windows on the cycle {1, 2} (part E)
FULL_CYCLE_K = (50, 60, 100, 200, 400)
QUICK_CYCLE_K = (50, 100)
SEED = 13493


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def vp(n: int, p: int) -> int:
    """Return the p-adic valuation of a nonzero integer."""
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def outside(n: int) -> int:
    """Return the part of a positive integer prime to 6."""
    odd = n >> v2(n)
    return odd // 3 ** vp(odd, 3)


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def realize(word: list[int]) -> int:
    """Return the least positive integer whose parity word starts with word.

    Adding 2^i to a start leaves its first i parities unchanged and adds
    3^(number of odd letters among them) to its i-th iterate.
    """
    start, current, odd = 0, 0, 0
    for i, bit in enumerate(word):
        if (current & 1) != bit:
            start += 1 << i
            current += 3**odd
        current = step(current)
        odd += bit
    return start if start else 1 << len(word)


def orbit(x: int, length: int) -> list[int]:
    """Return x_0, ..., x_length of the orbit of x."""
    out = [x]
    for _ in range(length):
        x = step(x)
        out.append(x)
    return out


def is_anchor(xs: list[int], c: int) -> bool:
    """Return whether time c starts a maximal run of odd values."""
    return bool(xs[c] & 1) and (c == 0 or xs[c - 1] % 2 == 0)


def window_data(xs: list[int], cs: list[int]) -> dict:
    """Return the exact data of the window with anchors cs on the orbit xs."""
    k = len(cs) - 1
    d = [v2(xs[c] + 1) for c in cs]
    m = [(xs[c] + 1) >> dd for c, dd in zip(cs, d)]
    gaps, odds, tolls, hops, dees = [], [], [], [], []
    for i in range(k):
        exit_time = cs[i] + d[i]
        g = cs[i + 1] - exit_time
        o = sum(xs[t] & 1 for t in range(exit_time, cs[i + 1]))
        # the toll by the recursion of section 2: an even value adds 2^s,
        # an odd value multiplies by 3
        toll = 0
        for s, t in enumerate(range(exit_time, cs[i + 1])):
            toll = 3 * toll if xs[t] & 1 else toll + (1 << s)
        gaps.append(g)
        odds.append(o)
        tolls.append(toll)
        hops.append(g + d[i + 1])
        dees.append(d[i] + o)
    s = [sum(hops[:i]) for i in range(k + 1)]
    total_d = sum(dees)
    z = [3**total_d * m[0]]
    for i in range(k):
        z.append((1 << s[i]) * 3 ** sum(dees[i + 1 :]) * tolls[i])
    return {
        "k": k, "d": d, "m": m, "G": gaps, "o": odds, "A": tolls,
        "K": hops, "D": dees, "S": s, "N": s[k], "Dtot": total_d, "z": z,
        "x0": xs[cs[0]], "anchors": all(is_anchor(xs, c) for c in cs),
    }


def window_checks(w: dict) -> dict[str, bool]:
    """Return the outcome of every exact per-window check of part B."""
    k, d, m, gaps, odds = w["k"], w["d"], w["m"], w["G"], w["o"]
    tolls, hops, dees, s, n_tot, z = (
        w["A"], w["K"], w["D"], w["S"], w["N"], w["z"])
    n = k + 1
    out = {"anchors": w["anchors"] and all(g >= 1 for g in gaps)}
    # (T1) and the toll facts: A odd, positive, A / 2^G <= (3/2)^o <= 3^G
    out["hop identity"] = all(
        (1 << hops[i]) * m[i + 1] == 3 ** dees[i] * m[i] + tolls[i]
        for i in range(k))
    out["toll odd positive"] = all(a > 0 and a & 1 for a in tolls)
    out["toll bound"] = all(
        tolls[i] * 2 ** odds[i] <= 2 ** gaps[i] * 3 ** odds[i]
        and tolls[i] <= 3 ** gaps[i] for i in range(k))
    # (T4) letter count
    out["letter count"] = w["Dtot"] <= n_tot + d[0]
    # (P) prefix identity and valuations
    ok, pref = True, 0
    for i in range(k + 1):
        pref += z[i]
        ok &= pref == (1 << s[i]) * 3 ** sum(dees[i:]) * m[i]
        ok &= v2(pref) == s[i]
    out["prefix identity"] = ok and sum(z) == (1 << n_tot) * m[k]
    # (H): gcd odd, H n >= 2^N, sum z <= 3^(N + d_0) m_0
    g = 0
    for value in z:
        g = gcd(g, value)
    x = [value // g for value in z]
    height = max(x)
    out["height bounds"] = (
        bool(g & 1) and height * n >= 1 << n_tot
        and sum(z) <= 3 ** (n_tot + d[0]) * m[0])
    # (M): the exact three-place product with the forms of section 5
    numerator = Fraction(prod(x))
    numerator /= 3 ** sum(vp(t, 3) for t in x)
    numerator /= 2 ** (v2(sum(x)) + sum(v2(t) for t in x[1:]))
    norm = height * Fraction(1, 2 ** min(v2(t) for t in x)) \
        * Fraction(1, 3 ** min(vp(t, 3) for t in x))
    product = numerator / norm**n
    exact = Fraction(prod(outside(t) for t in x), (1 << n_tot) * height**n)
    weights = [m[0]] + tolls
    out["three-place product"] = (
        product == exact
        and all(outside(t) <= wt for t, wt in zip(x, weights))
        and product <= Fraction(m[0] * prod(tolls), (1 << n_tot) * height**n))
    # (V) the three variation bounds before division by log2 H
    weight = prod(weights)
    big = prod(max(z[j], z[j + 1]) for j in range(k))
    small = prod(min(z[j], z[j + 1]) for j in range(k))
    tv_inf = big <= (1 << n_tot) * 3 ** w["Dtot"] * weight**2 * small
    ternary = [vp(t, 3) for t in z]
    tv_3 = sum(abs(ternary[j + 1] - ternary[j]) for j in range(k)) <= (
        w["Dtot"] + 2 * sum(vp(wt, 3) for wt in weights))
    binary = [v2(sum(z))] + [v2(t) for t in z[1:]]
    tv_2 = binary == [n_tot] + s[:k] and sum(
        abs(binary[j + 1] - binary[j]) for j in range(k)) <= 2 * n_tot
    out["variation"] = tv_inf and tv_3 and tv_2
    return out


def gap_rule(w: dict) -> bool:
    """Return whether 2 G_i < 3 d_(i+1) for every hop."""
    return all(2 * w["G"][i] < 3 * w["d"][i + 1] for i in range(w["k"]))


def toll_budget(w: dict) -> bool:
    """Return whether sum log2 A_i < (3/5) log2(3) N, in exact form."""
    return prod(w["A"]) ** 5 < 3 ** (3 * w["N"])


def random_gap(rng: random.Random, g: int, density: float = 0.5) -> list[int]:
    """Return a stretch word of length g that starts and ends even.

    Each inner letter is odd with probability density.
    """
    if g == 1:
        return [0]
    return [0] + [int(rng.random() < density) for _ in range(g - 2)] + [0]


def make_window(depths: list[int], gaps: list[list[int]]) -> tuple[list[int], list[int]]:
    """Return the orbit and anchors of the word 0 1^d_0 gap_0 ... 1^d_k 0."""
    word = [0]
    cs = []
    for i, depth in enumerate(depths):
        cs.append(len(word))
        word += [1] * depth
        word += gaps[i] if i < len(gaps) else [0]
    xs = orbit(realize(word), len(word))
    return xs, cs


def part_a(checker: Checker, top: int) -> None:
    """Check the numeric inequalities of the count for n = 2..top."""
    eps = fmpq(1, 200)
    worst_profile = worst_count = worst_source = arb(0)
    bad = {"profile": 0, "count": 0, "source": 0, "chain": 0, "cutoff": 0,
           "ratio": 0}
    ln2 = arb(2).log()
    for n in range(2, top + 1):
        k = n - 1
        exact = (2400 * n + 1) * 2 ** (n - 1) * comb(7202 * n - 1, n - 1)
        bound = (2400 * n + 1) * 2**n * comb(7203 * n, n)
        ln_bound = arb(bound).log()
        bad["profile"] += not (exact <= bound and ln_bound < 16 * n)
        worst_profile = max(worst_profile, ln_bound / n)
        # the count (3.10) at K = Q, R = n + 1, D = 1, eps = 1/200
        ln_count = (arb(10**9).log() + 2 * n * ln2 + 14 * arb(n).log()
                    + 3 * arb(200).log() + arb(600 * (n + 1)).log().log()
                    + (200 * arb(3 * (n + 1)).log()).log().log())
        bad["count"] += not (ln_count < 50 * n)
        worst_count = max(worst_count, ln_count / n)
        # the source's comparison on p533 at these parameters
        lift = 1 + n / arb(eps)
        rr = arb(6 * (n + 1) ** 2)
        ln_source = (arb(10**6).log() + 2 * n * ln2 + 10 * arb(n).log()
                     + 3 * lift.log() + (3 * rr * lift).log().log()
                     + (lift * (3 * rr).log()).log().log())
        bad["source"] += not (ln_source <= ln_count)
        worst_source = max(worst_source, ln_source / ln_count)
        # the induction step of the proof page: the two logarithm ratios
        step_ok = (arb(600 * (n + 2)).log() <= 2 * arb(600 * (n + 1)).log()) and (
            (200 * arb(3 * (n + 2)).log()).log()
            <= 2 * (200 * arb(3 * (n + 1)).log()).log())
        bad["ratio"] += not step_ok
        # the final bound and the height cutoff
        bad["chain"] += not (arb(k).log() + 98 * (k + 1) < 1000 * k)
        log2n = arb(n).log() / ln2
        bad["cutoff"] += not (
            1000 * n * (arb(2 * n).log() / ln2) - log2n > 200 * n * log2n)
    scope = f"n = 2..{top}"
    checker.check(
        f"A1 profiles at one place: exact count <= (2400n+1) 2^n C(7203n,n)"
        f" < e^(16n), {scope}", bad["profile"] == 0, f"{bad['profile']} failed")
    checker.check(f"A2 count of Theorem 3.1 at these parameters < e^(50n), {scope}",
                  bad["count"] == 0, f"{bad['count']} failed")
    checker.check(f"A2 induction step: both logarithm ratios at most 2, {scope}",
                  bad["ratio"] == 0, f"{bad['ratio']} failed")
    checker.check(
        f"A3 source's p533 comparison: Theorem 2.1 count with 6(n+1)^2 and"
        f" eps/(n+eps) <= C(n), {scope}", bad["source"] == 0,
        f"{bad['source']} failed")
    checker.check(f"A4 ln k + 98(k+1) < 1000 k, k = 1..{top - 1}",
                  bad["chain"] == 0, f"{bad['chain']} failed")
    checker.check(f"A5 1000 n log2(2n) - log2 n > 200 n log2 n, {scope}",
                  bad["cutoff"] == 0, f"{bad['cutoff']} failed")
    print(f"  max ln(profile bound)/n = {float(worst_profile.mid()):.3f}, "
          f"max ln C(n)/n = {float(worst_count.mid()):.3f}, "
          f"max ln(source count)/ln C(n) = {float(worst_source.mid()):.4f}")
    # the induction's base and factor: C(n+1)/C(n) < 4 (3/2)^14 2 2 < e^50
    ln_c2 = (arb(10**9 * 16 * 2**14 * 200**3).log() + arb(1800).log().log()
             + (200 * arb(9).log()).log().log())
    checker.check("A2 induction: 3^14 < 292 * 2^14, 4 * 292 * 2 * 2 = 4672 < e^9,"
                  " C(2) < e^100",
                  3**14 < 292 * 2**14 and 4 * 292 * 4 == 4672
                  and bool(arb(4672) < arb(9).exp()) and bool(ln_c2 < 100))
    checker.check("A2 base pieces: ln 1800 < 8, ln 9 < 2.2, ln 440 < 7",
                  bool(arb(1800).log() < 8) and bool(arb(9).log() < fmpq(11, 5))
                  and bool(arb(440).log() < 7))


def part_a_constants(checker: Checker) -> None:
    """Check the fixed constants of sections 1, 4 to 7 and 11."""
    alpha = arb(3).log() / arb(2).log()
    b = alpha - 1
    checker.check("A6 3^5 < 2^8, so log2 3 < 8/5", 3**5 < 2**8)
    checker.check("A6 margin: 1 - 1/100 - 24/25 = 3/100 > 2/100, and 97/100",
                  Fraction(1) - Fraction(1, 100) - Fraction(24, 25) == Fraction(3, 100)
                  and Fraction(1, 100) + Fraction(24, 25) == Fraction(97, 100))
    checker.check("A6 height: (8/5)(101/100) = 202/125 < 2",
                  Fraction(8, 5) * Fraction(101, 100) == Fraction(202, 125)
                  and Fraction(202, 125) < 2)
    tv_inf = (1 + Fraction(202, 125) + Fraction(97, 50)) * Fraction(1000, 999)
    tv_3 = (Fraction(202, 125) + Fraction(97, 50)) * Fraction(1000, 999)
    tv_2 = 2 * Fraction(1000, 999)
    checker.check("A6 variation: 4556/999, 3556/999, 2000/999, all <= 12",
                  (tv_inf, tv_3, tv_2) == (Fraction(4556, 999), Fraction(3556, 999),
                                           Fraction(2000, 999))
                  and max(tv_inf, tv_3, tv_2) <= 12)
    checker.check("A6 range: 1000/999 <= 4", Fraction(1000, 999) <= 4)
    checker.check("A6 grid: 600 n 12 + (n - 1) = 7201 n - 1, loss 3n/(600n) = 1/200",
                  all(600 * n * 12 + n - 1 == 7201 * n - 1 for n in range(2, 50))
                  and Fraction(3, 600) == Fraction(1, 200))
    checker.check(
        "A6 profile estimate: e^8.9 > 7203, ln 2 < 0.7, ln 2401 < 7.79,"
        " 1/e < 0.37, 0.7 + 9.9 + 0.37 + 3.895 < 16",
        bool(arb(fmpq(89, 10)).exp() > 7203) and bool(arb(2).log() < fmpq(7, 10))
        and bool(arb(2401).log() < fmpq(779, 100))
        and bool(1 / arb(1).exp() < fmpq(37, 100))
        and Fraction(7, 10) + Fraction(99, 10) + Fraction(37, 100)
        + Fraction(3895, 1000) < 16)
    checker.check("A6 case k = 1: (1 + b)/(1 - 3b/2) < 16 with b = log2 3 - 1,"
                  " so N < (5/2) 16 h = 40 h",
                  bool((1 + b) / (1 - 3 * b / 2) < 16) and bool(1 - 3 * b / 2 > 0))


def part_b(checker: Checker, rng: random.Random, count: int) -> None:
    """Check every exact step on windows built from prescribed parity words."""
    names = ("anchors", "hop identity", "toll odd positive", "toll bound",
             "letter count", "prefix identity", "height bounds",
             "three-place product", "variation")
    failed = dict.fromkeys(names, 0)
    with_rule = budget_bad = k1_bad = k1_seen = breaks = 0
    for _ in range(count):
        k = rng.randint(1, 7)
        depths = [rng.randint(1, 12) for _ in range(k + 1)]
        obey = rng.random() < 0.5
        gaps = []
        for i in range(k):
            # windows meant to break the gap rule get long, odd-dense stretches
            top = max(1, (3 * depths[i + 1] - 1) // 2) if obey else 20
            density = 0.5 if obey else 0.9
            gaps.append(random_gap(rng, rng.randint(1, top), density))
        xs, cs = make_window(depths, gaps)
        w = window_data(xs, cs)
        for name, ok in window_checks(w).items():
            failed[name] += not ok
        if gap_rule(w):
            with_rule += 1
            budget_bad += not (5 * sum(w["G"]) < 3 * w["N"] and toll_budget(w))
            if k == 1:
                k1_seen += 1
                # N < 40 h, that is 2^N < (x_(c_0) + 1)^40
                k1_bad += not ((1 << w["N"]) < (w["x0"] + 1) ** 40)
        else:
            breaks += not toll_budget(w)
    for name in names:
        checker.check(f"B {name}, on all {count} windows", failed[name] == 0,
                      f"{failed[name]} windows failed")
    checker.check(f"B gap rule gives 5 sum G < 3 N and the toll budget"
                  f" ({with_rule} windows)", with_rule > 0 and budget_bad == 0,
                  f"{budget_bad} failed")
    checker.check(f"B k = 1 with the gap rule: N < 40 h ({k1_seen} windows)",
                  k1_seen > 0 and k1_bad == 0, f"{k1_bad} failed")
    checker.check(f"B control: without the gap rule the toll budget fails"
                  f" ({breaks} windows)", breaks > 0)


def bareiss(matrix: list[list[int]]) -> int:
    """Return the determinant of an integer matrix by fraction-free elimination."""
    a = [row[:] for row in matrix]
    size = len(a)
    sign, previous = 1, 1
    for i in range(size - 1):
        if a[i][i] == 0:
            for r in range(i + 1, size):
                if a[r][i] != 0:
                    a[i], a[r] = a[r], a[i]
                    sign = -sign
                    break
            else:
                return 0
        for r in range(i + 1, size):
            for c in range(i + 1, size):
                a[r][c] = (a[r][c] * a[i][i] - a[r][i] * a[i][c]) // previous
        previous = a[i][i]
    return sign * a[size - 1][size - 1]


def part_c(checker: Checker, rng: random.Random, count: int) -> None:
    """Check independence of windows with strictly increasing hops."""
    bad = same = enumerated = 0
    for _ in range(count):
        k = rng.randint(1, 6)
        n = k + 1
        hops = [rng.randint(2, 6) for _ in range(k)]
        words = []
        for r in range(n):
            if r:
                hops = [h + rng.randint(1, 5) for h in hops]
            depths = [rng.randint(1, 6)]
            gaps = []
            for i in range(k):
                nxt = rng.randint(1, hops[i] - 1)
                gaps.append(random_gap(rng, hops[i] - nxt))
                depths.append(nxt)
            words.append((depths, gaps))
        datas = []
        if rng.random() < 0.4:
            same += 1
            word, starts = [0], []
            for depths, gaps in words:
                cs = []
                for i, depth in enumerate(depths):
                    cs.append(len(word))
                    word += [1] * depth
                    word += gaps[i] if i < len(gaps) else [0]
                word += [0] * rng.randint(0, 3)
                starts.append(cs)
            xs = orbit(realize(word), len(word))
            datas = [window_data(xs, cs) for cs in starts]
        else:
            for depths, gaps in words:
                xs, cs = make_window(depths, gaps)
                datas.append(window_data(xs, cs))
        ok = all(w["anchors"] for w in datas) and all(
            all(a < b for a, b in zip(datas[r - 1]["K"], datas[r]["K"]))
            for r in range(1, n))
        rows = [w["z"] for w in datas]
        prefix_rows = [list(itertools.accumulate(row)) for row in rows]
        det = bareiss(rows)
        ok &= det != 0 and det == bareiss(prefix_rows)
        expect = sum(datas[r]["S"][n - 1 - r] for r in range(n))
        ok &= det != 0 and v2(det) == expect
        if n <= 6:
            enumerated += 1
            values = sorted(sum(datas[r]["S"][p[r]] for r in range(n))
                            for p in itertools.permutations(range(n)))
            ok &= values[0] == expect and values[1] > values[0]
        bad += not ok
    checker.check(
        f"C {count} chains (n = 2..7, {same} on one orbit): det = det(prefix"
        f" sums) != 0, v2(det) = reverse-diagonal sum; unique minimum by"
        f" enumeration on {enumerated}", bad == 0, f"{bad} chains failed")
    xs = orbit(1, 60)
    first = window_data(xs, [0, 2, 4])
    second = window_data(xs, [10, 12, 14])
    checker.check("C control: two windows of the cycle {1, 2} with equal hops"
                  " have the same vector", first["z"] == second["z"]
                  and first["K"] == second["K"])


def to_arb(value: Fraction) -> arb:
    """Return a positive rational as a ball."""
    return arb(fmpq(value.numerator, value.denominator))


def grid_floor(ratio: Fraction, height: int, scale: int, prime: int) -> int | None:
    """Return floor(scale u) for the local exponent u with ratio = height^(-u).

    The exponent is rational when the ratio is 1, or when the ratio is a
    power of the place's prime and the height a power of the same prime;
    then the floor is exact. Otherwise u is irrational and the ball floor
    is unique at the working precision, or None is returned.
    """
    if ratio == 1:
        return 0
    if prime > 1 and ratio.numerator == 1:
        e = vp(ratio.denominator, prime)
        a = vp(height, prime)
        if ratio.denominator == prime**e and height == prime**a:
            return (scale * e) // a
    t = scale * (-to_arb(ratio).log()) / arb(height).log()
    value = t.floor().unique_fmpz()
    return None if value is None else int(value)


def part_e(checker: Checker, ks: tuple[int, ...]) -> None:
    """Check sections 4 to 7 on windows of the cycle {1, 2}."""
    saved = ctx.prec
    ctx.prec = 512
    for k in ks:
        n = k + 1
        xs = orbit(1, 2 * k + 4)
        w = window_data(xs, [2 * i for i in range(k + 1)])
        n_tot, z = w["N"], w["z"]
        conditions = gap_rule(w) and n_tot >= 100 and bool(
            n_tot < 1000 * n * arb(2 * n).log() / arb(2).log())
        g = 0
        for value in z:
            g = gcd(g, value)
        x = [value // g for value in z]
        height = max(x)
        heights = height * n >= 1 << n_tot and height < 1 << (2 * n_tot)
        # the local ratios of section 5 for the primitive vector x
        mu2 = min(v2(t) for t in x)
        mu3 = min(vp(t, 3) for t in x)
        ratios = {
            "inf": [Fraction(t, height) for t in x],
            "2": [Fraction(1, 2 ** (v2(sum(x)) - mu2))]
            + [Fraction(1, 2 ** (v2(t) - mu2)) for t in x[1:]],
            "3": [Fraction(1, 3 ** (vp(t, 3) - mu3)) for t in x],
        }
        in_range = all(0 < r <= 1 and r * height**4 >= 1
                       for row in ratios.values() for r in row)
        log_h = arb(height).log()
        exps = {v: [-to_arb(r).log() / log_h for r in row] for v, row in ratios.items()}
        total = sum((u for row in exps.values() for u in row), arb(0))
        product = bool(total > n + fmpq(1, 100))
        variation = all(
            bool(sum((abs(row[j + 1] - row[j]) for j in range(k)), arb(0)) <= 12)
            for row in exps.values())
        primes = {"inf": 1, "2": 2, "3": 3}
        floors = [grid_floor(r, height, 600 * n, primes[v])
                  for v, row in ratios.items() for r in row]
        grid_sum = None not in floors and sum(floors) > 600 * n * n + 3 * n
        checker.check(
            f"E cycle window k = {k}: gap rule, N >= 100 h, not the third condition;"
            f" height bounds, (M), range, variation <= 12, grid sum",
            conditions and heights and in_range and product and variation and grid_sum,
            f"conditions {conditions}, heights {heights}, range {in_range},"
            f" product {product}, variation {variation}, grid sum {grid_sum}")
    ctx.prec = saved


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    part_a(checker, QUICK_N if args.quick else FULL_N)
    part_a_constants(checker)
    part_b(checker, rng, QUICK_WINDOWS if args.quick else FULL_WINDOWS)
    part_c(checker, rng, QUICK_CHAINS if args.quick else FULL_CHAINS)
    part_e(checker, QUICK_CYCLE_K if args.quick else FULL_CYCLE_K)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
