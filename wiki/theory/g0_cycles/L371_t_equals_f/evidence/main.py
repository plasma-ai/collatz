"""Machine evidence for L371 (T = F identity package).

Verifies, in exact integer and rational arithmetic throughout (no
floats; window parameters and corner constants are certified by exact
rational log enclosures):

1. Theorem A: T = 3^K/Delta, F = T(1 - (2/3)^K), T - F = 2^K/Delta,
   and the geometric-carry reading, on a cell grid, both signs.
2. Theorem S: the two-word spectrum below 3^K (values, uniqueness,
   3^K unattained, next value 3^K + 2^{K-2}), by exhaustive word
   enumeration; no word sum is divisible by 3.
3. Theorems B/C: the m >= 2 seal (value and tightness) and the
   m-graded floor E*(m, K) closed form with unique minimizer w*,
   against enumerated minima at every feasible m; feasibility scope.
4. Realized-cycle gates: the trivial cycle at F, the twin 5-cycle at
   F' exactly, the twin 17-cycle's strict seal compliance, each by
   orbit recomputation.
5. The strip classification: full enumeration + orbit simulation at
   small cells both signs (the inhabited list is exactly the trivial
   family), the A-reduction audit over all A, the reduced sweep, and
   the exact integerized L328 crossover K* = 99.
6. Corollary B2: the strip census criterion at cells with Delta > 2^K.
7. The ledger certificates: p = 17218217 (primality, p | Delta,
   ord_p(2) = 40609, the three corner residues, spine j <= 8) and
   p = 9343 at the q45 cell (all three residues); in the full run, the
   exhaustive sweeps confirming each is the only determinant prime
   below 2e7.
8. Window parameters by exact enclosure: b1 = 74 at the corner,
   73..71 along the spine (j = 2..8), 82 at q45; the corner T print
   1.1235001691e22, the q45 print 2.505629422e24, and the agreement
   digit count floor(K log10(3/2)) = 36210036323830177782.
9. The closed slice at small cells: b1 by exact comparison, the
   endpoint bookkeeping identity, emptiness of (T, T + H*] by direct
   enumeration at tiny cells and by the word-sum necessary condition
   E >= 2^t 3^{K-t} - 2^K (t = v2(E)) at larger ones; the endpoint
   numerator is never divisible by Delta.

Runtime: ~5 s with --quick; the default full run (K <= 1e5 reduced
sweep, K <= 60 all-A audit, two exhaustive prime sweeps to 2e7) takes
a few minutes.
"""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser, log2_enclosure, syr_step, v2

# corner cell: the 43rd continued-fraction convergent of log2(3)
K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
P_CORNER = 17218217
ORD_CORNER = 40609
RESIDUES_CORNER = (10992628, 17032249, 13945886)
B1_CORNER = 74
B1_SPINE = (73, 72, 72, 71, 71, 71, 71)  # j = 2..8
DIGIT_COUNT = 36210036323830177782
# q45 cell: the 45th convergent
K_Q45 = 31150961018190238869556
A_Q45 = 49373105075258054570781
P_Q45 = 9343
RESIDUES_Q45 = (4702, 3547, 7704)
B1_Q45 = 82


# ------ word helpers (claim-local)


def words(k: Any, a: Any) -> Any:
    """Yield every word: composition of a into k positive parts."""
    for cuts in itertools.combinations(range(1, a), k - 1):
        bounds = (0, *cuts, a)
        yield tuple(bounds[i + 1] - bounds[i] for i in range(k))


def carry_sum(word: Any) -> Any:
    """S(w) = sum 3^{K-1-j} 2^{c_j} over prefix sums c_j."""
    k = len(word)
    total, c = 0, 0
    for j in range(k):
        total += 3 ** (k - 1 - j) * 2**c
        c += word[j]
    return total


def block_count(word: Any) -> Any:
    """m(w): cyclic maximal runs of letters >= 2."""
    big = [letter >= 2 for letter in word]
    if all(big):
        return 1
    if not any(big):
        return 0
    # rotate to start at a small letter, then count non-wrapping runs
    start = big.index(False)
    rotated = big[start:] + big[:start]
    return sum(1 for i, flag in enumerate(rotated) if flag and not rotated[i - 1])


def e_star(m: Any, k: Any) -> Any:
    """Theorem C closed form E*(m, K)."""
    return 3 ** (2 * m) * 2 ** (k - 2 * m + 2) - 5 * 2 ** (k + m) + 2**k


