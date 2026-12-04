#!/usr/bin/env python3
"""Exact checks for L13569 (bands of width eight: pd visits and midpoints).

Notation: T(x) = x/2 for even x and (3x + 1)/2 for odd x; the odd map sends
an odd z to O(z) = (3z + 1) / 2^e with e = v2(3z + 1); alpha = log2 3. The
depth of x is d(x) = v2(x + 1), the envelope is G(x) = max over j >= 0 of
3 d(T^j(x)) - 2j, and x is pd when G(x) = 3 d(x). In a band [L, 8L) the
label of z is b = floor(log2(z / L)) in {0, 1, 2}, the toll is 2^(2 - b)
and v = 2^(2 - b) z. Along a path a_i = e_i - b_i + b_(i+1) is the advance.
A phase is a real u in [1, 2); its list of advances of length m is
a_i = f_(i+1) - f_i with f_i = floor(log2(u 3^i)). Labels b_0, ..., b_m on
a list of advances are legal when e_i = a_i + b_i - b_(i+1) >= 1 for every
i. A triple is (b, d, g) with 1 <= d <= 6 and 3d <= g <= 18. Integer and
Fraction arithmetic is exact. Logarithms enter only in ball arithmetic
(python-flint arb, 256 bits): a comparison counts only when it holds for
every real number in the balls.

Checks:

1. The phase cells at length 120: the cuts are the reductions into [1, 2)
   of 3^(-i), 0 <= i <= 120; they give 121 cells; the list of advances at
   the left end of each cell equals the list at its midpoint; every advance
   is 1 or 2 and no two consecutive advances are 1.
2. The weighted count on short lists, for every cell of every length up to
   8 (up to 5 with --quick): the recursion of section 6 of the proof page
   and a direct enumeration from the definitions of depth and envelope give
   the same sum.
3. The certificate of clause (b1), section 6 of the proof page: on each of
   the 121 cells at length 120 the weighted count is below 2^67. The count
   is taken with the integer weights 1 and 16, so the test is that the
   integer is below 2^547. The largest value and its cell are pinned, and
   the largest weighted count lies between 2^66.2378 and 2^66.2379. With
   --quick, every eighth cell and the extremal cell.
4. The certificate of clause (c3), section 11: on each of the 121 cells at
   length 120 the number of legal label lists with both end labels 1 is
   above 2^133. The least value and its cell are pinned. Not reduced by
   --quick.
5. The finite range of clause (c3): 2^ceil(n alpha) - 3^n >= 8n/3 for
   6 <= n <= 64; the two integer comparisons that carry the range from 65
   on; and a replay of the rational control at n = 6 and n = 8 (n = 6 with
   --quick): every label list with both end labels 2 gives a rational
   w = C / (D - P) in [1, P] with odd numerator and denominator prime to
   6, the path of n odd steps from w returns to w with exactly the halving
   exponents of the labels, and distinct label lists give distinct w.
   At n = 6 and the phase 3/2 there are 39 such w.
6. The constants: gamma < 1/2 as 8 * 10^10 < 3^5 * 9^9; lambda_0 > 1/20
   as 3^60 > 2^91; (3/2)^6 > 8; 3^3 < 2^5; ln 2 / 720 > 1/1040 and
   ln 2 / 360 > 1/520; the decimals of lambda_0 and gamma.
7. True orbits of T, for every odd start below 3000 (below 300 with
   --quick) and the starts 2^k - 1 for six values of k: the run law, the
   attainment and the bound of the envelope, its recursion and increments,
   and the recursion of section 6 between consecutive odd values.
8. Clause (a) on true orbits: for the same starts, 40 band systems each
   (10 with --quick) and 25 stretches of at most 400 values in each, all
   drawn by a fixed pseudo-random rule: the inequality
   2N <= 35 D_0 + 3 log2(X + 1) + 5K + 27, tested in exact integers, and
   the two steps of its proof, the telescope of the envelope and the
   count of the values of depth at least 7.
9. Paths with labels in a band system: the identity
   2^(a_i) v_(i+1) = 3 v_i + 2^(2 - b_i) on every edge, a_i >= -1, and the
   least residue of section 3.
10. Midpoints at n = 4, 5, 6 (4, 5 with --quick), for every ordered pair
    of cells: every passing integer w, found by direct enumeration, obeys
    K w = P x + C^- and P x = C^+ - C^- modulo M, and for every difference
    the number of passing w is at most the bound of clause (c1) with the
    largest chart in place of C_0.
11. Controls, each of which must fail the conclusion it is named for:
    - the largest weighted count is at least 2^66, so the certificate has
      no room for a smaller power of 2;
    - with weight 1 on every step the count on the extremal cell is above
      2^67: the weight of the depth-one pd steps is what the bound uses;
    - seven consecutive values from 127 lie in the one interval
      [127, 2032) of width 16: the count of deep values needs width 8.

Usage, from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence/main.py

The full run takes well under a minute; --quick takes a second or two and
uses the reduced ranges named above. Dependencies: the repository
environment (python-flint). The program reads no input and writes no file.
Exit status 0 means every check passed.

Clauses (b1) and (c3) of the claim use checks 3, 4 and 5: the proof is
wrong if one of them fails. Clause (a) is an inequality on every orbit, and
check 8 tests it on orbits that reach 1. The other clauses are asymptotic
with thresholds that are not computed, so no finite computation tests them;
the remaining checks confirm the definitions, the identities and the
constants. They accompany the proof and do not replace it.
"""

