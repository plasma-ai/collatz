#!/usr/bin/env python3
# 121.1
"""Exact checks for plan 121.1's carry-spectrum gap instrument.

The mechanism under test is a meet-in-the-middle (MITM) successor/predecessor
query.  It never constructs a full carry spectrum: an exponent cut partitions
each word uniquely, and binary searches query the two half spectra.  Full
enumeration appears only in the independent small-cell verification controls.

The new F4 check proves an exact wall for quotient-blind residue/Fourier
compression of either half list.  Such a compression receives the complete
push-forward modulo Delta (equivalently, all of its finite Fourier data) and a
query only modulo Delta.  It therefore cannot distinguish y from y+Delta,
whereas actual half-list successors do distinguish them.  The wall is tested
on literal half lists, not on synthetic replacements.

All verdict arithmetic is exact Python integer arithmetic.  The optional
output directory defaults beside this file, as required by the attack brief.
"""

from __future__ import annotations

import argparse
import bisect
import itertools
import json
import math
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

CORNER_K = 205632218873398596256
CORNER_A = 325919355854421968365
CORNER_T0 = 11235001691093021257301
CORNER_XSTAR = 17233559145553948757361


def check(name: str, condition: bool, detail: str = '') -> None:
    """Assert ``condition`` unconditionally and print a PASS line."""
    if not condition:
        raise AssertionError(f'FAIL: {name}: {detail}')
    suffix = f' :: {detail}' if detail else ''
    print(f'[PASS] {name}{suffix}')


def carry(qs: tuple[int, ...], base: int = 3) -> int:
    """Literal base-b carry sum with q_1 < ... < q_K."""
    k = len(qs)
    return sum(base ** (k - 1 - i) * (1 << q) for i, q in enumerate(qs))


def brute_values(a: int, k: int, base: int = 3) -> list[int]:
    """Independent validation census; never used by the MITM mechanism."""
    return sorted(carry(qs, base) for qs in itertools.combinations(range(a), k))


def brute_neighbors(values: list[int], target: int) -> tuple[int | None, int | None]:
    """Return exact predecessor and successor of ``target`` in sorted ``values``."""
    i = bisect.bisect_left(values, target)
    lower = values[i - 1] if i and (i == len(values) or values[i] != target) else None
    if i < len(values) and values[i] == target:
        return target, target
    upper = values[i] if i < len(values) else None
    return lower, upper


@dataclass(frozen=True)
class HalfState:
    """One half-spectrum carry contribution and its exponent tuple."""

    value: int
    exponents: tuple[int, ...]


@dataclass
class Bucket:
    """One cut-count bucket holding sorted low and high half-spectra."""

    r: int
    low: list[HalfState]
    high: list[HalfState]


@dataclass
class NeighborResult:
    """Exact predecessor/successor query result from MITM half-spectra."""

    lower: int | None
    upper: int | None
    lower_word: tuple[int, ...] | None
    upper_word: tuple[int, ...] | None
    pair_queries: int
    half_states: int
    represented_words: int

    def lower_gap(self, target: int) -> int | None:
        """Return ``target - lower`` if a predecessor exists."""
        return None if self.lower is None else target - self.lower

    def upper_gap(self, target: int) -> int | None:
        """Return ``upper - target`` if a successor exists."""
        return None if self.upper is None else self.upper - target


def mitm_buckets(a: int, k: int, base: int = 3) -> list[Bucket]:
    """Build the two half spectra, but no full-word pair sums.

    The cut is on exponent positions.  r is the number of selected exponents
    below the cut, so every full word belongs to exactly one bucket.
    """
    cut = a // 2
    out: list[Bucket] = []
    r_min = max(0, k - (a - cut))
    r_max = min(k, cut)
    for r in range(r_min, r_max + 1):
        low: list[HalfState] = []
        high: list[HalfState] = []
        for qs in itertools.combinations(range(cut), r):
            value = sum(base ** (k - 1 - i) * (1 << q) for i, q in enumerate(qs))
            low.append(HalfState(value, qs))
        for qs in itertools.combinations(range(cut, a), k - r):
            value = sum(base ** (k - 1 - (r + j)) * (1 << q) for j, q in enumerate(qs))
            high.append(HalfState(value, qs))
        low.sort(key=lambda s: s.value)
        high.sort(key=lambda s: s.value)
        out.append(Bucket(r, low, high))
    return out


def neighbors_from_buckets(buckets: list[Bucket], target: int) -> NeighborResult:
    """Exact predecessor/successor by half-state binary searches.

    At most two pair sums per low half-state are constructed (one lower, one
    upper boundary).  In particular, no cartesian product is materialized.
    """
    best_lo: tuple[int, tuple[int, ...]] | None = None
    best_hi: tuple[int, tuple[int, ...]] | None = None
    queries = 0
    half_states = 0
    represented = 0
    for bucket in buckets:
        hs = [s.value for s in bucket.high]
        half_states += len(bucket.low) + len(bucket.high)
        represented += len(bucket.low) * len(bucket.high)
        for left in bucket.low:
            queries += 1
            i = bisect.bisect_left(hs, target - left.value)
            if i < len(bucket.high):
                total = left.value + bucket.high[i].value
                word = left.exponents + bucket.high[i].exponents
                if best_hi is None or total < best_hi[0]:
                    best_hi = (total, word)
            j = bisect.bisect_right(hs, target - left.value) - 1
            if j >= 0:
                total = left.value + bucket.high[j].value
                word = left.exponents + bucket.high[j].exponents
                if best_lo is None or total > best_lo[0]:
                    best_lo = (total, word)
    return NeighborResult(
        None if best_lo is None else best_lo[0],
        None if best_hi is None else best_hi[0],
        None if best_lo is None else best_lo[1],
        None if best_hi is None else best_hi[1],
        queries,
        half_states,
        represented,
    )