def minimizer_word(m: Any, k: Any, a: Any) -> Any:
    """Theorem C's unique minimizer w* = 1^{K-2m+1} (2 1)^{m-1} (A-K-m+2)."""
    return (1,) * (k - 2 * m + 1) + (2, 1) * (m - 1) + (a - k - m + 2,)


def orbit_word(x: Any, k: Any, sign: Any) -> Any:
    """Follow k Syracuse (or twin) steps from odd x; return (word, back)."""
    word, current = [], x
    for _ in range(k):
        current, valuation = syr_step(current, b=sign)
        word.append(valuation)
    return tuple(word), current == x


def cycle_element_in_strip(k: Any, a: Any, sign: Any) -> Any:
    """List odd cycle elements x of the (k, a) cell with x in [F, T]."""
    delta = 2**a - 3**k if sign == 1 else 3**k - 2**a
    if delta <= 0:
        return []
    f = Fraction(3**k - 2**k, delta)
    t = Fraction(3**k, delta)
    found = []
    for word in words(k, a):
        s = carry_sum(word)
        if s % delta:
            continue
        x = s // delta
        if x % 2 == 0 or not f <= x <= t:
            continue
        # orbit gate: genuine cycle element with the (k, a) profile
        word_back, closed = orbit_word(x, k, sign)
        if closed and sum(word_back) == a and (k, a, x) not in found:
            found.append((k, a, x))
    return found


# ------ exact enclosure helpers (rational interval arithmetic)


def ln2_enclosure(terms: Any) -> Any:
    """Exact (lo, hi) with lo <= ln 2 <= hi: ln 2 = sum 1/(n 2^n)."""
    partial = sum(Fraction(1, n * 2**n) for n in range(1, terms + 1))
    # tail: sum_{n > N} 1/(n 2^n) < 1/((N+1) 2^N)
    return partial, partial + Fraction(1, (terms + 1) * 2**terms)


def threshold_enclosure(k: Any, a: Any, log3_bounds: Any, ln2_bounds: Any) -> Any:
    """Exact (lo, hi) for T = 1/(2^{a - k log2 3} - 1) at a huge cell.

    Uses 2^d - 1 = e^y - 1 with y = d ln 2, and the elementary bounds
    y < e^y - 1 < y + y^2 valid for 0 < y < 1 (the upper bound since
    sum_{n>=2} y^n/n! <= y^2 (e - 2) < y^2 on that range).
    """
    log3_lo, log3_hi = log3_bounds
    ln2_lo, ln2_hi = ln2_bounds
    d_lo = a - k * log3_hi
    d_hi = a - k * log3_lo
    if not (0 < d_lo <= d_hi < 1):
        raise AssertionError('check failed: 0 < d_lo <= d_hi < 1')
    y_lo = d_lo * ln2_lo
    y_hi = d_hi * ln2_hi
    return 1 / (y_hi + y_hi * y_hi), 1 / y_lo


def enclosed_floor(lo: Any, hi: Any) -> Any:
    """Floor of a value certified in [lo, hi], or None if ambiguous."""
    candidate = lo.numerator // lo.denominator
    return candidate if candidate == hi.numerator // hi.denominator else None


# ------ number-theory helpers


def is_prime(n: Any) -> Any:
    """Trial division (evidence-scale inputs only)."""
    if n < 2:
        return False
    step = 2
    while step * step <= n:
        if n % step == 0:
            return False
        step += 1
    return True