from __future__ import annotations

import random
import sys
import time
from fractions import Fraction
from itertools import product
from math import gcd

from flint import arb, ctx

from tools import Checker, evidence_parser

LENGTH = 120
MAX_DEPTH, MAX_SCORE = 6, 18
WEIGHT = 16
# clause (b1): the weighted count is below 2^67, that is the integer count
# with weights 1 and 16 is below 2^(67 + 4 * 120)
WEIGHT_BITS = 67
# the largest integer count, its cell and the left end of the cell
WEIGHT_MAX = (
    271638926142340318697058401349679732128904915998963069123629923520380379784050496273396548471022963153458867352952553908999380576705397898333462045973252252207415296,
    65,
    Fraction(2**37, 3**23),
)
# clause (c3): the least number of label lists with both end labels 1
BRIDGE_BITS = 133
BRIDGE_MIN = (12527248470280220602622019860835545288547, 47)
SHORT_LENGTHS, QUICK_SHORT_LENGTHS = range(1, 9), range(1, 6)
QUICK_STRIDE = 8
STARTS_BOUND, QUICK_STARTS_BOUND = 3000, 300
POWER_STARTS = (15, 31, 64, 127, 255, 521)
SYSTEMS, QUICK_SYSTEMS = 40, 10
STRETCHES, STRETCH_LENGTH = 25, 400
MIDPOINT_LENGTHS, QUICK_MIDPOINT_LENGTHS = (4, 5, 6), (4, 5)
CONTROL_LENGTHS, QUICK_CONTROL_LENGTHS = (6, 8), (6,)
# the number of rationals of the control at n = 6 and the phase 3/2
CONTROL_COUNT = 39
STATES = tuple(
    (b, d, g)
    for b in range(3)
    for d in range(1, MAX_DEPTH + 1)
    for g in range(3 * d, MAX_SCORE + 1)
)


def v2(n: int) -> int:
    """Return the exponent of 2 in a nonzero integer."""
    return (n & -n).bit_length() - 1


def floor_log2(value: Fraction) -> int:
    """Return floor(log2(value)) for a positive rational."""
    num, den = value.numerator, value.denominator
    f = num.bit_length() - den.bit_length()
    if f >= 0:
        return f if num >= den << f else f - 1
    return f if num << -f >= den else f - 1


# ------ phases and cells