def mitm_neighbors(a: int, k: int, base: int, target: int) -> NeighborResult:
    """Query exact neighbors of ``target`` using fresh MITM buckets."""
    return neighbors_from_buckets(mitm_buckets(a, k, base), target)


def bezout_ladder(a: int, k: int, modulus: int, base: int = 3) -> tuple[int, int, int]:
    """Return u,v,G with k*u-a*v=1 and G=2^u*base^(-v)."""
    if math.gcd(a, k) != 1 or modulus <= 1:
        raise ValueError('the Bezout ladder requires gcd(a,k)=1 and modulus>1')
    u = pow(k, -1, a)
    v = (k * u - 1) // a
    if k * u - a * v != 1:
        raise AssertionError(f'Bezout identity failed: {k}*{u} - {a}*{v} != 1')
    g = pow(2, u, modulus) * pow(base, -v, modulus) % modulus
    return u, v, g


def normal_form(
    qs: tuple[int, ...],
    a: int,
    modulus: int,
    base: int = 3,
    wrong_index: bool = False,
) -> int:
    """Evaluate beta sum G^z in the theta-compatible normalized convention.

    Correct: z_i = K q_i - A(i-1), beta=base^(K-1), with Python i=0.
    Mutation: z_i = K q_i - A i - A (one-site index shifted while beta is
    held fixed).  The mutation is deliberately the common off-by-one trap.
    """
    k = len(qs)
    _, _, g = bezout_ladder(a, k, modulus, base)
    beta = pow(base, k - 1, modulus)
    shift = 1 if wrong_index else 0
    return (
        beta
        * sum(pow(g, k * q - a * (i + shift), modulus) for i, q in enumerate(qs))
        % modulus
    )


def exact_z_alphabet(a: int, k: int) -> set[int]:
    """Exact union of attainable single-site normalized exponents."""
    return {k * q - a * s for s in range(k) for q in range(s, a - k + s + 1)}


def z_from_words(a: int, k: int) -> set[int]:
    """Collect all single-site normalized exponents realized over all words."""
    out: set[int] = set()
    for qs in itertools.combinations(range(a), k):
        out.update(k * q - a * i for i, q in enumerate(qs))
    return out


def convergents(terms: list[int]) -> tuple[list[int], list[int]]:
    """Numerator/denominator recurrence for a finite continued fraction."""
    p = [terms[0], terms[0] * terms[1] + 1]
    q = [1, terms[1]]
    for j in range(2, len(terms)):
        p.append(terms[j] * p[-1] + p[-2])
        q.append(terms[j] * q[-1] + q[-2])
    return p, q


def standard_words(terms: list[int]) -> list[tuple[int, ...]]:
    """The defining recursion s_0=(1), s_1=(2), s_j=s_(j-1)^a_j s_(j-2)."""
    words: list[tuple[int, ...]] = [(1,), (2,)]
    for j in range(2, len(terms)):
        words.append(words[-1] * terms[j] + words[-2])
    return words


def phased_mechanical_exponent_word(p: int, q: int, parity: int) -> tuple[int, ...]:
    """Exponent word with phase t=p-q-[j odd], from prefix floors."""
    ones = p - q
    t = ones - parity
    return tuple(1 + bit for bit in mechanical_binary_word(ones, q, t))