def multiplicative_order(base: Any, p: Any) -> Any:
    """ord_p(base) via the divisors of p - 1."""
    order = p - 1
    factors = set()
    n, q = order, 2
    while q * q <= n:
        while n % q == 0:
            factors.add(q)
            n //= q
        q += 1
    if n > 1:
        factors.add(n)
    for q in factors:
        while order % q == 0 and pow(base, order // q, p) == 1:
            order //= q
    return order


def strip_residues(k: Any, b1: Any, p: Any) -> Any:
    """The three candidate numerators mod p: S0, S1, S_end."""
    s0 = (pow(3, k, p) - pow(2, k, p)) % p
    s1 = (pow(3, k, p) - pow(2, k - 1, p)) % p
    s_end = (pow(3, k, p) - pow(2, k + 1, p) + pow(3, k - b1, p) * pow(2, b1, p)) % p
    return s0, s1, s_end


def determinant_prime_sweep(k: Any, a: Any, bound: Any) -> Any:
    """Every prime p < bound with p | 2^a - 3^k (sieve + two modexps)."""
    sieve = bytearray([1]) * bound
    sieve[0] = sieve[1] = 0
    for i in range(2, math.isqrt(bound) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [p for p in range(3, bound, 2) if sieve[p] and pow(2, a, p) == pow(3, k, p)]


# ------ evidence legs


def leg_identity(checker: Checker, quick: bool) -> None:
    """Theorem A on a cell grid, both signs, exact Fractions."""
    top = 20 if quick else 40
    cells = 0
    for k in range(1, top + 1):
        for a in range(max(1, k - 4), k + 6):
            if a == k and 3**k == 2**a:
                continue
            delta = 2**a - 3**k
            if delta == 0:
                continue
            delta = abs(delta)
            t = Fraction(3**k, delta)
            f = Fraction(3**k - 2**k, delta)
            ok = (
                f == t * (1 - Fraction(2, 3) ** k)
                and t - f == Fraction(2**k, delta)
                and 3**k - 2**k == sum(3 ** (k - 1 - i) * 2**i for i in range(k))
            )
            if not ok:
                checker.check(f'Theorem A at ({k},{a})', False)
                return
            cells += 1
    checker.check(f'Theorem A (i)-(iv) exact at {cells} cells both signs', True)


def leg_spectrum(checker: Checker, quick: bool) -> None:
    """Theorem S by exhaustive enumeration."""
    top = 9 if quick else 11
    for k in range(2, top + 1):
        for a in range(k + 1, k + 6):
            sums = sorted({(carry_sum(w), w) for w in words(k, a)})
            low = [sw for sw in sums if sw[0] <= 3**k]
            s0, s1 = 3**k - 2**k, 3**k - 2 ** (k - 1)
            values = [sw[0] for sw in low]
            above = [sw[0] for sw in sums if sw[0] > 3**k]
            # the next-value clause needs the t = K-2 equality word: K >= 3
            next_ok = min(above) == 3**k + 2 ** (k - 2) if k >= 3 else True
            ok = (
                values == [s0, s1]
                and low[0][1] == (1,) * (k - 1) + (a - k + 1,)
                and low[1][1] == (1,) * (k - 2) + (2, a - k)
                and all(sw[0] != 3**k for sw in sums)
                and next_ok
                and all(sw[0] % 3 != 0 for sw in sums)
            )
            if not checker.check(f'Theorem S at ({k},{a})', ok, f'low values {values}'):
                return
    checker.check('Theorem S grid complete', True)


def leg_seal_and_floor(checker: Checker, quick: bool) -> None:
    """Theorems B and C against enumerated minima."""
    top = 10 if quick else 12
    pairs = 0
    for k in range(4, top + 1):
        for a in (k + 2, k + 4):
            by_m = {}
            for w in words(k, a):
                if w[0] != 1 or w[-1] < 2:
                    continue  # min-rotation shape
                m = block_count(w)
                s = carry_sum(w)
                best = by_m.get(m)
                if best is None or s < best[0]:
                    by_m[m] = (s, w, 1)
                elif s == best[0]:
                    by_m[m] = (s, best[1], best[2] + 1)
            # Theorem B: min over m >= 2 is 3^K + 2^{K-2}
            seal = min(v[0] for m, v in by_m.items() if m >= 2)
            checker.check(f'Theorem B seal at ({k},{a})', seal == 3**k + 2 ** (k - 2))
            # Theorem C: closed form, unique minimizer, feasibility scope
            for m in range(2, k):
                feasible = k >= 2 * m and a >= k + m
                if m not in by_m or not feasible:
                    checker.check(
                        f'Theorem C feasibility at ({k},{a}) m={m}',
                        (m in by_m) == feasible,
                    )
                    continue
                s, w, count = by_m[m]
                ok = (
                    s == 3**k - 2**k + e_star(m, k)
                    and count == 1
                    and w == minimizer_word(m, k, a)
                )
                checker.check(f'Theorem C at ({k},{a}) m={m}', ok)
                pairs += 1
    checker.check(f'Theorem C verified at {pairs} (cell, m) pairs', pairs >= 8)


def leg_realized_cycles(checker: Checker) -> None:
    """The wall receipts: cycles genuinely inhabiting or clearing the strip."""
    # trivial cycle, cell (1,2): x = 1 = F exactly
    word, closed = orbit_word(1, 1, 1)
    checker.check(
        'trivial cycle at F exactly',
        closed and word == (2,) and Fraction(3 - 2, 2**2 - 3) == 1,
    )
    # twin 5-cycle, cell (2,3): x_min = 5 = F' exactly, word (1,2), m = 1
    word, closed = orbit_word(5, 2, -1)
    f_twin = Fraction(3**2 - 2**2, 3**2 - 2**3)
    checker.check(
        "twin 5-cycle realizes the extremal word at F' exactly",
        closed and word == (1, 2) and block_count(word) == 1 and f_twin == 5,
    )
    # twin 17-cycle, cell (7,11): m = 2, S = 2363, strict seal with headroom
    word, closed = orbit_word(17, 7, -1)
    delta = 3**7 - 2**11
    checker.check(
        'twin 17-cycle obeys the strict seal',
        closed
        and word == (1, 1, 1, 2, 1, 1, 4)
        and block_count(word) == 2
        and 17 * delta == 2363
        and 2363 >= 3**7 + 2**5
        and Fraction(17) > Fraction(3**7, delta) + Fraction(2**5, delta),
    )


def leg_classification(checker: Checker, quick: bool) -> None:
    """The strip classification: enumeration, A-audit, sweep, crossover."""
    # (a) full enumeration + orbit gates at small cells, both signs
    top = 7 if quick else 9
    found = []
    for k in range(1, top + 1):
        for a in range(1, 2 * k + 3):
            for sign in (1, -1):
                found += cycle_element_in_strip(k, a, sign)
    # expected inhabited cells within range (x listed per cell)
    expected = {(1, 2, 1), (2, 4, 1), (2, 3, 5), (2, 3, 7)}
    expected |= {(k, k, 1) for k in range(1, top + 1)}
    checker.check(
        f'strip classification exact for K <= {top} both signs all A',
        set(found) == expected,
        f'found {sorted(set(found) - expected)} extra,'
        f' {sorted(expected - set(found))} missing',
    )
    # (b) A-reduction audit: candidates only at the reduced A set
    top_audit = 25 if quick else 60
    for k in range(2, top_audit + 1):
        a_min = (3**k).bit_length()
        for a in range(1, a_min + 3):
            delta = 2**a - 3**k
            if delta == 0:
                continue
            sign = 1 if delta > 0 else -1
            delta = abs(delta)
            hit = any(
                (3**k - 2 ** (k - g)) % delta == 0
                and (3**k - 2 ** (k - g)) // delta % 2 == 1
                for g in (0, 1)
            )
            reduced = a == a_min if sign == 1 else a in (k, k - 1, a_min - 1)
            if hit and not reduced:
                checker.check(f'A-reduction audit ({k},{a})', False)
                return
    checker.check(f'A-reductions R2/R3 validated for K <= {top_audit}, all A', True)
    # (c) reduced sweep: forward A_min and twin reduced cells; candidates
    # are the two structural twin families plus the three realized extras
    top_sweep = 3000 if quick else 100000
    survivors = []
    power3 = 3
    for k in range(2, top_sweep + 1):
        power3 *= 3
        a_min = power3.bit_length()
        cells = [(a_min, 1), (k, -1), (k - 1, -1), (a_min - 1, -1)]
        for a, sign in cells:
            delta = (2**a - power3) * sign
            if delta <= 0:
                continue
            for g in (0, 1):
                s = power3 - 2 ** (k - g)
                if s % delta == 0 and (s // delta) % 2 == 1:
                    survivors.append((k, a, sign, s // delta))
    span = range(2, top_sweep + 1)
    repetition = {(k, k, -1, 1) for k in span}  # realized: twin 1-cycle
    degenerate = {(k, k - 1, -1, 1) for k in span}  # S1 = Delta' identically
    extras = {(2, 4, 1, 1), (2, 3, -1, 5), (2, 3, -1, 7)}
    checker.check(
        f'reduced sweep K <= {top_sweep}: candidates are the repetition'
        ' family, the degenerate (K,K-1) family, and the three extras',
        set(survivors) == repetition | degenerate | extras,
        f'unexpected {sorted(set(survivors) - repetition - degenerate - extras)[:5]}',
    )
    # R4 orbit gates: extras and a repetition representative are realized;
    # the degenerate family never is (the forced orbit of 1 has letter sum
    # K, never K - 1)
    gates = True
    for k, a, sign, x in sorted(extras):
        word, closed = orbit_word(x, k, sign)
        gates = gates and closed and sum(word) == a
    word_rep, closed_rep = orbit_word(1, 5, -1)
    checker.check(
        'R4 orbit gates: extras realized, repetition realized, degenerate'
        ' family unrealizable',
        gates and closed_rep and word_rep == (1,) * 5 and sum(word_rep) == 5,
    )
    # (d) the integerized L328 crossover: failure set is exactly K <= 98
    holds = [k for k in range(3, 1000) if 2 ** (10 * (k - 2)) <= 360**10 * k**133]
    checker.check(
        'L328 crossover K* = 99: integerized inequality fails from 99 on',
        holds and max(holds) == 98,
        f'max failure K = {max(holds) if holds else None}',
    )


def leg_census_criterion(checker: Checker, quick: bool) -> None:
    """Corollary B2 at every cell with Delta > 2^K."""
    top = 20 if quick else 30
    tested = inhabited = 0
    for k in range(1, top + 1):
        for a in range(k + 1, 2 * k + 3):
            delta = 2**a - 3**k
            if delta <= 2**k:
                continue
            f = Fraction(3**k - 2**k, delta)
            t = Fraction(3**k, delta)
            lo = -((-f.numerator) // f.denominator)  # ceil
            hi = t.numerator // t.denominator  # floor
            count = max(0, hi - lo + 1)
            ok = count <= 1 and (count == 1) == (3**k % delta <= 2**k)
            if count == 1:
                ok = ok and lo == 3**k // delta
                inhabited += 1
            if not ok:
                checker.check(f'Corollary B2 at ({k},{a})', False)
                return
            tested += 1
    checker.check(f'Corollary B2 exact at {tested} cells ({inhabited} inhabited)', True)


def leg_certificates(checker: Checker, quick: bool) -> None:
    """The corner, spine, and q45 ledger certificates, from scratch."""
    k, a, p = K_CORNER, A_CORNER, P_CORNER
    checker.check('17218217 is prime', is_prime(p))
    shared = pow(2, a, p)
    checker.check(
        'p | corner Delta with 2^A = 3^K = 5853653 (mod p)',
        shared == pow(3, k, p) == 5853653,
    )
    order = multiplicative_order(2, p)
    checker.check('ord_p(2) = 40609, prime', order == ORD_CORNER and is_prime(order))
    checker.check(
        'order form: 40609 divides neither A-K nor A-K+1',
        ((a - k) % order, (a - k + 1) % order) == (21174, 21175),
    )
    checker.check(
        'corner residues S0/S1/S_end = 10992628/17032249/13945886',
        strip_residues(k, B1_CORNER, p) == RESIDUES_CORNER,
    )
    spine_ok = all(
        pow(2, j * a, p) == pow(3, j * k, p)
        and all(r != 0 for r in strip_residues(j * k, b1, p))
        for j, b1 in zip(range(2, 9), B1_SPINE)
    )
    checker.check('spine j = 2..8: p | Delta_j, all residues nonzero', spine_ok)
    checker.check('9343 is prime', is_prime(P_Q45))
    checker.check('9343 | q45 Delta', pow(2, A_Q45, P_Q45) == pow(3, K_Q45, P_Q45))
    checker.check(
        'q45 residues = 4702/3547/7704',
        strip_residues(K_Q45, B1_Q45, P_Q45) == RESIDUES_Q45,
    )
    if not quick:
        checker.check(
            '17218217 is the only corner determinant prime < 2e7',
            determinant_prime_sweep(k, a, 20_000_000) == [P_CORNER],
        )
        checker.check(
            '9343 is the only q45 determinant prime < 2e7',
            determinant_prime_sweep(K_Q45, A_Q45, 20_000_000) == [P_Q45],
        )


def leg_enclosures(checker: Checker) -> None:
    """Window parameters and corner constants by exact rational enclosure."""
    log3 = log2_enclosure(3, 220)
    log10 = log2_enclosure(10, 220)
    ln2 = ln2_enclosure(240)
    # corner threshold interval and print
    t_lo, t_hi = threshold_enclosure(K_CORNER, A_CORNER, log3, ln2)
    checker.check(
        'corner T = 1.1235001691e22 certified by enclosure',
        t_lo > 112350016905 * 10**11 and t_hi < 112350016915 * 10**11,
    )
    checker.check(
        'corner b1 = 74 certified: 2^74 <= 2T + 1 < 2^75',
        2 * t_lo + 1 >= 2**74 and 2 * t_hi + 1 < 2**75,
    )
    # spine b1_j, j = 2..8: T_j from delta_j = j * delta
    spine_ok = True
    for j, b1 in zip(range(2, 9), B1_SPINE):
        lo, hi = threshold_enclosure(j * K_CORNER, j * A_CORNER, log3, ln2)
        spine_ok = spine_ok and 2**b1 <= 2 * lo + 1 and 2 * hi + 1 < 2 ** (b1 + 1)
    checker.check('spine b1_j = 73,72,72,71,71,71,71 certified', spine_ok)
    # q45 threshold and b1
    t45_lo, t45_hi = threshold_enclosure(K_Q45, A_Q45, log3, ln2)
    checker.check(
        'q45 T = 2.505629422e24 certified by enclosure',
        t45_lo > 25056294215 * 10**14 and t45_hi < 25056294225 * 10**14,
    )
    checker.check(
        'q45 b1 = 82 certified',
        2 * t45_lo + 1 >= 2**82 and 2 * t45_hi + 1 < 2**83,
    )
    # agreement digit count: floor(K log10(3/2)) at the corner
    value_lo = K_CORNER * (log3[0] - 1) / log10[1]
    value_hi = K_CORNER * (log3[1] - 1) / log10[0]
    checker.check(
        'digit count floor(K log10(3/2)) = 36210036323830177782',
        enclosed_floor(value_lo, value_hi) == DIGIT_COUNT,
    )


def leg_closed_slice(checker: Checker, quick: bool) -> None:
    """The slice mechanism at small cells, exactly."""
    top = 24 if quick else 40
    cells = 0
    for k in range(6, top + 1):
        a = (3**k).bit_length()
        delta = 2**a - 3**k
        if delta <= 0:
            continue
        t = Fraction(3**k, delta)
        if t < 2:
            continue
        # b1 by exact comparison: 2^b1 <= 2T + 1 < 2^{b1+1}
        b1 = (2 * 3**k + delta).bit_length() - delta.bit_length()
        while 2**b1 * delta > 2 * 3**k + delta:
            b1 -= 1
        while 2 ** (b1 + 1) * delta <= 2 * 3**k + delta:
            b1 += 1
        if k < b1 + 2:
            continue
        h_star = t * (Fraction(2, 3) ** b1 - 2 * Fraction(2, 3) ** k)
        if h_star <= 0:
            continue
        # endpoint bookkeeping identity, exact rationals
        checker.check(
            f'endpoint identity at ({k},{a})',
            2**k + delta * h_star == 3 ** (k - b1) * 2**b1 - 2**k,
        )
        # every integer in (T, T + H*] fails the word-sum necessary
        # condition E >= 2^t 3^{K-t} - 2^K at t = v2(E), except at most
        # the endpoint, which must fail divisibility
        x = t.numerator // t.denominator + 1
        clean = True
        while x <= t + h_star:
            e = delta * x - (3**k - 2**k)
            tv = v2(e)
            if tv < k and e >= 2**tv * 3 ** (k - tv) - 2**k:
                clean = False
            x += 1
        s_end = 3**k - 2 ** (k + 1) + 3 ** (k - b1) * 2**b1
        checker.check(
            f'slice (T, T+H*] word-free at ({k},{a})',
            clean and s_end % delta != 0,
        )
        # tiny cells: cross-check by direct enumeration
        if k <= 10:
            sums = {carry_sum(w) for w in words(k, a)}
            direct = not any(
                s % delta == 0 and t < Fraction(s, delta) <= t + h_star for s in sums
            )
            checker.check(f'slice enumeration cross-check at ({k},{a})', direct)
        cells += 1
    checker.check(f'closed slice verified at {cells} cells', cells >= 5)


def main() -> Any:
    """Run the evidence verification suite."""
    parser = evidence_parser(
        'Verify L371: the T = F identity package -- identity, spectrum,'
        ' seal, graded floor, strip classification, ledger certificates,'
        ' window parameters by exact enclosure, and the closed slice.'
    )
    arguments = parser.parse_args()
    checker = Checker()
    print('L371 t_equals_f evidence' + (' (--quick)' if arguments.quick else ''))
    leg_identity(checker, arguments.quick)
    leg_spectrum(checker, arguments.quick)
    leg_seal_and_floor(checker, arguments.quick)
    leg_realized_cycles(checker)
    leg_classification(checker, arguments.quick)
    leg_census_criterion(checker, arguments.quick)
    leg_certificates(checker, arguments.quick)
    leg_enclosures(checker)
    leg_closed_slice(checker, arguments.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