def phase_cuts(m: int) -> list[Fraction]:
    """Return the left ends of the phase cells of length m in [1, 2), in order."""
    cuts = set()
    for i in range(m + 1):
        value = Fraction(1, 3**i)
        cuts.add(value / Fraction(2) ** floor_log2(value))
    return sorted(cuts)


def advances_of(u: Fraction, m: int) -> tuple[int, ...]:
    """Return the list of advances of length m of the phase u."""
    floors = [floor_log2(u * 3**i) for i in range(m + 1)]
    return tuple(floors[i + 1] - floors[i] for i in range(m))


def cells(m: int) -> list[tuple[Fraction, tuple[int, ...], bool]]:
    """Return, for each cell, its left end, its advances and a constancy flag."""
    cuts = phase_cuts(m)
    out = []
    for index, u in enumerate(cuts):
        right = cuts[index + 1] if index + 1 < len(cuts) else Fraction(2)
        advances = advances_of(u, m)
        out.append((u, advances, advances == advances_of((u + right) / 2, m)))
    return out


# ------ the weighted count of triples


def weighted_count(advances: tuple[int, ...], weight: int = WEIGHT) -> int:
    """Return the sum over lists of triples of the product of the step weights.

    The lists run over the triples at the len(advances) + 1 values of a block
    that obey, on every step with advance a from (b, d, g) to (b', d', g'),
    e = a + b - b' >= 1, d = d' + 1 if e = 1 and d = 1 otherwise, and
    g = max(3d, g' - 2e). A step that leaves a triple with (d, g) = (1, 3)
    has weight 1 and every other step has the given weight.
    """
    table = dict.fromkeys(STATES, 1)
    for a in reversed(advances):
        new: dict[tuple[int, int, int], int] = {}
        for (b_next, d_next, g_next), count in table.items():
            for b in range(3):
                e = a + b - b_next
                if e < 1:
                    continue
                d = d_next + 1 if e == 1 else 1
                if d > MAX_DEPTH:
                    continue
                g = max(3 * d, g_next - 2 * e)
                factor = 1 if (d, g) == (1, 3) else weight
                state = (b, d, g)
                new[state] = new.get(state, 0) + factor * count
        table = new
    return sum(table.values())


def brute_weighted_count(advances: tuple[int, ...], weight: int = WEIGHT) -> int:
    """Return the same sum by enumeration from the definitions.

    For labels b_0, ..., b_m and a last pair (d_m, g_m), the halving
    exponents are e_i = a_i + b_i - b_(i+1), the depth at value j is one
    plus the number of consecutive exponents 1 from j, continued by d_m when
    they reach the end, and the envelope at value j is the largest of
    3 d_i - 2 (S_i - S_j) over the later values i and of g_m - 2 (S_m - S_j).
    """
    m = len(advances)
    total = 0
    for labels in product(range(3), repeat=m + 1):
        e = [advances[i] + labels[i] - labels[i + 1] for i in range(m)]
        if min(e) < 1:
            continue
        sums = [0]
        for x in e:
            sums.append(sums[-1] + x)
        for d_last in range(1, MAX_DEPTH + 1):
            depth = [0] * m + [d_last]
            for j in range(m - 1, -1, -1):
                depth[j] = depth[j + 1] + 1 if e[j] == 1 else 1
            if max(depth) > MAX_DEPTH:
                continue
            for g_last in range(3 * d_last, MAX_SCORE + 1):
                value = 1
                for j in range(m):
                    score = max(
                        max(3 * depth[i] - 2 * (sums[i] - sums[j]) for i in range(j, m)),
                        g_last - 2 * (sums[m] - sums[j]),
                    )
                    if score > MAX_SCORE:
                        value = 0
                        break
                    value *= 1 if (depth[j], score) == (1, 3) else weight
                total += value
    return total


def bridge_count(advances: tuple[int, ...]) -> int:
    """Return the number of legal label lists with both end labels 1."""
    table = [0, 1, 0]
    for a in reversed(advances):
        table = [
            sum(table[b_next] for b_next in range(3) if a + b - b_next >= 1)
            for b in range(3)
        ]
    return table[1]


