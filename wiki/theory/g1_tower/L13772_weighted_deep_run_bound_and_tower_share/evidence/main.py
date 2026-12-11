#!/usr/bin/env python3
"""Exact checks of the finite facts behind L13772, with two rational controls.

The claim has three clauses. Clause (1) bounds the total depth of the deep
odd runs of large relative depth on every positive integer orbit, with
constants that the theorem in print does not compute; clause (2) is a lower
limit on a hypothetical orbit; clause (3) is two implications from an
unproved estimate (U). No finite run tests any of the three. This program
checks, on real orbits and in exact integers and fractions, each identity and
each counting step that the proof page uses, and it runs two controls on
rational starts where the same statements fail.

Checks:

1. Constants: 3^5 < 2^8 (so 1/log2(3) - 3/5 > 1/40 and p + 1/40 < 2/5),
   3^3 < 2^5 (the scores tend to minus infinity), 3^2 > 2^3 (1/3 < p),
   2^100 > 3^63 (so log_3(2) > 63/100 and p < 37/100),
   (63/100)^2 - (7/200)(63/100) > 1/3 (the constant of clause (3)), and
   3^63092 < 2^100000 < 3^63093 (so 0.63092 < log_3(2) < 0.63093, which
   gives the digits 0.36907 of p and 0.03092 of 1/log2(3) - 3/5).
2. Section 1 of the proof, for every start n <= 8191 (n <= 511 with --quick)
   followed to 1 and four steps more, on five selections of runs (all runs;
   the first run with the runs of depth d >= D and d >= eta h for
   (D, eta) = (2, 1/2), (3, 1/3), (2, 1/4); the first run with every third
   run): the bridge identity 2^(G + d') m' = 3^(d + o) m + A with the toll A
   computed in two ways, A odd and 0 < A <= 2^G (3/2)^o, and for every group
   of at most 4 consecutive bridges the composed identity, K = c_u - c_s +
   d_u - d_s, the first term odd, every term positive, the part prime to 6
   of each term at most the bank or the toll, and 2^K m_u <= 2 m_s 4^S.
3. Section 2 of the proof, on the same selections and k = 1, ..., 5: the
   residue class of interior indices with the least product of banks has
   (product)^k <= the product of all interior banks, every group it cuts has
   at most k bridges, and there are at most N/k + 2 groups. On the selections
   by (D, eta): m^a <= 2^((b - a) d) for eta = a/b at every selected run
   after the first, F + U + d_0 <= O_t at t the last exit, N D <= F, the sum
   of S over the bridges is d_0 + F - d_N + U, and x + 1 <= 2^b(n) at the
   first run.
4. Section 3 of the proof, for every start n <= 50000 (n <= 3000 with
   --quick), with the scores s_u = 3 v_2(x_u + 1) - 2u and the exact future
   maxima: for every run whose start is present-dominated and whose even
   exit e is not, the first maximizer of the score over the times from e on
   is a run start, is present-dominated, is the first present-dominated time
   after e, and has 3 d' > 2 G and exit less than 5 d'/2 after e. Some of
   these exits are at least 2 d' after e, so 5/2 cannot be replaced by 2.
5. Section 4 of the proof, for every start n <= 8000 (n <= 500 with --quick)
   and every t up to the first repeat: with t* the start of the run that
   holds t strictly inside, or t, the odd steps before t* are the depths of
   the runs completed by t*, those runs number at most E + 1, the runs of
   depth below D carry at most (D - 1)(E + 1) for D = 2, 3, 5, 8, and when
   t* < t the time t - t* is below the depth d, 2^(d + t*) <= 3^(t*) 2^b(n)
   and no even step lies between. After the first repeat, for three periods:
   E_t = E_(sigma + r) + q E_cyc, and 2^L > 3^K on the cycle.
6. On the orbit of 1 every run has depth 1 = h, so with D = 1 the left side
   of clause (1) is the number of odd steps: the cutoff D cannot be 1.

Controls (each must violate the statement it is set against):

7. Against clause (1), rationals with odd denominator. On the cycle of
   x = (3^K - 2^K)/(2^N - 3^K), for (K, N) = (5, 8), (8, 13), (20, 32),
   (41, 65), every run has depth K >= h/2 and all odd steps lie in such
   runs. With the height of x in place of the bit length, the bound of
   clause (1) fails for every B at a late multiple of the period; the run
   exhibits the time for B = 1000 and zeta = 1/10.
8. Against the estimate (U) of clause (3), starts in Z[1/5]. For r = 16, 64,
   256 (16, 64 with --quick) a start x = 2^6 v/5^l - 1 with
   2^46 <= x < 2^47 follows the word (1^6 0)^r without a repeat; all r runs
   have depth 6 < h/7, so the deep mass M is 6r at time t = 7r. With 47, the
   bit length of the integer part of x, in place of b(n), the inequality
   40 M <= t + 40 B 47 fails for B = 1, 5, 30 in turn. The least positive
   integer that follows the same word satisfies 40 M <= t + 40 b(n), because
   its bit length is at least 7r - 10. The class of the integers that follow
   (1^d 0)^r is confirmed by enumeration for d = 2, 3, 4 and r = 1, 2, 3.
9. Where the comparison with 2/5 stops: (3/2)^5 < 3^2, and (5/2)^5 > 5^2
   for the multiplier 5.

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/main.py

Runtime: about 5 seconds; under a second with --quick.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from fractions import Fraction
from itertools import pairwise
from math import prod

from tools import Checker, evidence_parser

CUTOFFS = ((2, Fraction(1, 2)), (3, Fraction(1, 3)), (2, Fraction(1, 4)))
GROUP_SIZES = (1, 2, 3, 4)
CUT_MODULI = (1, 2, 3, 4, 5)
FLOOR_CUTOFFS = (2, 3, 5, 8)


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(y: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (y & -y).bit_length() - 1


def prime_to_six(z: int) -> int:
    """Return the part of a positive integer prime to 6."""
    z >>= v2(z)
    while z % 3 == 0:
        z //= 3
    return z


@dataclass(frozen=True)
class Run:
    """A maximal odd run: start c, depth d and bank m, with x_c + 1 = 2^d m."""

    start: int
    depth: int
    bank: int

    @property
    def exit(self: Run) -> int:
        """Return the even exit e = c + d."""
        return self.start + self.depth


def orbit_past_one(n: int, extra: int = 4) -> tuple[list[int], int]:
    """Return x_0, ..., x_(tau + extra) and tau, the first time at 1."""
    xs = [n]
    while xs[-1] != 1:
        if len(xs) > 5000:
            raise RuntimeError(f'start {n} did not reach 1 in 5000 steps')
        xs.append(step(xs[-1]))
    tau = len(xs) - 1
    for _ in range(extra):
        xs.append(step(xs[-1]))
    return xs, tau


def completed_runs(xs: list[int]) -> list[Run]:
    """Return the maximal odd runs of xs whose exit is at most the last index."""
    runs = []
    last = len(xs) - 1
    for c, x in enumerate(xs):
        if x & 1 and (c == 0 or xs[c - 1] % 2 == 0):
            d = v2(x + 1)
            if c + d <= last:
                runs.append(Run(c, d, (x + 1) >> d))
    return runs


def qualifies(run: Run, cutoff: int, eta: Fraction) -> bool:
    """Return whether d >= cutoff and d >= eta h, with h = log2(2^d m)."""
    y = run.bank << run.depth
    return (
        run.depth >= cutoff and 2 ** (run.depth * eta.denominator) >= y**eta.numerator
    )


def toll(gap: list[int]) -> tuple[int, int]:
    """Return the toll A and the number of odd steps of a stretch.

    The stretch map is y -> (3^o y + A) / 2^G in the coordinate y = x + 1; an
    odd step multiplies A by 3 and an even step at position j adds 2^j.
    """
    a = 0
    odd = 0
    for j, x in enumerate(gap):
        if x & 1:
            a *= 3
            odd += 1
        else:
            a += 1 << j
    return a, odd


def toll_closed_form(gap: list[int]) -> int:
    """Return the sum over even positions j of 2^j 3^(odd steps after j)."""
    total = 0
    odd_after = 0
    for j in range(len(gap) - 1, -1, -1):
        if gap[j] & 1:
            odd_after += 1
        else:
            total += (1 << j) * 3**odd_after
    return total


def selections(runs: list[Run]) -> list[tuple[str, list[Run], int, Fraction | None]]:
    """Return the tested selections, each led by the first run of the orbit."""
    out: list[tuple[str, list[Run], int, Fraction | None]] = [('all', runs, 0, None)]
    for cutoff, eta in CUTOFFS:
        chosen = [runs[0]] + [r for r in runs[1:] if qualifies(r, cutoff, eta)]
        out.append(('deep', chosen, cutoff, eta))
    out.append(('third', runs[:1] + runs[1::3], 0, None))
    return out


def check_bridges_and_cuts(limit: int) -> tuple[bool, bool, dict[str, int]]:
    """Check sections 1 and 2 of the proof on every start up to limit."""
    ok_bridge = True
    ok_cut = True
    count = {'selections': 0, 'bridges': 0, 'groups': 0, 'cuts': 0, 'deep': 0}
    for n in range(1, limit + 1):
        xs, _ = orbit_past_one(n)
        runs = completed_runs(xs)
        odd_before = [0]
        for x in xs:
            odd_before.append(odd_before[-1] + (x & 1))
        for kind, sel, cutoff, eta in selections(runs):
            count['selections'] += 1
            rows = []
            for left, right in pairwise(sel):
                gap = xs[left.exit : right.start]
                g = len(gap)
                a, odd = toll(gap)
                big_k = g + right.depth
                big_s = left.depth + odd
                ok_bridge &= g >= 1 and gap[0] % 2 == 0
                ok_bridge &= a == toll_closed_form(gap)
                ok_bridge &= a > 0 and a % 2 == 1
                ok_bridge &= a * 2**odd <= 2**g * 3**odd
                ok_bridge &= (right.bank << big_k) == 3**big_s * left.bank + a
                rows.append((big_k, big_s, a, odd))
                count['bridges'] += 1
            # every group of at most max(GROUP_SIZES) consecutive bridges
            for s in range(len(rows)):
                for size in GROUP_SIZES:
                    u = s + size
                    if u > len(rows):
                        break
                    group = rows[s:u]
                    total_k = sum(row[0] for row in group)
                    total_s = sum(row[1] for row in group)
                    terms = [3**total_s * sel[s].bank]
                    for i, (_, _, a, _) in enumerate(group):
                        shift = sum(row[0] for row in group[:i])
                        power = sum(row[1] for row in group[i + 1 :])
                        terms.append((a << shift) * 3**power)
                    whole = sel[u].bank << total_k
                    ok_bridge &= sum(terms) == whole
                    ok_bridge &= all(z > 0 for z in terms) and terms[0] % 2 == 1
                    ok_bridge &= total_k == (
                        sel[u].start - sel[s].start + sel[u].depth - sel[s].depth
                    )
                    ok_bridge &= prime_to_six(terms[0]) <= sel[s].bank
                    ok_bridge &= all(
                        prime_to_six(z) <= row[2]
                        for z, row in zip(terms[1:], group, strict=True)
                    )
                    ok_bridge &= whole <= 2 * sel[s].bank * 4**total_s
                    count['groups'] += 1
            # the cut by a residue class of interior indices
            big_n = len(sel) - 1
            if big_n >= 1:
                interior = prod(r.bank for r in sel[1:big_n])
                for k in CUT_MODULI:
                    classes = [
                        prod(sel[j].bank for j in range(1, big_n) if j % k == res)
                        for res in range(k)
                    ]
                    best = min(range(k), key=lambda res: classes[res])
                    ok_cut &= classes[best] ** k <= interior
                    cuts = [j for j in range(1, big_n) if j % k == best]
                    bounds = [0, *cuts, big_n]
                    sizes = [hi - lo for lo, hi in pairwise(bounds)]
                    ok_cut &= all(1 <= size <= k for size in sizes)
                    ok_cut &= len(sizes) * k <= big_n + 2 * k
                    count['cuts'] += 1
            # the accounting of the selections by (D, eta)
            if kind == 'deep' and big_n >= 1 and eta is not None:
                first, last = sel[0], sel[-1]
                num, den = eta.numerator, eta.denominator
                ok_cut &= all(
                    r.bank**num <= 2 ** ((den - num) * r.depth) for r in sel[1:]
                )
                mass = sum(r.depth for r in sel[1:])
                odd_gaps = sum(row[3] for row in rows)
                ok_cut &= mass + odd_gaps + first.depth <= odd_before[last.exit]
                ok_cut &= big_n * cutoff <= mass
                ok_cut &= (
                    sum(row[1] for row in rows)
                    == first.depth + mass - last.depth + odd_gaps
                )
                ok_cut &= (first.bank << first.depth) <= 2 ** n.bit_length()
                count['deep'] += 1
    return ok_bridge, ok_cut, count


def check_exit_accounting(limit: int) -> tuple[bool, int, int, int]:
    """Check section 3 of the proof: the first maximizer after an exit.

    Returns the verdict, the number of exits checked, the number of exits set
    aside because they are present-dominated, and the number of checked exits
    whose next exit is at least 2 d' later (so 5/2 cannot be replaced by 2).
    """
    ok = True
    pairs = 0
    pd_exits = 0
    late = 0
    for n in range(1, limit + 1):
        xs, tau = orbit_past_one(n)
        # from tau on the orbit is 1, 2, 1, ... and the largest score is at tau
        score = [3 * v2(xs[u] + 1) - 2 * u for u in range(tau + 1)]
        top = score[tau]
        pd = [False] * (tau + 1)
        pd[tau] = True
        for u in range(tau - 1, -1, -1):
            pd[u] = score[u] >= top
            top = max(top, score[u])
        runs = [r for r in completed_runs(xs) if r.start <= tau]
        pd_starts = [r for r in runs if pd[r.start]]
        for i, run in enumerate(pd_starts):
            e = run.exit
            if e >= tau:
                continue
            if pd[e]:
                pd_exits += 1
                continue
            tail = score[e:]
            first = e + tail.index(max(tail))
            nxt = pd_starts[i + 1]
            ok &= first == nxt.start
            ok &= not any(pd[e:first]) and pd[first]
            ok &= xs[first] & 1 == 1 and xs[first - 1] % 2 == 0
            gap = nxt.start - e
            ok &= 3 * nxt.depth > 2 * gap
            ok &= 2 * (nxt.exit - e) < 5 * nxt.depth
            late += nxt.exit - e >= 2 * nxt.depth
            pairs += 1
    return ok, pairs, pd_exits, late


def check_floor_step(limit: int) -> tuple[bool, bool, int, int]:
    """Check section 4 of the proof up to and after the first repeat."""
    ok = True
    ok_cycle = True
    pairs = 0
    inside = 0
    for n in range(1, limit + 1):
        xs = [n]
        seen = {n: 0}
        while True:
            x = step(xs[-1])
            if x in seen:
                sigma, tau = seen[x], len(xs)
                xs.append(x)
                break
            seen[x] = len(xs)
            xs.append(x)
        period = tau - sigma
        for _ in range(4 * period):
            xs.append(step(xs[-1]))
        even_before = [0]
        for x in xs:
            even_before.append(even_before[-1] + (x % 2 == 0))
        runs = completed_runs(xs)
        run_at = {r.start: r for r in runs}
        bits = n.bit_length()
        for t in range(tau + 1):
            # t* is the start of the run that holds t strictly inside, or t
            t_star = t
            if xs[t] & 1:
                while t_star > 0 and xs[t_star - 1] & 1:
                    t_star -= 1
            done = [r for r in runs if r.exit <= t_star]
            evens = even_before[t_star]
            ok &= sum(r.depth for r in done) == t_star - evens
            ok &= len(done) <= evens + 1
            for cutoff in FLOOR_CUTOFFS:
                shallow = sum(r.depth for r in done if r.depth < cutoff)
                ok &= shallow <= (cutoff - 1) * (evens + 1)
            if t_star < t:
                d = run_at[t_star].depth
                ok &= t - t_star < d
                ok &= 2 ** (d + t_star) <= 3**t_star * 2**bits
                ok &= even_before[t] == evens
                inside += 1
            pairs += 1
        # after the first repeat: whole periods add whole cycle counts
        cycle = xs[sigma:tau]
        odd_cycle = sum(x & 1 for x in cycle)
        even_cycle = period - odd_cycle
        ok_cycle &= 2**period > 3**odd_cycle
        for t in range(tau, tau + 3 * period + 1):
            q, r = divmod(t - sigma, period)
            ok_cycle &= q >= 1
            ok_cycle &= even_before[t] == even_before[sigma + r] + q * even_cycle
    return ok, ok_cycle, pairs, inside


def rational_mass(
    num: int, q: int, steps: int, cutoff: int, eta: Fraction, *, small: bool
) -> tuple[int, int, list[int], bool]:
    """Follow x = num/q for a number of steps and add up the deep runs.

    Returns the total depth of the runs completed by the last time with
    depth >= cutoff and relative depth below eta (small) or at least eta
    (not small), the number of odd steps, the depths of all completed runs,
    and whether a state repeated. The height is h = log2(x + 1).
    """
    a, b = eta.numerator, eta.denominator
    mass = 0
    odd = 0
    depths = []
    seen = {num}
    repeated = False
    prev_even = True
    for t in range(steps):
        if num & 1:
            if prev_even:
                d = v2(num + q)
                if t + d <= steps:
                    depths.append(d)
                    below = 2 ** (d * b) * q**a < (num + q) ** a
                    if d >= cutoff and below == small:
                        mass += d
            odd += 1
            prev_even = False
            num = (3 * num + q) // 2
        else:
            prev_even = True
            num //= 2
        repeated |= num in seen
        seen.add(num)
    return mass, odd, depths, repeated


def check_rational_cycles() -> tuple[bool, list[str]]:
    """Control against clause (1): cycles of rationals with odd denominator."""
    ok = True
    lines = []
    for big_k, big_n in ((5, 8), (8, 13), (20, 32), (41, 65)):
        x = Fraction(3**big_k - 2**big_k, 2**big_n - 3**big_k)
        num, q = x.numerator, x.denominator
        ok &= x > 0 and q & 1 == 1
        periods = 3
        mass, odd, depths, _ = rational_mass(
            num, q, periods * big_n, big_k, Fraction(1, 2), small=False
        )
        ok &= depths == [big_k] * periods
        ok &= mass == odd == periods * big_k
        # the orbit returns to x after N steps, so every later period is the same
        y = x
        for i in range(big_n):
            if i < big_k:
                ok &= y.numerator & 1 == 1
                y = (3 * y + 1) / 2
            else:
                ok &= y.numerator % 2 == 0
                y = y / 2
        ok &= y == x
        # the analogue of clause (1) with zeta = 1/10 and B = 1000 at j periods:
        # mass = odd steps = j K, against (47/100) j K + B bits, where p < 37/100
        bits = max(num, q).bit_length()
        bound = 1000
        j = 1 + (100 * bound * bits) // (53 * big_k)
        ok &= 100 * j * big_k > 47 * j * big_k + 100 * bound * bits
        lines.append(
            f'    x = (3^{big_k} - 2^{big_k})/(2^{big_n} - 3^{big_k}): height {bits} bits, '
            f'depth {big_k} >= h/2, the bound with B = 1000 fails from period {j} on'
        )
    return ok, lines


def localized_start(d: int, reference: int, r: int, prime: int) -> tuple[int, int]:
    """Return num and q = prime^l with num/q following (1^d 0)^r near 2^d reference.

    A run of depth d and one even step send a bank v/q to v'/q with
    2^(d + 1) v' = 3^d v + q, so delta v + q is multiplied by 3^d / 2^(d + 1),
    delta = 3^d - 2^(d + 1). The word is followed when 2 (2^(d + 1))^r divides
    delta v + q; v is the member of that class, prime to the prime, in
    [q reference, q (reference + 1)).
    """
    delta = 3**d - 2 ** (d + 1)
    modulus = 2 * 2 ** ((d + 1) * r)
    period = prime * modulus
    q = prime
    while q <= period:
        q *= prime
    rho = (-q * pow(delta, -1, modulus)) % modulus
    v0 = next(
        rho + j * modulus for j in range(prime) if (rho + j * modulus) % prime == 1
    )
    v = q * reference + (v0 - q * reference) % period
    return (v << d) - q, q


def log5(q: int) -> int:
    """Return the number of times 5 divides into q before it reaches 1."""
    exponent = 0
    while q > 1:
        q //= 5
        exponent += 1
    return exponent


def follows(n: int, word: list[int]) -> bool:
    """Return whether the first terms of the orbit of n have the parities of word."""
    for bit in word:
        if n & 1 != bit:
            return False
        n = step(n)
    return True


def check_follower_class() -> bool:
    """Check by enumeration which integers follow the word (1^d 0)^r.

    They are the n with v_2(n + 1) = d whose bank m = (n + 1) / 2^d has
    delta m + 1 divisible by 2 (2^(d + 1))^(r - 1), delta = 3^d - 2^(d + 1).
    """
    ok = True
    for d in (2, 3, 4):
        delta = 3**d - 2 ** (d + 1)
        for r in (1, 2, 3):
            word = ([1] * d + [0]) * r
            modulus = 2 * 2 ** ((d + 1) * (r - 1))
            for n in range(1, 4 * 2 ** ((d + 1) * r)):
                bank = (n + 1) >> d
                in_class = v2(n + 1) == d and (delta * bank + 1) % modulus == 0
                ok &= follows(n, word) == in_class
    return ok


def check_localized(
    repeats: tuple[tuple[int, int], ...],
) -> tuple[bool, bool, list[str]]:
    """Control against (U): starts in Z[1/5] and the least integer on the same word."""
    ok = True
    ok_integer = True
    lines = []
    d = 6
    reference = 2**40 + 1
    eta = Fraction(1, 7)
    real_bits = 47
    for r, bound in repeats:
        steps = r * (d + 1)
        word = ([1] * d + [0]) * r
        num, q = localized_start(d, reference, r, 5)
        # the start: lowest terms, denominator a power of 5, real size below 2^47
        ok &= q == 5 ** log5(q) and num % 5 != 0 and num & 1 == 1
        ok &= 0 < num < q * 2**real_bits and num >= q * 2 ** (real_bits - 1)
        z = num
        for bit in word:
            ok &= z & 1 == bit
            z = (3 * z + q) // 2 if bit else z // 2
        mass, odd, depths, repeated = rational_mass(num, q, steps, d, eta, small=True)
        ok &= depths == [d] * r and not repeated
        ok &= mass == d * r == odd
        # the real-height analogue of (U) with the constant `bound` fails
        ok &= 40 * mass > steps + 40 * bound * real_bits
        lines.append(
            f'    r = {r}: denominator 5^{log5(q)}, real size {real_bits} bits, '
            f't = {steps}, deep mass = {mass}, 40 M - t = {40 * mass - steps} '
            f'> 40 * {bound} * {real_bits}'
        )
        # the least positive integer on the same word satisfies (U) with B = 1
        delta = 3**d - 2 ** (d + 1)
        # an integer follows the word exactly when 2 (2^(d + 1))^(r - 1)
        # divides delta m + 1 at its first bank m
        modulus = 2 * 2 ** ((d + 1) * (r - 1))
        bank = (-pow(delta, -1, modulus)) % modulus
        n = (bank << d) - 1
        ok_integer &= 0 < bank < modulus
        z = n
        for bit in word:
            ok_integer &= z & 1 == bit
            z = step(z)
        mass_n, _, depths_n, repeated_n = rational_mass(n, 1, steps, d, eta, small=True)
        ok_integer &= depths_n == [d] * r and not repeated_n
        ok_integer &= n.bit_length() >= steps - 10
        ok_integer &= 40 * mass_n <= steps + 40 * n.bit_length()
    return ok, ok_integer, lines


def main(argv: list[str] | None = None) -> int:
    """Run the L13772 checks."""
    parser = evidence_parser(
        'Exact checks of the proof steps of L13772 (deep odd runs of the shortcut map).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    chk = Checker()
    t0 = time.time()
    print(f'L13772 checks [{"quick" if quick else "full"}]')

    # 1. constants
    u = Fraction(63, 100)
    chk.check(
        'Constants: 3^5 < 2^8, 3^3 < 2^5, 3^2 > 2^3, 2^100 > 3^63, '
        '(63/100)^2 - (7/200)(63/100) > 1/3, 3^63092 < 2^100000 < 3^63093',
        3**5 < 2**8
        and 3**3 < 2**5
        and 3**2 > 2**3
        and 2**100 > 3**63
        and u * u - Fraction(7, 200) * u > Fraction(1, 3)
        and 3**63092 < 2**100000 < 3**63093,
    )

    # 2 and 3. bridges, groups and cuts
    limit = 511 if quick else 8191
    ok_bridge, ok_cut, count = check_bridges_and_cuts(limit)
    # five selections for each start; the other counts are those of the orbits
    if quick:
        expected = {
            'selections': 2555,
            'bridges': 10316,
            'groups': 30445,
            'cuts': 10520,
            'deep': 1082,
        }
    else:
        expected = {
            'selections': 40955,
            'bridges': 243273,
            'groups': 771944,
            'cuts': 187100,
            'deep': 21038,
        }
    chk.check(
        f'Section 1 on starts 1..{limit}: bridge identity, odd toll, toll size, '
        f'composed groups and real size ({count["bridges"]} bridges, '
        f'{count["groups"]} groups)',
        ok_bridge and count == expected,
    )
    chk.check(
        f'Section 2 on starts 1..{limit}: cut by a residue class, group sizes, '
        f'bank heights and the odd-step accounting ({count["cuts"]} cuts, '
        f'{count["deep"]} selections by depth)',
        ok_cut and count == expected,
    )

    # 4. exit accounting
    limit = 3000 if quick else 50000
    ok, pairs, pd_exits, late = check_exit_accounting(limit)
    expected_exits = (20156, 12183, 10870) if quick else (477926, 272480, 266170)
    chk.check(
        f'Section 3 on starts 1..{limit}: after a non-pd exit of a pd run the first '
        f'maximizer is the next pd run start, with 3 d > 2 G ({pairs} exits; '
        f'{pd_exits} pd exits set aside)',
        ok and (pairs, pd_exits, late) == expected_exits,
    )
    chk.check(
        f'The constant 5/2 of section 3 is not 2: {late} of those exits have the '
        'next exit at least 2 d later',
        late > 0,
    )

    # 5. the floor step
    limit = 500 if quick else 8000
    ok, ok_cycle, pairs, inside = check_floor_step(limit)
    expected_pairs = (18528, 4351) if quick else (456131, 109730)
    chk.check(
        f'Section 4 on starts 1..{limit}, every t up to the first repeat: run '
        f'accounting at t*, shallow runs, and the passage from t* to t '
        f'({pairs} pairs, {inside} inside a run)',
        ok and (pairs, inside) == expected_pairs,
    )
    chk.check(
        f'Section 4 on starts 1..{limit}, three periods after the first repeat: '
        'E_t = E_(sigma + r) + q E_cyc and 2^L > 3^K',
        ok_cycle,
    )

    # 6. the cutoff D cannot be 1
    xs = [1]
    for _ in range(2000):
        xs.append(step(xs[-1]))
    runs = completed_runs(xs)
    chk.check(
        'Orbit of 1 through t = 2000: every run has depth 1 = h, and their '
        'depths add up to the 1000 odd steps',
        all(r.depth == 1 and r.bank == 1 for r in runs)
        and sum(r.depth for r in runs) == 1000 == sum(x & 1 for x in xs[:2000]),
    )

    # 7. control against clause (1)
    ok, lines = check_rational_cycles()
    chk.check(
        'Control, rationals with odd denominator: on four cycles every odd step '
        'is in a run of depth K >= h/2, and the bound of clause (1) fails',
        ok,
    )
    print('\n'.join(lines))

    # 8. control against (U)
    repeats = ((16, 1), (64, 5)) if quick else ((16, 1), (64, 5), (256, 30))
    ok, ok_integer, lines = check_localized(repeats)
    chk.check(
        'Control, starts in Z[1/5] below 2^47: the word (1^6 0)^r is followed '
        'without a repeat, all runs have depth 6 < h/7, and the bound of (U) fails',
        ok,
    )
    print('\n'.join(lines))
    chk.check(
        'The integers that follow (1^d 0)^r are one class of banks modulo '
        '2 (2^(d + 1))^(r - 1), by enumeration for d = 2, 3, 4 and r = 1, 2, 3',
        check_follower_class(),
    )
    chk.check(
        'The least positive integer on the same words has at least 7r - 10 bits '
        'and satisfies the bound of (U) with B = 1',
        ok_integer,
    )

    # 9. the comparison with 2/5
    chk.check(
        'Comparison with 2/5: (3/2)^5 < 3^2, and (5/2)^5 > 5^2 for the multiplier 5',
        Fraction(3, 2) ** 5 < 9 and Fraction(5, 2) ** 5 > 25,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