def mechanical_binary_word(ones: int, length: int, phase: int) -> tuple[int, ...]:
    """Binary mechanical word specified by all exact prefix floors."""
    if not (0 <= ones <= length and 0 <= phase < length):
        raise ValueError('mechanical parameters outside their defining range')
    prefix = [(n * ones + phase) // length for n in range(length + 1)]
    word = tuple(prefix[n + 1] - prefix[n] for n in range(length))
    if any(bit not in (0, 1) for bit in word):
        raise AssertionError('mechanical prefix increments are not binary')
    return word


def half_successor(
    states: list[HalfState], target: int
) -> tuple[int | None, int | None]:
    """Successor and oriented upper gap in one already-sorted half list."""
    values = [state.value for state in states]
    i = bisect.bisect_left(values, target)
    if i == len(values):
        return None, None
    return values[i], values[i] - target


def residue_histogram(
    states: list[HalfState], modulus: int
) -> tuple[tuple[int, int], ...]:
    """Complete push-forward of a half-list counting measure modulo modulus."""
    counts: dict[int, int] = {}
    for state in states:
        residue = state.value % modulus
        counts[residue] = counts.get(residue, 0) + 1
    return tuple(sorted(counts.items()))


def quotient_blind_key(bucket: Bucket, target: int, modulus: int) -> tuple[object, ...]:
    """All data allowed to the named F4 residue/Fourier-only query class."""
    return bucket.r, residue_histogram(bucket.high, modulus), target % modulus


def centered_offsets(
    values: list[int], target: int, radius: int = 3
) -> tuple[int, ...]:
    """A fixed-size target-centered local spectrum window for a control."""
    i = bisect.bisect_left(values, target)
    if i < radius or i + radius > len(values):
        raise ValueError('target does not have a full centered window')
    return tuple(value - target for value in values[i - radius : i + radius])


def anchor_free(vector: tuple[int, ...]) -> tuple[int, ...]:
    """Remove the scalar uniform displacement from a local offset vector."""
    return tuple(value - vector[0] for value in vector)


def cyclic_blocks(letters: tuple[int, ...]) -> int:
    """Count cyclic blocks of letters with value at least 2."""
    flags = [x >= 2 for x in letters]
    if all(flags):
        return 1
    return sum(flags[i] and not flags[i - 1] for i in range(len(flags)))


def check_floor_laws(a: int, k: int, values: list[int]) -> None:
    """Verify the L371 two-word floor, upper rung, and graded rungs."""
    below = sorted({v for v in values if v <= 3**k})
    expected = [3**k - 2**k]
    if k >= 2 and a >= k + 1:
        expected.append(3**k - 2 ** (k - 1))
    check(f'L371 two-word floor at ({a},{k})', below == expected, f'below={below}')
    above = min(v for v in values if v > 3**k)
    check(
        f'L371 first upper rung at ({a},{k})',
        above == 3**k + 2 ** (k - 2),
        f'above={above}',
    )

    for m in range(2, k // 2 + 1):
        if a < k + m:
            continue
        candidates: list[int] = []
        for qs in itertools.combinations(range(a), k):
            if qs[0] != 0:
                continue
            letters = (*(qs[i + 1] - qs[i] for i in range(k - 1)), a - qs[-1])
            if letters[0] == 1 and letters[-1] >= 2 and cyclic_blocks(letters) == m:
                candidates.append(carry(qs))
        e_star = 3 ** (2 * m) * 2 ** (k - 2 * m + 2) - 5 * 2 ** (k + m) + 2**k
        expected_min = 3**k - 2**k + e_star
        check(
            f'L371 m={m} graded rung at ({a},{k})',
            min(candidates) == expected_min,
            f'min={min(candidates)} expected={expected_min}',
        )


def reachable_analogues(max_a: int = 24) -> list[tuple[int, int]]:
    """Enumerate reachable analogue cells ``(A, K)`` with ``A <= max_a``."""
    out: list[tuple[int, int]] = []
    for a in range(1, max_a + 1):
        for k in range(1, a):
            d = 2**a - 3**k
            if d > 0 and 3**k // d >= 1:
                out.append((a, k))
    return out


def verify_mitm_against_brute(
    a: int,
    k: int,
    base: int,
    targets: Iterable[int],
) -> tuple[list[dict], int, int]:
    """Cross-check MITM predecessor/successor queries against brute enumeration."""
    buckets = mitm_buckets(a, k, base)
    values = brute_values(a, k, base)  # validation path only
    rows: list[dict] = []
    max_states = max_queries = 0
    for target in targets:
        got = neighbors_from_buckets(buckets, target)
        want_lo, want_hi = brute_neighbors(values, target)
        check(
            f'MITM/brute neighbors ({a},{k},b={base},y={target})',
            (got.lower, got.upper) == (want_lo, want_hi),
            f'got={(got.lower, got.upper)} want={(want_lo, want_hi)}',
        )
        if got.lower_word is not None:
            check(
                'MITM lower witness evaluates', carry(got.lower_word, base) == got.lower
            )
        if got.upper_word is not None:
            check(
                'MITM upper witness evaluates', carry(got.upper_word, base) == got.upper
            )
        check(
            'MITM represented-word count is Vandermonde-exact',
            got.represented_words == math.comb(a, k),
            f'represented={got.represented_words} C={math.comb(a, k)}',
        )
        max_states = max(max_states, got.half_states)
        max_queries = max(max_queries, got.pair_queries)
        rows.append(
            {
                'target': target,
                'lower': got.lower,
                'upper': got.upper,
                'lower_gap': got.lower_gap(target),
                'upper_gap': got.upper_gap(target),
                'lower_word': got.lower_word,
                'upper_word': got.upper_word,
                'pair_queries': got.pair_queries,
                'half_states': got.half_states,
                'full_candidates_validation_only': math.comb(a, k),
            }
        )
    return rows, max_states, max_queries


def main() -> int:
    """Run all carry-spectrum gap instrument checks and emit report.json."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output_dir',
        nargs='?',
        type=Path,
        default=Path(__file__).resolve().with_name('output'),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    report: dict[str, object] = {}
    print('=== 121.1 exact carry-spectrum gap instrument and F4 wall ===')

    # ------------------------------------------------------------------ F1
    print('\n--- F1: Bezout G-ladder and deviation alphabet ---')
    toy_cells = [(7, 3), (9, 4), (11, 4)]
    f1_rows = []
    mutation_fires = 0
    f1_normal_real_trigger = False
    for a, k in toy_cells:
        n = 2**a - 3**k
        check(f'toy modulus positive ({a},{k})', n > 1, f'N={n}')
        all_ok = True
        local_mutation = False
        for qs in itertools.combinations(range(a), k):
            literal = carry(qs) % n
            all_ok &= normal_form(qs, a, n) == literal
            local_mutation |= normal_form(qs, a, n, wrong_index=True) != literal
        check(
            f'F1 normal form exhaustive at ({a},{k})',
            all_ok,
            f'words={math.comb(a, k)}',
        )
        f1_normal_real_trigger |= not all_ok
        check(f'F1 wrong-index mutation fires at ({a},{k})', local_mutation)
        mutation_fires += int(local_mutation)
        z_formula = exact_z_alphabet(a, k)
        z_words = z_from_words(a, k)
        check(
            f'F1 exact z alphabet at ({a},{k})',
            z_formula == z_words,
            f'sites={len(z_formula)}',
        )
        lo, hi = (k - a) * (k - 1), k * (a - k)
        check(
            f'F1 z convex-hull endpoints at ({a},{k})',
            (min(z_formula), max(z_formula)) == (lo, hi),
            f'[{lo},{hi}]',
        )
        f1_rows.append(
            {
                'cell': [a, k],
                'modulus': n,
                'z_min': lo,
                'z_max': hi,
                'z_alphabet_size': len(z_formula),
            }
        )
    check(
        'F1 index-trap control discriminates at all three toys',
        mutation_fires == len(toy_cells),
    )

    analogues = reachable_analogues()
    check('analog battery has exactly 15 cells', len(analogues) == 15, str(analogues))
    f1_analogue_words = 0
    f1_scoped_cells = 0
    for a, k in analogues:
        n = 2**a - 3**k
        if math.gcd(a, k) != 1 or n <= 1:
            continue
        f1_scoped_cells += 1
        for qs in itertools.combinations(range(a), k):
            check_name = normal_form(qs, a, n) == carry(qs) % n
            if not check_name:
                raise AssertionError(f'F1 failed at analog {(a, k, qs)}')
            f1_analogue_words += 1
    check(
        'F1 normal form across every in-scope analog word',
        True,
        f'cells={f1_scoped_cells} words={f1_analogue_words}; gcd>1/N=1 cells scoped out',
    )

    a0 = CORNER_A // 92
    k0 = CORNER_K // 92
    check(
        'corner canonical 92-block quotient/remainders',
        (92 * a0 + 89, 92 * k0 + 68) == (CORNER_A, CORNER_K),
        f'a={a0} k={k0}',
    )
    check(
        'corner 68/21/3 block profile sums exactly',
        (
            68 * (a0 + 1) + 21 * (a0 + 1) + 3 * a0 == CORNER_A
            and 68 * (k0 + 1) + 21 * k0 + 3 * k0 == CORNER_K
        ),
    )
    corner_standard_t = CORNER_A - CORNER_K - 1  # j=43 is odd
    corner_standard_lo = corner_standard_t - CORNER_K + 1
    corner_standard_hi = corner_standard_t
    corner_full_lo = (CORNER_K - CORNER_A) * (CORNER_K - 1)
    corner_full_hi = CORNER_K * (CORNER_A - CORNER_K)
    check(
        'corner standard-word z interval has K sites',
        corner_standard_hi - corner_standard_lo + 1 == CORNER_K,
        f'[{corner_standard_lo},{corner_standard_hi}]',
    )
    # Fresh finite adversarial check of the self-contained phase induction.
    # The dossier proves the adjacent-fraction factorization for every rung;
    # this bounded recurrence check is evidence, not the quantified proof.
    phase_terms = [1, 1, 1, 2, 2, 3, 1, 5, 2]
    phase_p, phase_q = convergents(phase_terms)
    phase_words = standard_words(phase_terms)
    for j, word in enumerate(phase_words):
        check(
            f'F1c standard-word phase recurrence at rung {j}',
            word == phased_mechanical_exponent_word(phase_p[j], phase_q[j], j % 2),
            f'(K,A)=({phase_q[j]},{phase_p[j]}) length={len(word)}',
        )
    adjacent_cases = 0
    for q1 in range(1, 10):
        for q2 in range(1, q1 + 1):
            for r1 in range(q1 + 1):
                for r2 in range(q2 + 1):
                    sigma = r1 * q2 - r2 * q1
                    if sigma not in (-1, 1):
                        continue
                    for multiplicity in range(1, 5):
                        r = multiplicity * r1 + r2
                        q = multiplicity * q1 + q2
                        if sigma == 1:
                            if not (r < q and 1 <= r1 <= q1 and r2 < q2):
                                continue
                            lhs = mechanical_binary_word(r, q, r)
                            rhs = mechanical_binary_word(
                                r1, q1, r1 - 1
                            ) * multiplicity + mechanical_binary_word(r2, q2, r2)
                        else:
                            if not (1 <= r <= q and r1 < q1 and 1 <= r2 <= q2):
                                continue
                            lhs = mechanical_binary_word(r, q, r - 1)
                            rhs = mechanical_binary_word(
                                r1, q1, r1
                            ) * multiplicity + mechanical_binary_word(r2, q2, r2 - 1)
                        if lhs != rhs:
                            raise AssertionError(
                                'F1c adjacent-factorization failure at '
                                f'{(r1, q1, r2, q2, multiplicity, sigma)}'
                            )
                        adjacent_cases += 1
    check(
        'F1c adjacent-fraction factorization exhaustive bounded audit',
        adjacent_cases > 100,
        f'cases={adjacent_cases}; Q1<=9, c<=4, both determinant signs',
    )
    check(
        'corner phase interval follows the odd-rung formula',
        corner_standard_lo == CORNER_A - 2 * CORNER_K
        and corner_standard_hi == CORNER_A - CORNER_K - 1,
    )
    check(
        'corner full z window endpoints ordered',
        corner_full_lo < corner_standard_lo and corner_standard_hi < corner_full_hi,
        f'full=[{corner_full_lo},{corner_full_hi}]',
    )
    u = pow(CORNER_K, -1, CORNER_A)
    v = (CORNER_K * u - 1) // CORNER_A
    check(
        'corner Bezout coefficients exact',
        CORNER_K * u - CORNER_A * v == 1,
        f'u={u} v={v}',
    )
    report['F1'] = {
        'toys': f1_rows,
        'analogue_scoped_cells': f1_scoped_cells,
        'analogue_words_checked': f1_analogue_words,
        'corner_bezout': {'u': u, 'v': v},
        'corner_standard_z_interval': [corner_standard_lo, corner_standard_hi],
        'phase_recurrence_rungs_checked': len(phase_words),
        'adjacent_factorization_cases_checked': adjacent_cases,
        'corner_full_z_convex_hull': [corner_full_lo, corner_full_hi],
        'corner_92_profile': {
            'types': [[a0 + 1, k0 + 1, 68], [a0 + 1, k0, 21], [a0, k0, 3]]
        },
    }

    # -------------------------------------------------------------- F2/F3 toys
    print('\n--- F2/F3: exact MITM oriented gaps at toy moduli ---')
    toy_report: list[dict] = []
    for a, k in toy_cells:
        d = 2**a - 3**k
        vals = brute_values(a, k)  # independent floor-law and query validator
        check_floor_laws(a, k, vals)
        max_x = max(vals) // d
        targets = [x * d for x in range(1, max_x + 1)]
        rows, states, queries = verify_mitm_against_brute(a, k, 3, targets)
        x1 = next(row for row in rows if row['target'] == d)
        print(
            f'[TOY] (A,K)=({a},{k}) Delta={d} x=1 '
            f'lower/upper gaps={x1["lower_gap"]}/{x1["upper_gap"]} '
            f'half_states={states} pair_queries={queries} full={math.comb(a, k)}'
        )
        toy_report.append(
            {
                'cell': [a, k],
                'Delta': d,
                'x1_lower_upper_gaps': [x1['lower_gap'], x1['upper_gap']],
                'all_multiple_rows': rows,
                'half_states': states,
                'pair_queries': queries,
                'full_candidates_validation_only': math.comb(a, k),
            }
        )
    gaps_431 = toy_report[1]['x1_lower_upper_gaps']
    gaps_1967 = toy_report[2]['x1_lower_upper_gaps']
    check('re-derived oriented 431 gap pair', gaps_431 == [1, 11], str(gaps_431))
    check('re-derived oriented 1967 gap pair', gaps_1967 == [3, 5], str(gaps_1967))
    report['toys'] = toy_report

    # ------------------------------------------------------- 15-cell calibration
    print('\n--- analog-cell battery (enumeration is validation only) ---')
    analogue_rows: list[dict] = []
    inhabited: list[tuple[int, int]] = []
    empty: list[tuple[int, int]] = []
    for a, k in analogues:
        d = 2**a - 3**k
        t_floor = 3**k // d
        targets = [x * d for x in range(1, t_floor + 1)]
        rows, states, queries = verify_mitm_against_brute(a, k, 3, targets)
        zero_ranks = [row['target'] // d for row in rows if row['upper_gap'] == 0]
        (inhabited if zero_ranks else empty).append((a, k))
        analogue_rows.append(
            {
                'cell': [a, k],
                'Delta': d,
                'T_floor': t_floor,
                'zero_ranks': zero_ranks,
                'rows': rows,
                'half_states': states,
                'pair_queries': queries,
                'full_candidates_validation_only': math.comb(a, k),
            }
        )
        print(
            f'[ANALOG] ({a},{k}) Delta={d} T_floor={t_floor} '
            f'zero_ranks={zero_ranks} MITM_queries={queries} full={math.comb(a, k)}'
        )
    check(
        'analog true-cycle cells detected exactly',
        inhabited == [(2, 1), (4, 2)],
        str(inhabited),
    )
    check('analog 13 empty cells discriminated', len(empty) == 13, str(empty))
    report['analogues'] = analogue_rows

    # ------------------------------------------------------- twins and 5-rig
    print('\n--- inhabited twin and base-5 currency controls ---')
    twin_rows = []
    for a, k in [(3, 2), (11, 7)]:
        d = abs(2**a - 3**k)
        vals = brute_values(a, k)
        ranks = sorted(v // d for v in vals if v % d == 0)
        rows, _, _ = verify_mitm_against_brute(a, k, 3, [x * d for x in ranks])
        zero = [row['target'] // d for row in rows if row['upper_gap'] == 0]
        check(
            f'twin ({k},{a}) all closure ranks detected',
            zero == ranks,
            f'count={len(ranks)} ranks={ranks}',
        )
        twin_rows.append(
            {
                'cell_KA': [k, a],
                'modulus': d,
                'closure_ranks': ranks,
                'count': len(ranks),
            }
        )
    check(
        'inhabited twin hit counts are 3 and 11',
        [row['count'] for row in twin_rows] == [3, 11],
        str(twin_rows),
    )

    rig_rows = []
    for a, k in [(5, 2), (7, 3)]:
        base = 5
        d = abs(2**a - base**k)
        vals = brute_values(a, k, base)
        ranks = sorted(v // d for v in vals if v % d == 0)
        rows, _, _ = verify_mitm_against_brute(a, k, base, [x * d for x in ranks])
        zero = [row['target'] // d for row in rows if row['upper_gap'] == 0]
        check(
            f'base-5 rig ({a},{k}) is detected inhabited',
            zero == ranks and bool(ranks),
            f'hits={len(ranks)} ranks={ranks}',
        )
        rig_rows.append(
            {
                'cell_AK': [a, k],
                'modulus': d,
                'closure_ranks': ranks,
                'count': len(ranks),
            }
        )
    report['twins'] = twin_rows
    report['base5_rigs'] = rig_rows

    # --------------------------------------------------------- A-dependence
    print('\n--- named A-dependence risk ---')
    a_dep = []
    for k in [3, 4]:
        row = []
        start = (3**k).bit_length()
        for a in range(start, start + 6):
            d = 2**a - 3**k
            got = mitm_neighbors(a, k, 3, d)
            row.append([a, got.upper_gap(d)])
        a_dep.append({'K': k, 'A_to_upper_gap_at_x1': row})
        check(
            f'A-dependence fires at fixed K={k}', len({g for _, g in row}) > 1, str(row)
        )
    report['A_dependence'] = a_dep

    # ------------------------------------------------------- F4 exact wall
    print('\n--- F4: quotient-blind G-residue/Fourier compression wall ---')
    # Each witness uses an ACTUAL high half-list H_r.  The two thresholds
    # have the same residue modulo the literal full modulus, so the complete
    # residue push-forward of H_r and the query phase are byte-for-byte the
    # same.  Their exact integer successors differ.  Since the finite Fourier
    # transform is invertible, giving every Fourier coefficient of that
    # push-forward gives exactly the same (insufficient) information.
    wall_specs = [
        # A, K, base, r, x_1, x_2, expected successors, expected gaps
        (7, 3, 3, 0, 1, 2, (152, 232), (51, 30)),
        (9, 4, 3, 0, 1, 3, (1040, 1360), (609, 67)),
        (11, 4, 3, 0, 1, 2, (2080, 4000), (113, 66)),
    ]
    wall_rows: list[dict] = []
    wall_control_real = []
    wall_control_perturbed = []
    for a, k, base, r, x1, x2, expected_successors, expected_gaps in wall_specs:
        modulus = abs(2**a - base**k)
        bucket = next(bucket for bucket in mitm_buckets(a, k, base) if bucket.r == r)
        check(
            f'F4 wall bucket r={r} has its unique empty low half at ({a},{k})',
            len(bucket.low) == 1 and bucket.low[0].value == 0,
        )
        left = bucket.low[0]
        y1, y2 = x1 * modulus - left.value, x2 * modulus - left.value
        successor1, gap1 = half_successor(bucket.high, y1)
        successor2, gap2 = half_successor(bucket.high, y2)
        key1 = quotient_blind_key(bucket, y1, modulus)
        key2 = quotient_blind_key(bucket, y2, modulus)
        check(
            f'F4 quotient-blind inputs collide at ({a},{k})',
            key1 == key2,
            f'y={y1}/{y2} residue={y1 % modulus}',
        )
        check(
            f'F4 exact half successors separate at ({a},{k})',
            (successor1, successor2) == expected_successors
            and (gap1, gap2) == expected_gaps
            and successor1 != successor2,
            f'successors={successor1}/{successor2} gaps={gap1}/{gap2}',
        )
        # A quotient-blind decoder calibrated to the first query must return
        # the same successor on the colliding key.  Its verdict is silent on
        # the calibration query and fires on the +m*Delta perturbation.
        mock_successor = successor1
        real_trigger = mock_successor != successor1
        perturbed_trigger = mock_successor != successor2
        check(
            f'F4 residue/Fourier wall control discriminates at ({a},{k})',
            not real_trigger and perturbed_trigger,
            f'real_trigger={real_trigger} perturbed_trigger={perturbed_trigger}',
        )
        wall_control_real.append(real_trigger)
        wall_control_perturbed.append(perturbed_trigger)
        wall_rows.append(
            {
                'cell_AK': [a, k],
                'base': base,
                'modulus': modulus,
                'bucket_r': r,
                'low_value': left.value,
                'high_values': [state.value for state in bucket.high],
                'query_multipliers': [x1, x2],
                'queries': [y1, y2],
                'common_query_residue': y1 % modulus,
                'residue_pushforward': list(residue_histogram(bucket.high, modulus)),
                'successors': [successor1, successor2],
                'upper_gaps': [gap1, gap2],
                'real_trigger': real_trigger,
                'perturbed_trigger': perturbed_trigger,
            }
        )

    # R6/currency control: the obstruction is deliberately transportable and
    # therefore also walls residue-only compression at both inhabited 5-rigs.
    base5_wall_specs = [
        (5, 2, 0, 0, 1, 5),  # low value 0; successors 28 and 36
        (7, 3, 1, 25, 27, 28),  # low value 25; successors 56 and 72
    ]
    base5_wall_rows = []
    for a, k, r, expected_left, x1, x2 in base5_wall_specs:
        base = 5
        modulus = abs(2**a - base**k)
        bucket = next(bucket for bucket in mitm_buckets(a, k, base) if bucket.r == r)
        left = next(state for state in bucket.low if state.value == expected_left)
        y1, y2 = x1 * modulus - left.value, x2 * modulus - left.value
        successor1, gap1 = half_successor(bucket.high, y1)
        successor2, gap2 = half_successor(bucket.high, y2)
        check(
            f'F4 wall transports to inhabited base-5 rig ({a},{k})',
            quotient_blind_key(bucket, y1, modulus)
            == quotient_blind_key(bucket, y2, modulus)
            and successor1 is not None
            and successor2 is not None
            and successor1 != successor2,
            f'successors={successor1}/{successor2} gaps={gap1}/{gap2}',
        )
        base5_wall_rows.append(
            {
                'cell_AK': [a, k],
                'modulus': modulus,
                'bucket_r': r,
                'low_value': left.value,
                'query_multipliers': [x1, x2],
                'queries': [y1, y2],
                'successors': [successor1, successor2],
                'upper_gaps': [gap1, gap2],
            }
        )
    report['F4_wall'] = {
        'class': 'quotient-blind G-residue/full-Fourier half-list compression',
        'allowed_input': 'complete residue push-forward of H_r mod Delta and query y mod Delta',
        'forbidden_missing_coordinate': 'integer quotient/lift of y and of half-list values',
        'literal_base3_witnesses': wall_rows,
        'base5_transport_wall_controls': base5_wall_rows,
    }

    # ------------------------------------------------ displacement-tautology
    print('\n--- displacement-tautology control ---')
    # Fixed K=3 and x=1, two distinct A.  A scalar-anchor-only predictor uses
    # the reference cell's anchor-free shape and can change only the uniform
    # displacement.  It is exact on the reference and fails on the second
    # actual cell, proving that the local output carries cell-address content.
    reference_raw = centered_offsets(brute_values(7, 3), 2**7 - 3**3)
    changed_raw = centered_offsets(brute_values(9, 3), 2**9 - 3**3)
    reference_shape = anchor_free(reference_raw)
    changed_shape = anchor_free(changed_raw)
    predict_from_anchor = lambda anchor: tuple(anchor + q for q in reference_shape)
    reference_prediction = predict_from_anchor(reference_raw[0])
    changed_prediction = predict_from_anchor(changed_raw[0])
    displacement_real_trigger = reference_prediction != reference_raw
    displacement_perturbed_trigger = changed_prediction != changed_raw
    check(
        'displacement-only mock is silent on its real calibration cell',
        not displacement_real_trigger,
        f'raw={reference_raw} prediction={reference_prediction}',
    )
    check(
        'displacement-only mock fires after A-address perturbation at fixed (K,x)',
        displacement_perturbed_trigger and reference_shape != changed_shape,
        f'A=7 shape={reference_shape}; A=9 shape={changed_shape}',
    )
    report['displacement_tautology_control'] = {
        'fixed_K_x': [3, 1],
        'reference_A': 7,
        'perturbed_A': 9,
        'reference_raw': reference_raw,
        'perturbed_raw': changed_raw,
        'reference_anchor_free': reference_shape,
        'perturbed_anchor_free': changed_shape,
        'real_trigger': displacement_real_trigger,
        'perturbed_trigger': displacement_perturbed_trigger,
    }

    # ------------------------------------------------------- controls
    print('\n--- verdict-flipping controls (same run, same query path) ---')
    expected_route_bundle = (
        (1, 11),
        (3, 5),
        (5, 7, 10),
        (17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136),
    )
    actual_route_bundle = (
        tuple(gaps_431),
        tuple(gaps_1967),
        tuple(twin_rows[0]['closure_ranks']),
        tuple(twin_rows[1]['closure_ranks']),
    )
    perturbed_route_bundle = (
        expected_route_bundle[0],
        expected_route_bundle[1],
        expected_route_bundle[2],
        (*expected_route_bundle[3][:-1], 137),
    )
    route_real_trigger = actual_route_bundle != expected_route_bundle
    route_perturbed_trigger = actual_route_bundle != perturbed_route_bundle
    check(
        'route-reconciliation control is silent on recorded exact values',
        not route_real_trigger,
        f'actual={actual_route_bundle}',
    )
    check(
        'route-reconciliation control fires on a mutated closure rank',
        route_perturbed_trigger,
        f'real_trigger={route_real_trigger} perturbed_trigger={route_perturbed_trigger}',
    )

    buckets_431 = mitm_buckets(9, 4, 3)
    literal_y = 431
    literal = neighbors_from_buckets(buckets_431, literal_y)
    translated = neighbors_from_buckets(buckets_431, literal_y + 1)
    real_trigger = literal.upper_gap(literal_y) != 11
    perturbed_trigger = translated.upper_gap(literal_y + 1) != 11
    check(
        'translated-target control discriminates',
        not real_trigger and perturbed_trigger,
        f'real_trigger={real_trigger} perturbed_trigger={perturbed_trigger} '
        f'gaps={literal.upper_gap(literal_y)}/{translated.upper_gap(literal_y + 1)}',
    )
    translated_real_trigger = real_trigger
    translated_perturbed_trigger = perturbed_trigger

    planted = neighbors_from_buckets(buckets_431, literal_y + 11)
    real_trigger = literal.upper_gap(literal_y) == 0
    planted_trigger = planted.upper_gap(literal_y + 11) == 0
    check(
        'planted-hit control discriminates through MITM path',
        not real_trigger and planted_trigger,
        f'real_trigger={real_trigger} planted_trigger={planted_trigger}',
    )
    planted_real_trigger = real_trigger

    # Entirely unrelated half lists with exactly the same bucket/list sizes;
    # hence the same represented multiset cardinality.  Plant one pair at y.
    blind: list[Bucket] = []
    for bidx, bucket in enumerate(buckets_431):
        low = [
            HalfState(10**7 * (bidx + 1) + 7919 * i, ()) for i in range(len(bucket.low))
        ]
        high = [
            HalfState(10**9 * (bidx + 1) + 104729 * j, ())
            for j in range(len(bucket.high))
        ]
        blind.append(Bucket(bucket.r, low, high))
    blind[0].low[0] = HalfState(0, ())
    blind[0].high[0] = HalfState(literal_y, ())
    for bucket in blind:
        bucket.low.sort(key=lambda s: s.value)
        bucket.high.sort(key=lambda s: s.value)
    blind_result = neighbors_from_buckets(blind, literal_y)
    real_trigger = literal.upper_gap(literal_y) == 0
    blind_trigger = blind_result.upper_gap(literal_y) == 0
    check(
        'structure-blind same-size control discriminates',
        not real_trigger
        and blind_trigger
        and blind_result.represented_words == literal.represented_words,
        f'real_trigger={real_trigger} blind_trigger={blind_trigger} '
        f'represented={blind_result.represented_words}',
    )
    blind_real_trigger = real_trigger
    blind_perturbed_trigger = blind_trigger

    plus_silent = mitm_neighbors(11, 4, 3, 1967).upper_gap(1967) == 0
    twin_fire_23 = all(mitm_neighbors(3, 2, 3, x).upper_gap(x) == 0 for x in [5, 7, 10])
    twin_fire_711 = all(
        mitm_neighbors(11, 7, 3, 139 * x).upper_gap(139 * x) == 0
        for x in twin_rows[1]['closure_ranks']
    )
    check(
        'twin control discriminates at both inhabited twins',
        not plus_silent and twin_fire_23 and twin_fire_711,
        f'real_trigger={plus_silent} twins_fire={twin_fire_23}/{twin_fire_711}',
    )

    report['controls'] = {
        'translated_target': {
            'real_gap': literal.upper_gap(literal_y),
            'perturbed_gap': translated.upper_gap(literal_y + 1),
            'real_trigger': translated_real_trigger,
            'perturbed_trigger': translated_perturbed_trigger,
        },
        'planted_hit': {
            'real_trigger': planted_real_trigger,
            'perturbed_trigger': planted_trigger,
            'planted_target': literal_y + 11,
        },
        'structure_blind_same_size': {
            'real_trigger': blind_real_trigger,
            'perturbed_trigger': blind_perturbed_trigger,
            'represented_words': literal.represented_words,
        },
        'twins': {
            'real_trigger': plus_silent,
            'perturbed_trigger': twin_fire_23 and twin_fire_711,
            'counts': [3, 11],
        },
        'index_mutation': {
            'real_trigger': f1_normal_real_trigger,
            'perturbed_trigger': mutation_fires == len(toy_cells),
            'toy_cells_fired': mutation_fires,
        },
        'displacement_tautology': {
            'real_trigger': displacement_real_trigger,
            'perturbed_trigger': displacement_perturbed_trigger,
            'fixed_K_x': [3, 1],
            'A_pair': [7, 9],
        },
        'route_reconciliation': {
            'real_trigger': route_real_trigger,
            'perturbed_trigger': route_perturbed_trigger,
        },
        'F4_residue_fourier_wall': {
            'real_trigger': any(wall_control_real),
            'perturbed_trigger': all(wall_control_perturbed),
            'literal_witness_count': len(wall_rows),
        },
    }
    control_rows = report['controls']
    if not isinstance(control_rows, dict):
        raise AssertionError('report controls must be a dict')
    check(
        'every registered control is silent-real and fires-perturbed',
        all(
            row['real_trigger'] is False and row['perturbed_trigger'] is True
            for row in control_rows.values()
        ),
        f'controls={sorted(control_rows)}',
    )

    # ------------------------------------------------------- exact complexity
    print('\n--- non-enumeration certificate ---')
    for a, k in toy_cells + analogues:
        buckets = mitm_buckets(a, k, 3)
        half_states = sum(len(b.low) + len(b.high) for b in buckets)
        queries = sum(len(b.low) for b in buckets)
        full = sum(len(b.low) * len(b.high) for b in buckets)
        bound = 2 ** (a // 2) + 2 ** (a - a // 2)
        check(
            f'MITM state bound at ({a},{k})',
            half_states <= bound,
            f'states={half_states} bound={bound} full={full}',
        )
        check(
            f'MITM does not query every candidate at ({a},{k})',
            queries < full or full <= 2,
            f'pair_queries={queries} full={full}',
        )
    report['mechanism'] = {
        'classification': 'transportable correctness; base-3/Delta-literal outputs',
        'state_bound': '2^floor(A/2)+2^ceil(A/2)',
        'pair_queries_per_target_bound': '2^floor(A/2)',
        'full_candidate_count': 'binom(A,K), validation only',
        'corner_limitation': 'still exponential at scale A/2; no corner computation claimed',
    }

    out = args.output_dir / 'report.json'
    out.write_text(json.dumps(report, indent=2) + '\n')
    print(f'\nreport={out}')
    print('status=pass')
    return 0


if __name__ == '__main__':
    sys.exit(main())