# ------ true orbits


def orbit_data(start: int) -> tuple[list[int], list[int], list[int]]:
    """Return the values, depths and envelopes of the orbit of T from start.

    The orbit is followed until it has reached 1 and gone twice round the
    cycle 1, 2. On the cycle G(1) = 3 and G(2) = 1, and before it the
    envelope is computed backward by G_t = max(3 d_t, G_(t+1) - 2).
    """
    values = [start]
    while values[-1] != 1:
        x = values[-1]
        values.append(x // 2 if x % 2 == 0 else (3 * x + 1) // 2)
    values += [2, 1, 2, 1]
    depths = [v2(x + 1) for x in values]
    env = [0] * len(values)
    env[-1] = 3
    for t in range(len(values) - 2, -1, -1):
        env[t] = max(3 * depths[t], env[t + 1] - 2)
    return values, depths, env


def envelope_direct(values: list[int], depths: list[int], t: int) -> int:
    """Return G at time t from the definition, by a finite search.

    The term at lag j is at most 3 log2(x_t + 1) - (5 - 3 alpha) j, and
    5 - 3 alpha > 1/5, so lags above 15 log2(x_t + 1) + 15 cannot give the
    maximum. Past the end of the list the orbit is on the cycle 1, 2.
    """
    limit = 15 * (values[t] + 1).bit_length() + 15
    best = 0
    for j in range(limit + 1):
        if t + j < len(values):
            depth = depths[t + j]
        else:
            depth = 1 if (t + j - len(values)) % 2 == 1 else 0
        best = max(best, 3 * depth - 2 * j)
    return best


def check_orbits(checker: Checker, starts: list[int]) -> dict[int, tuple]:
    """Check the facts of section 1 and the recursion of section 6 on orbits."""
    run_law = bound = attained = recursion = increments = triples = True
    out = {}
    odd_steps = 0
    for start in starts:
        values, depths, env = orbit_data(start)
        out[start] = (values, depths, env)
        for t in range(len(values) - 1):
            x, d, g = values[t], depths[t], env[t]
            if x % 2 == 1:
                run_law &= depths[t + 1] == d - 1
            else:
                run_law &= d == 0
            bound &= 0 <= g and 2**g <= (x + 1) ** 3
            recursion &= g == max(3 * d, env[t + 1] - 2)
            step = g + 2 - env[t + 1]
            if g != 3 * d:
                increments &= step == 0
            elif x % 2 == 1:
                increments &= 0 <= step <= 5
            else:
                increments &= 0 <= step <= 2
        for t in range(0, len(values) - 4, max(1, len(values) // 40)):
            attained &= env[t] == envelope_direct(values, depths, t)
        odd_times = [t for t in range(len(values)) if values[t] % 2 == 1]
        for t, t_next in zip(odd_times, odd_times[1:]):
            e = t_next - t
            d = depths[t_next] + 1 if e == 1 else 1
            triples &= depths[t] == d
            triples &= env[t] == max(3 * d, env[t_next] - 2 * e)
            odd_steps += 1
    checker.check('orbits: the run law', run_law)
    checker.check('orbits: 0 <= G(x) <= 3 log2(x + 1)', bound)
    checker.check('orbits: the envelope equals its definition', attained)
    checker.check('orbits: G_t = max(3 d_t, G_(t+1) - 2)', recursion)
    checker.check('orbits: the increments 0, at most 5 and at most 2', increments)
    checker.check(
        f'orbits: the recursion between odd values on {odd_steps} steps', triples
    )
    return out


def prefix_sums(flags: list[bool]) -> list[int]:
    """Return the partial sums of a list of flags, starting with 0."""
    out = [0]
    for flag in flags:
        out.append(out[-1] + int(flag))
    return out


def check_clause_a(checker: Checker, orbits: dict[int, tuple], systems: int) -> None:
    """Check the inequality of clause (a) and the steps of its proof on stretches.

    For a stretch whose first and last values in U are at the places u and
    v, the proof uses the telescope 5 n_pd >= 2 n_1 + G_u - G_v, where n_1
    counts the values from u up to but not including v and n_pd those of
    them that are pd, and the bound 7 D + 5 for the values of depth at
    least 7 among them, where D counts the values outside U between u and v.
    """
    rng = random.Random(13569)
    holds = telescope = deep_ok = True
    tested = 0
    for values, depths, env in orbits.values():
        odd = [
            (values[t], depths[t], env[t])
            for t in range(len(values))
            if values[t] % 2 == 1
        ]
        size = len(odd)
        top = max(z for z, _, _ in odd)
        pd = [g == 3 * d for _, d, g in odd]
        sum_pd = prefix_sums(pd)
        sum_shallow = prefix_sums([p and d <= MAX_DEPTH for p, (_, d, _) in zip(pd, odd)])
        sum_deep = prefix_sums([d > MAX_DEPTH for _, d, _ in odd])
        for _ in range(systems):
            # a band system: integer lower edges, each at least 16 times the last
            edges = [rng.randint(1, 40)]
            while edges[-1] < top and len(edges) < 400:
                edges.append(edges[-1] * rng.randint(16, 200))
            if rng.random() < 0.5:
                edges = edges[: rng.randint(1, len(edges))]
            x_ceiling = 8 * edges[-1] + rng.randint(0, 3)
            inside = [any(low <= z < 8 * low for low in edges) for z, _, _ in odd]
            sum_in = prefix_sums(inside)
            for _ in range(STRETCHES):
                lo = rng.randrange(size)
                hi = min(size, lo + rng.randint(1, STRETCH_LENGTH))
                n_values = hi - lo
                outside = n_values - (sum_in[hi] - sum_in[lo])
                shallow_pd = sum_shallow[hi] - sum_shallow[lo]
                excess = 2 * n_values - 35 * outside - 5 * shallow_pd - 27
                holds &= excess <= 0 or 2**excess <= (x_ceiling + 1) ** 3
                tested += 1
                if outside == n_values:
                    continue
                first = next(i for i in range(lo, hi) if inside[i])
                last = next(i for i in range(hi - 1, lo - 1, -1) if inside[i])
                n_1 = last - first
                n_pd = sum_pd[last] - sum_pd[first]
                telescope &= 5 * n_pd >= 2 * n_1 + odd[first][2] - odd[last][2]
                between = n_1 - (sum_in[last] - sum_in[first])
                deep_ok &= sum_deep[last] - sum_deep[first] <= 7 * between + 5
    checker.check(
        f'clause (a): the inequality with 35 and 27 on {tested} stretches', holds
    )
    checker.check('clause (a): the telescope 5 n_pd >= 2 n_1 + G_u - G_v', telescope)
    checker.check('clause (a): at most 7 D + 5 values of depth at least 7', deep_ok)


# ------ labels, charts and midpoints


def label_lists(advances: tuple[int, ...]) -> list[tuple[int, ...]]:
    """Return every legal list of labels b_0, ..., b_n on the advances."""
    lists: list[tuple[int, ...]] = [(b,) for b in range(3)]
    for a in advances:
        lists = [
            labels + (b,) for labels in lists for b in range(3) if a + labels[-1] - b >= 1
        ]
    return lists


def chart(advances: tuple[int, ...], labels: tuple[int, ...]) -> int:
    """Return C = sum of 3^(n-1-i) 2^(A_i + 2 - b_i)."""
    n = len(advances)
    total, partial = 0, 0
    for i in range(n):
        total += 3 ** (n - 1 - i) * 2 ** (partial + 2 - labels[i])
        partial += advances[i]
    return total


def check_paths(checker: Checker) -> None:
    """Check the identity of section 3 and the least residue on true paths."""
    edges = (16, 2048)
    identity = low = residue = True
    paths = 0
    steps = 12
    for start in range(17, 2**13, 2):
        if not any(e <= start < 8 * e for e in edges):
            continue
        zs = [start]
        for _ in range(steps):
            n = 3 * zs[-1] + 1
            zs.append(n >> v2(n))
        labels = []
        for z in zs:
            band = [e for e in edges if e <= z < 8 * e]
            labels.append(floor_log2(Fraction(z, band[0])) if band else 0)
        exps = [v2(3 * z + 1) for z in zs[:-1]]
        adv = tuple(exps[i] - labels[i] + labels[i + 1] for i in range(steps))
        vs = [2 ** (2 - labels[i]) * zs[i] for i in range(steps + 1)]
        low &= min(adv) >= -1
        partial = 0
        for i in range(steps):
            lhs = Fraction(2) ** adv[i] * vs[i + 1]
            identity &= lhs == 3 * vs[i] + 2 ** (2 - labels[i])
            partial += adv[i]
        power = 3**steps
        if vs[-1] < power:
            c = chart(adv, tuple(labels))
            least = c * pow(2**partial, -1, power) % power
            residue &= vs[-1] == least
        paths += 1
    checker.check(f'paths: the identity on every edge of {paths} paths', identity)
    checker.check('paths: every advance is at least -1', low)
    checker.check('paths: the last value is the least residue', residue)


def check_midpoints(checker: Checker, lengths: tuple[int, ...]) -> None:
    """Check the identities and the bound of clause (c1) on small cases."""
    identities = bounded = True
    pairs = passes = 0
    for n in lengths:
        power = 3**n
        data = []
        for _, adv, _ in cells(n):
            den = 2 ** sum(adv)
            charts = {(chart(adv, lab), lab[0], lab[-1]) for lab in label_lists(adv)}
            data.append((den, charts))
        for den_past, past in data:
            inverse = pow(den_past, -1, power)
            for den_future, future in data:
                pairs += 1
                modulus = min(den_past, den_future)
                k = den_past - power
                c_max = max(max(c for c, _, _ in past), max(c for c, _, _ in future))
                by_difference: dict[int, set[int]] = {}
                for c_past, _, last in past:
                    w = c_past * inverse % power or power
                    if v2(w) != 2 - last:
                        continue
                    for c_future, first, _ in future:
                        if first != last or (power * w + c_future) % den_future:
                            continue
                        passes += 1
                        y, rest = divmod(den_past * w - c_past, power)
                        x = y - w
                        d = c_future - c_past
                        identities &= rest == 0 and k * w == power * x + c_past
                        identities &= (power * x - d) % modulus == 0
                        by_difference.setdefault(d, set()).add(w)
                j = abs(k) + Fraction(c_max, power)
                bound = (1 + 2 * j / modulus) * (1 + Fraction(c_max, abs(k)))
                bounded &= all(len(ws) <= bound for ws in by_difference.values())
    checker.check(
        f'midpoints: K w = P x + C^- and P x = d mod M on {passes} passes', identities
    )
    checker.check(f'midpoints: the bound of (c1) on {pairs} pairs of lists', bounded)


def rational_control(n: int) -> tuple[bool, int, Fraction]:
    """Replay the control of clause (c3) at length n.

    Returns whether every property holds, the number of distinct w and the
    phase used: 3/2 when its list of advances has D > P, and otherwise the
    first cell whose list has.
    """
    power = 3**n
    target = power.bit_length()
    u = Fraction(3, 2)
    adv = advances_of(u, n)
    if sum(adv) != target:
        u, adv = next((u, adv) for u, adv, _ in cells(n) if sum(adv) == target)
    den = 2**target
    good = den > power
    found = set()
    for labels in label_lists(adv):
        if labels[0] != 2 or labels[-1] != 2:
            continue
        c = chart(adv, labels)
        w = Fraction(c, den - power)
        good &= 1 <= w <= power
        good &= w.numerator % 2 == 1 and gcd(w.denominator, 6) == 1
        z = w
        for i in range(n):
            e = adv[i] + labels[i] - labels[i + 1]
            y = 3 * z + 1
            good &= v2(y.numerator) == e
            z = y / 2**e
        good &= z == w
        good &= w not in found
        found.add(w)
    return good, len(found), u


def check_control_range(checker: Checker, lengths: tuple[int, ...]) -> None:
    """Check the finite range and the replay of clause (c3)."""
    small = all(
        3 * (2 ** (3**n).bit_length() - 3**n) >= 8 * n for n in range(6, 65)
    )
    checker.check('(c3): 2^ceil(n alpha) - 3^n >= 8n/3 for 6 <= n <= 64', small)
    checker.check(
        '(c3): (3 * 3^65)^10 >= 4160^10 * 65^143', (3 * 3**65) ** 10 >= 4160**10 * 65**143
    )
    checker.check('(c3): 66^143 < 3^10 * 65^143', 66**143 < 3**10 * 65**143)
    for n in lengths:
        good, count, u = rational_control(n)
        checker.check(
            f'(c3): the control at n = {n}, phase {u}: {count} distinct rationals,'
            ' all closing',
            good and count >= 1 and (n != 6 or count == CONTROL_COUNT),
        )


# ------ the checks on cells


def check_cells(checker: Checker) -> list[tuple[Fraction, tuple[int, ...], bool]]:
    """Check the phase cells at length 120."""
    data = cells(LENGTH)
    checker.check(f'cells: {LENGTH + 1} cells at length {LENGTH}', len(data) == 121)
    checker.check(
        'cells: each list of advances is constant on its cell',
        all(constant for _, _, constant in data),
    )
    checker.check(
        'cells: every advance is 1 or 2 and no two consecutive ones are 1',
        all(
            set(adv) <= {1, 2} and all(x + y >= 3 for x, y in zip(adv, adv[1:]))
            for _, adv, _ in data
        ),
    )
    return data


def check_short(checker: Checker, lengths: range) -> None:
    """Compare the recursion with the enumeration on every short cell."""
    agree = True
    lists = 0
    for m in lengths:
        for _, adv, _ in cells(m):
            agree &= weighted_count(adv) == brute_weighted_count(adv)
            lists += 1
    checker.check(
        f'weighted count: recursion and enumeration agree on {lists} lists'
        f' of length up to {lengths[-1]}',
        agree,
    )


def check_weight_certificate(
    checker: Checker, data: list[tuple[Fraction, tuple[int, ...], bool]], quick: bool
) -> int:
    """Check the certificate of clause (b1) and return the largest count."""
    value, index, left = WEIGHT_MAX
    chosen = [
        i for i in range(len(data)) if not quick or i % QUICK_STRIDE == 0 or i == index
    ]
    counts = {i: weighted_count(data[i][1]) for i in chosen}
    limit = 1 << (WEIGHT_BITS + 4 * LENGTH)
    checker.check(
        f'(b1): the weighted count is below 2^{WEIGHT_BITS} on {len(chosen)} cells',
        all(count < limit for count in counts.values()),
    )
    largest = max(counts.values())
    checker.check(
        '(b1): the largest count, its cell and the left end of the cell',
        largest == value
        and counts[index] == value
        and data[index][0] == left
        and sum(1 for count in counts.values() if count == largest) == 1,
    )
    exponent = arb(largest).log() / arb(2).log() - 4 * LENGTH
    checker.check(
        '(b1): the largest weighted count lies between 2^66.2378 and 2^66.2379',
        bool(exponent > arb('66.2378')) and bool(exponent < arb('66.2379')),
    )
    return largest


def check_bridge_certificate(
    checker: Checker, data: list[tuple[Fraction, tuple[int, ...], bool]]
) -> None:
    """Check the certificate of clause (c3)."""
    counts = [bridge_count(adv) for _, adv, _ in data]
    value, index = BRIDGE_MIN
    checker.check(
        f'(c3): more than 2^{BRIDGE_BITS} label lists with end labels 1 on 121 cells',
        all(count > 1 << BRIDGE_BITS for count in counts),
    )
    checker.check(
        '(c3): the least count and the first cell that has it',
        min(counts) == value and counts.index(value) == index,
    )


def check_constants(checker: Checker) -> None:
    """Check the integer comparisons and the decimals of the proof page."""
    checker.check('constants: 8 * 10^10 < 3^5 * 9^9', 8 * 10**10 < 3**5 * 9**9)
    checker.check('constants: 3^60 > 2^91', 3**60 > 2**91)
    checker.check('constants: 3^6 > 8 * 2^6 and 3^3 < 2^5', 3**6 > 8 * 2**6 and 27 < 32)
    alpha = arb(3).log() / arb(2).log()
    ln2 = arb(2).log()
    checker.check(
        'constants: ln 2 / 720 > 1/1040 and ln 2 / 360 > 1/520',
        bool(ln2 / 720 > arb(1) / 1040) and bool(ln2 / 360 > arb(1) / 520),
    )
    lam = (alpha / 2 - arb(67) / 120) / 4
    tenth = arb(1) / 10
    entropy = -(tenth * tenth.log() + (1 - tenth) * (1 - tenth).log()) / ln2
    gamma = (entropy + arb(3) / 10) / alpha
    checker.check(
        'constants: lambda_0 in (0.05853697, 0.05853698)',
        bool(lam > arb('0.05853697')) and bool(lam < arb('0.05853698')),
    )
    checker.check(
        'constants: gamma in (0.48518220, 0.48518221)',
        bool(gamma > arb('0.48518220')) and bool(gamma < arb('0.48518221')),
    )
    checker.check(
        'constants: (67/120 + 4 lambda_0) / alpha = 1/2',
        bool(abs((arb(67) / 120 + 4 * lam) / alpha - arb(1) / 2) < arb('1e-60')),
    )


def check_controls(
    checker: Checker,
    data: list[tuple[Fraction, tuple[int, ...], bool]],
    largest: int,
) -> None:
    """Check that each control fails the conclusion it is named for."""
    checker.check(
        'control: the largest weighted count is at least 2^66',
        largest >= 1 << (66 + 4 * LENGTH),
    )
    plain = weighted_count(data[WEIGHT_MAX[1]][1], weight=1)
    checker.check('control: with weight 1 the count is above 2^67', plain > 1 << 67)
    values = [127]
    for _ in range(6):
        n = 3 * values[-1] + 1
        values.append(n >> v2(n))
    checker.check(
        'control: seven values from 127 lie in [127, 2032), of width 16',
        v2(128) >= 7
        and values == sorted(values)
        and values[-1] < 16 * 127
        and values[-1] >= 8 * 127,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 256
    started = time.monotonic()
    checker = Checker()
    data = check_cells(checker)
    check_short(checker, QUICK_SHORT_LENGTHS if args.quick else SHORT_LENGTHS)
    largest = check_weight_certificate(checker, data, args.quick)
    check_bridge_certificate(checker, data)
    check_control_range(
        checker, QUICK_CONTROL_LENGTHS if args.quick else CONTROL_LENGTHS
    )
    check_constants(checker)
    bound = QUICK_STARTS_BOUND if args.quick else STARTS_BOUND
    starts = list(range(1, bound, 2)) + [2**k - 1 for k in POWER_STARTS]
    orbits = check_orbits(checker, starts)
    check_clause_a(checker, orbits, QUICK_SYSTEMS if args.quick else SYSTEMS)
    check_paths(checker)
    check_midpoints(
        checker, QUICK_MIDPOINT_LENGTHS if args.quick else MIDPOINT_LENGTHS
    )
    check_controls(checker, data, largest)
    print('largest weighted count: between 2^66.2378 and 2^66.2379')
    print(f'runtime: {time.monotonic() - started:.1f} s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
