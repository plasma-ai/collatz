"""Exact finite evidence for structured-window transfer.

Run from the repository root:
  uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/evidence/main.py

Default and --quick both perform all five groups. Exact integer and
Fraction arithmetic only; no external source floor or scratch input.
Runtime is about one second. All assets are relative to this file.
The coverage page states every clause and limitation. Finite checks do
not prove a universal integral-cycle exclusion or an independent tier.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

F = Fraction
ASSETS = Path(__file__).resolve().parent / 'assets'


def require(condition: bool, message: str) -> None:
    """Keep every mathematical obligation active under python -O."""
    if not condition:
        raise ValueError(message)


def pow2(exponent: int) -> Fraction:
    """Return an exact signed power of two."""
    return F(2**exponent) if exponent >= 0 else F(1, 2 ** (-exponent))


def valuation(value: int, prime: int) -> int:
    """Return the prime valuation of a nonzero integer."""
    require(value != 0, 'valuation of zero is not used')
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def log_floor(value: Fraction) -> int:
    """Locate a positive rational in its exact dyadic band."""
    require(value > 0, 'positive normalization')
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    if pow2(exponent) > value:
        exponent -= 1
    require(pow2(exponent) <= value < pow2(exponent + 1), 'exact binade')
    return exponent


def numerator(word: tuple[int, ...]) -> int:
    """Check affine composition against the direct numerator formula."""
    carry, power = 0, 1
    for exponent in word:
        carry = 3 * carry + power
        power *= 2**exponent
    prefixes = [0]
    for exponent in word:
        prefixes.append(prefixes[-1] + exponent)
    direct = sum(3 ** (len(word) - 1 - i) * 2 ** prefixes[i] for i in range(len(word)))
    require(carry == direct, 'affine composition equals the prefix sum')
    return carry


def ranks(values: list[Fraction]) -> tuple[list[int], list[int]]:
    """Return the increasing index order and its inverse."""
    require(len(set(values)) == len(values), 'ranked points are distinct')
    order = sorted(range(len(values)), key=values.__getitem__)
    rank = [0] * len(values)
    for j, i in enumerate(order):
        rank[i] = j
    return order, rank


def normalized(states: list[Fraction]) -> dict:
    """Reconstruct actual bands, ranks, and every relevant spacing test."""
    M = pow2(log_floor(min(states)))
    heights = [log_floor(x / M) for x in states]
    z = [x / pow2(b) for x, b in zip(states, heights, strict=True)]
    H = [3 * a + pow2(-b) for a, b in zip(z, heights, strict=True)]
    order, rank = ranks(z)
    _, h_rank = ranks(H)
    endpoint_bad = [
        i for i, b in enumerate(heights) if not M + pow2(-b) <= z[i] <= 2 * M - pow2(-b)
    ]
    gap_bad = []
    all_aligned_bad = []
    for a, i in enumerate(order):
        for j in order[a + 1 :]:
            d = heights[j] - heights[i]
            if d > 0:
                Q = states[j] - 2**d * states[i]
                require(Q > 0, 'ordered aligned gap is positive')
                require(
                    H[j] - H[i] == (3 * Q - (2**d - 1)) / pow2(heights[j]),
                    'complete local carry difference',
                )
                if Q.denominator != 1 or Q.numerator % 2 != 1:
                    gap_bad.append((i, j, d, str(Q)))
            if d != 0:
                lo, hi = (i, j) if d > 0 else (j, i)
                dd = heights[hi] - heights[lo]
                Q = states[hi] - 2**dd * states[lo]
                if Q.denominator != 1 or Q.numerator % 2 != 1:
                    all_aligned_bad.append((lo, hi, dd, str(Q)))
    return {
        'M': M,
        'b': heights,
        'z': z,
        'H': H,
        'order': order,
        'rank': rank,
        'h_rank': h_rank,
        'endpoint_bad': endpoint_bad,
        'gap_bad': gap_bad,
        'all_aligned_bad': all_aligned_bad,
    }


def cyclic_factors(word: tuple[int, ...], length: int) -> dict:
    """Group all cyclic occurrences by their exact factor."""
    factors: dict[tuple[int, ...], list[int]] = {}
    for i in range(len(word)):
        factor = tuple(word[(i + j) % len(word)] for j in range(length))
        factors.setdefault(factor, []).append(i)
    return factors


def analyze(word: tuple[int, ...], proposed: list[int] | None = None) -> dict:
    """Check a closed rational word and all its proper repeated factors."""
    K, A = len(word), sum(word)
    require(K > 1 and all(e > 0 for e in word), 'positive nontrivial word')
    require(
        all(any(word[i] != word[(i + d) % K] for i in range(K)) for d in range(1, K)),
        'primitive word',
    )
    D = 2**A - 3**K
    require(D > 0, 'positive original conductor')
    rr = [numerator(word[i:] + word[:i]) for i in range(K)]
    g = gcd(D, rr[0])
    states = [F(r, D) for r in rr]
    require(len(set(states)) == K, 'distinct closed rational states')
    for i, e in enumerate(word):
        following = (i + 1) % K
        require(2**e * rr[following] == 3 * rr[i] + D, 'original numerator rotation')
        require(
            2**e * states[following] == 3 * states[i] + 1,
            'exact unit forcing and closure',
        )
        require(
            rr[i] % 2 == 1 and gcd(D, rr[i]) == g,
            'odd numerator and common reduced denominator',
        )
        a = 3 * states[i] + 1
        require(
            valuation(a.numerator, 2) - valuation(a.denominator, 2) == e,
            'exact rational 2-adic exponent',
        )
    nrm = normalized(states)
    M, b, order = nrm['M'], nrm['b'], nrm['order']
    c = [word[i] + b[(i + 1) % K] - b[i] for i in range(K)]
    require(M >= 2 and set(c) <= {1, 2}, 'actual normalized two-branch data')
    require(sum(c) == A, 'height coboundary telescopes')
    for i in range(K):
        require(
            pow2(c[i]) * nrm['z'][(i + 1) % K] == nrm['H'][i],
            'complete normalized affine carry',
        )
    for heights, labels in [(b, c)] + (
        []
        if proposed is None
        else [
            (
                proposed,
                [word[i] + proposed[(i + 1) % K] - proposed[i] for i in range(K)],
            )
        ]
    ):
        C = 0
        expression = F(0)
        for i in range(K):
            expression += 3 ** (K - 1 - i) * pow2(C - heights[i])
            C += labels[i]
        require(pow2(heights[0]) * expression == rr[0], 'full weighted carry numerator')
    pi = [nrm['rank'][(i + 1) % K] for i in order]
    tau = [nrm['h_rank'][i] for i in order]
    t = c.count(2)
    branch_separated = max(nrm['z'][(i + 1) % K] for i in range(K) if c[i] == 2) < min(
        nrm['z'][(i + 1) % K] for i in range(K) if c[i] == 1
    )
    rank_formula = pi == [(v + t) % K for v in tau]
    labels = [word[i] for i in order]
    b_labels = [b[i] for i in order]
    Be = [j for j in range(K) if labels[j] != labels[(j + 1) % K]]
    Bb = [j for j in range(K) if b_labels[j] != b_labels[(j + 1) % K]]
    Bpi = [j for j in range(K) if pi[(j + 1) % K] != (pi[j] + 1) % K]
    S = max(states) - min(states)
    complexity, continuous, ceiling = [], [], []
    best = None
    for h in range(1, K):
        factors = cyclic_factors(word, h)
        p = len(factors)
        complexity.append(p)
        require(
            p <= min(K, h * len(Be) + (h - 1) * len(Bpi)),
            'rank-partition complexity bound',
        )
        if p < K:
            if 2 * 3**h * (F(K, p) - 1) > S:
                continuous.append(h)
            m_bound = (K + p - 1) // p
            if 2 * 3**h * (m_bound - 1) > S:
                ceiling.append(h)
            factor, positions = max(factors.items(), key=lambda item: len(item[1]))
            require(len(positions) >= m_bound, 'pigeonhole direction')
            positions = sorted(positions, key=lambda i: states[(i + h) % K])
            gap = min(
                states[(j + h) % K] - states[(i + h) % K]
                for i, j in pairwise(positions)
            )
            require(gap <= S / (len(positions) - 1), 'adjacent endpoint gap')
        for factor, positions in factors.items():
            total = sum(factor)
            factor_rho = numerator(factor)
            for i in positions:
                require(
                    2**total * rr[(i + h) % K] == 3**h * rr[i] + D * factor_rho,
                    'factor affine carry',
                )
            for a, i in enumerate(positions):
                for j in positions[a + 1 :]:
                    T = F(rr[i] - rr[j], 2 ** (total + 1))
                    require(
                        T.denominator == 1 and T != 0 and T.numerator % g == 0,
                        'nonzero original-gcd factor divisor',
                    )
                    require(
                        F(rr[(i + h) % K] - rr[(j + h) % K], 2 * 3**h) == T,
                        'both exact consumer divisions',
                    )
                    candidate = (abs(T.numerator), h, i, j, T.numerator)
                    if best is None or candidate < best:
                        best = candidate
    require(best is not None, 'retained examples have repeats')
    smooth = []
    for i in range(K):
        for j in range(i + 1, K):
            value = abs(rr[i] - rr[j])
            value //= 2 ** valuation(value, 2) * 3 ** valuation(value, 3)
            require(
                value > 0 and value % g == 0,
                'complete smooth stripping retains original gcd',
            )
            smooth.append((value, i, j))
    return {
        'word': word,
        'D': D,
        'rho': rr,
        'x': states,
        'g': g,
        'q': D // g,
        'normalized': nrm,
        'c': c,
        'pi': pi,
        'tau': tau,
        'rank_formula': rank_formula,
        'branch_separated': branch_separated,
        'rotation': tau == list(range(K)),
        'proposed_consistent': proposed is not None
        and len({a - bb for a, bb in zip(b, proposed, strict=True)}) == 1,
        'S': S,
        'p': complexity,
        'continuous': continuous,
        'ceiling': ceiling,
        'best': best,
        'smooth': min(smooth),
        'Be': Be,
        'Bb': Bb,
        'Bpi': Bpi,
    }


def diagnostic_rows(inputs: dict) -> list[dict]:
    """Reconstruct the complete prescribed 128-word diagnostic."""
    spec = inputs['diagnostic']
    K, A = spec['K'], spec['A']
    c = spec['mechanical']
    require(c == [(i + 1) * A // K - i * A // K for i in range(K)], 'mechanical seed')
    require(
        spec['free_sites'] == [i for i, e in enumerate(c) if e == 1], 'exact free sites'
    )
    require(2**A > 3**K and 2 ** (A * K - 1) < 3 ** (K * K), 'exact upper cell')
    rows = []
    low, high = F(10), F(0)
    for bits in product((0, 1), repeat=len(spec['free_sites'])):
        b = [0] * K
        for i, bit in zip(spec['free_sites'], bits, strict=True):
            b[i] = bit
        word = tuple(c[i] + b[i] - b[(i + 1) % K] for i in range(K))
        require(set(word) == {1, 2} and sum(word) == A, 'bare decoration cell')
        row = analyze(word, b)
        row['mask'] = ''.join(map(str, bits))
        rows.append(row)
        for i in range(K):
            a = 0
            for h in range(1, K):
                a += word[(i + h - 1) % K]
                ratio = F(2**a, 3**h)
                require(F(1, 4) < ratio < 4, 'bare proper-window multiplier')
                low, high = min(low, ratio), max(high, ratio)
    require((low, high) == (F(32, 81), F(4194304, 1594323)), 'exact bare extrema')
    return rows


def table_row(row: dict) -> dict[str, str]:
    """Serialize the independently reconstructed joint witness row."""
    n = row['normalized']
    values = {
        'mask': row['mask'],
        'word': list(row['word']),
        'g': row['g'],
        'q': row['q'],
        'M': str(n['M']),
        'max_height': max(n['b']),
        'S': str(row['S']),
        'p': row['p'],
        'actual_heights': n['b'],
        'actual_c': row['c'],
        'source_order': n['order'],
        'pi': row['pi'],
        'tau': row['tau'],
        'proposed_consistent': row['proposed_consistent'],
        'endpoint_failures': n['endpoint_bad'],
        'upward_gap_failures': len(n['gap_bad']),
        'first_gap_failure': n['gap_bad'][:1],
        'continuous_lengths': row['continuous'],
        'ceiling_lengths': row['ceiling'],
        'best_factor_certificate': list(row['best']),
        'rank_exponent_breaks': row['Be'],
        'rank_height_breaks': row['Bb'],
    }
    return {
        key: value
        if isinstance(value, str)
        else json.dumps(value, separators=(',', ':'))
        for key, value in values.items()
    }


def check_diagnostic(inputs: dict) -> None:
    """Check exact diagnostic counts and every retained table entry."""
    rows = diagnostic_rows(inputs)
    require(
        len(rows) == 128 and len({r['word'] for r in rows}) == 128,
        '128 distinct labelled words',
    )
    canonical = {min(r['word'][i:] + r['word'][:i] for i in range(17)) for r in rows}
    require(len(canonical) == 64, '64 rotation classes')
    require(
        Counter(r['g'] for r in rows) == {1: 100, 5: 25, 71: 3},
        'original gcd distribution',
    )
    require(all(r['q'] > 1 for r in rows), 'empty integral sample')
    require(
        all(
            r['rank_formula'] and r['rotation'] and r['branch_separated'] for r in rows
        ),
        'actual closed rank rotation for every diagnostic row',
    )
    require(
        all(r['pi'] == [(j + 10) % 17 for j in range(17)] for r in rows),
        'rotation by ten',
    )
    require(
        all(
            r['normalized']['M'] == 64 and 1 <= max(r['normalized']['b']) <= 2
            for r in rows
        ),
        'actual three-band coverage',
    )
    require(
        not any(r['proposed_consistent'] for r in rows),
        'proposed decorations are not actual heights',
    )
    require(
        sum(not r['normalized']['endpoint_bad'] for r in rows) == 17,
        'numerical endpoint passes',
    )
    require(
        sum(bool(r['normalized']['gap_bad']) for r in rows) == 118,
        'failed actual odd-integer gap predicates',
    )
    require(
        not any(
            not r['normalized']['endpoint_bad'] and not r['normalized']['gap_bad']
            for r in rows
        ),
        'no row passes both spacing filters',
    )
    failures = [r['mask'] for r in rows if not r['continuous']]
    require(
        failures
        == [
            '0010010',
            '0010111',
            '0011011',
            '0011101',
            '0110001',
            '0110010',
            '0110100',
        ],
        'exact seven continuous-bound failures',
    )
    require(
        [
            r['mask']
            for r in rows
            if not r['continuous'] and not r['normalized']['endpoint_bad']
        ]
        == ['0010111', '0011101', '0110001', '0110100'],
        'four failed continuous suppliers pass numerical endpoint bounds',
    )
    require(
        all(r['p'][4] <= 14 and r['S'] < 486 and 5 in r['ceiling'] for r in rows),
        'ceiling repair for all 128 words',
    )
    require(min(r['S'] for r in rows) == F(101078710, 1015513), 'minimum spread')
    require(max(r['S'] for r in rows) == F(827245838, 5077565), 'maximum spread')
    require(
        max(F(r['best'][0], r['D']) for r in rows) == F(39281, 1015513),
        'largest optimized factor ratio',
    )
    with (ASSETS / 'diagnostic.csv').open(newline='') as stream:
        retained = list(csv.DictReader(stream))
    require(
        retained == [table_row(r) for r in rows],
        'fresh recomputation of every joint table entry',
    )


def check_closed_controls(inputs: dict) -> None:
    """Check the retained closed counterexamples to rational relaxations."""
    r = analyze(tuple(inputs['three_band_control']))
    require(
        (r['g'], r['q'], r['rho'][0]) == (71, 71515, 1722085759),
        'three-band control arithmetic',
    )
    require(
        r['normalized']['M'] == 64 and max(r['normalized']['b']) == 2,
        'three actual bands',
    )
    require(
        r['rank_formula']
        and r['rotation']
        and r['branch_separated']
        and not r['normalized']['endpoint_bad'],
        'all numerical rank and endpoint hypotheses',
    )
    require(
        r['normalized']['gap_bad'][0] == (13, 8, 1, '361393/71515'),
        'exact failed integer-gap premise',
    )
    require(
        r['p'] == [3, 8, 12, 15] + [17] * 12 and r['S'] == F(31684182, 71515),
        'joint three-band complexity and spread',
    )
    require(
        r['best'] == (5330751, 4, 13, 14, -5330751) and r['best'][0] > r['D'],
        'every proper repeated-factor certificate fails the strict size test',
    )
    require(
        not r['continuous'] and not r['ceiling'], 'both global-spread suppliers fail'
    )
    require(
        r['smooth'][0] == 1776917 < r['D'],
        'extra smooth cancellation can still help this control',
    )
    r = analyze(tuple(inputs['complete_pair_control']))
    require(
        (r['g'], r['q'], r['rho'][0]) == (1, 5077565, 2102850559),
        'retained complete-pair control arithmetic',
    )
    require(
        r['normalized']['M'] == 32 and max(r['normalized']['b']) == 4,
        'complete-pair actual height cost',
    )
    require(
        r['rotation']
        and r['rank_formula']
        and r['branch_separated']
        and not r['normalized']['endpoint_bad'],
        'complete-pair actual rank and endpoint tests',
    )
    require(
        r['smooth'] == (6505951, 0, 1) and r['smooth'][0] > r['D'],
        'all 136 completely normalized pair differences exceed Delta',
    )


def check_integer_path(inputs: dict) -> None:
    """Check genuine local integer geometry and the precise closing defect."""
    spec = inputs['integer_path']
    word = tuple(spec['word'])
    states = spec['states']
    require(
        len(states) == len(word) + 1 and states[0] == spec['seed'],
        'exact path coverage',
    )
    for i, e in enumerate(word):
        require(
            states[i] > 0 and states[i] % 2 == 1, 'actual positive odd integer source'
        )
        require(
            3 * states[i] + 1 == 2**e * states[i + 1]
            and valuation(3 * states[i] + 1, 2) == e,
            'actual exact unit step',
        )
    require(
        states[-1] > 0 and states[-1] % 2 == 1 and len(set(states)) == len(states),
        'distinct positive odd path',
    )
    n = normalized(list(map(F, states)))
    require(
        n['M'] == 268435456 and max(n['b']) == 2, 'integer path fits three actual bands'
    )
    require(
        not n['endpoint_bad'] and not n['gap_bad'] and not n['all_aligned_bad'],
        'genuine integer spacing',
    )
    order, _ = ranks(n['z'][:-1])
    _, target_rank = ranks(n['z'][1:])
    require(
        [target_rank[i] for i in order] == [(j + 10) % 17 for j in range(17)],
        'ordered source-to-target rank rotation',
    )
    require(
        all(n['H'][i] < n['H'][j] for i, j in pairwise(order)),
        'integer local H order',
    )
    require(states[-1] - states[0] == -16265344, 'exact failed cyclic endpoint')
    require(
        max(states[:-1]) - min(states[:-1]) == 658360614, 'integer path spread cost'
    )
    require(
        [len(cyclic_factors(word, h)) for h in range(1, 17)]
        == [2, 4, 7, 11, 14] + [17] * 11,
        'same high-complexity word',
    )
    require(
        (2 ** sum(word) - 3 ** len(word)) * states[0] - numerator(word)
        == 2 ** sum(word) * (states[0] - states[-1]),
        'full closing-defect identity',
    )


def check_excursions(inputs: dict) -> None:
    """Check complete return branches and unbounded-height sample inputs."""
    spec = inputs['first_returns']
    M = spec['M']
    normalized_inputs, normalized_outputs, labels = [], [], []
    for states, raw_word, expected_cylinder in zip(
        spec['paths'], spec['words'], spec['cylinders'], strict=True
    ):
        word = tuple(raw_word)
        require(len(states) == len(word) + 1, 'return path coverage')
        for x, y, e in zip(states, states[1:], word):
            require(
                3 * x + 1 == 2**e * y and valuation(3 * x + 1, 2) == e,
                'exact return step',
            )
        require(M <= states[0] < 8 * M and M <= states[-1] < 8 * M, 'return endpoints')
        require(
            all(not M <= x < 8 * M for x in states[1:-1]),
            'all intermediate first-return guards',
        )
        k, a, r = len(word), sum(word), numerator(word)
        modulus = 2 ** (a + 1)
        residue = ((2**a - r) * pow(3**k, -1, modulus)) % modulus
        require(
            [residue, modulus] == expected_cylinder and states[0] % modulus == residue,
            'complete entrance cylinder',
        )
        b = log_floor(F(states[0], M))
        bp = log_floor(F(states[-1], M))
        z = F(states[0]) / pow2(b)
        zp = F(states[-1]) / pow2(bp)
        require(
            zp == (3**k * z + pow2(-b) * r) / pow2(a + bp - b),
            'complete normalized return carry',
        )
        normalized_inputs.append(z)
        normalized_outputs.append(zp)
        labels.append((k, a, r, a + bp - b))
    require(
        labels == [(3, 7, 19, 5), (1, 2, 1, 2), (2, 3, 5, 3)],
        'full excursion labels and denominator costs',
    )
    order, _ = ranks(normalized_inputs)
    _, target_rank = ranks(normalized_outputs)
    require(
        [target_rank[i] for i in order] == [1, 0, 2],
        'noncircular excursion permutation',
    )
    path = spec['earlier_return_path']
    require(
        path == [11, 17, 13] and (3 * 11 + 1) // 2 == 17 and (3 * 17 + 1) // 4 == 13,
        'same cylinder returns earlier',
    )
    require(
        11 % 16 == 11 and M <= 17 < 8 * M, 'endpoint cylinder alone is insufficient'
    )
    for N in inputs['inversion_parameters']:
        require(N >= 4 and N % 2 == 0, 'inversion family parameter')
        x = (31 * 2**N - 1) // 3
        y = 8 * x + 1
        require(
            3 * x + 1 == 31 * 2**N and 3 * y + 1 == 4 * (31 * 2 ** (N + 1) - 1),
            'fixed carry four with unbounded valuation',
        )
        xp, yp = 31, 31 * 2 ** (N + 1) - 1
        b, bp = log_floor(F(x, 16)), log_floor(F(y, 16))
        require((b, bp) == (N - 1, N + 2), 'source height gap three')
        require(
            (log_floor(F(xp, 16)), log_floor(F(yp, 16))) == (0, N + 1),
            'unbounded target height gap',
        )
        require(
            F(x, 2**b) < F(y, 2**bp) and F(3 * x + 1, 2**b) > F(3 * y + 1, 2**bp),
            'actual normalized carry-order inversion',
        )


def check_integer_window_family(_inputs: dict) -> None:
    """Check the retained single-word instance of the analytic path family."""
    spec = json.loads((ASSETS / 'integer_window_family.json').read_text())
    K, n, m = spec['K'], spec['n'], spec['m']
    require((K, n, m, spec['A']) == (3271, 16, 7, 5185), 'exact family instance')
    require(
        all(K % d for d in range(2, isqrt(K) + 1)),
        'prime period makes a nonconstant word primitive',
    )
    three, prefixes = 1, [0]
    for _ in range(K):
        three *= 3
        prefixes.append(three.bit_length())
    c = [prefixes[i + 1] - prefixes[i] for i in range(K)]
    b = [0] * (K + 1)
    starts, sites = spec['window_starts'], spec['free_sites']
    require(
        len(starts) == 2**m and len(sites) == m, 'all 128 independently coded windows'
    )
    require(
        all(a + n < bb for a, bb in pairwise(starts)),
        'nonoverlapping windows and boundary heights',
    )
    for a, bits in zip(starts, product((0, 1), repeat=m), strict=True):
        require(
            c[a : a + n] == spec['base_pattern'], 'same actual upper mechanical factor'
        )
        for i, value in zip(sites, bits, strict=True):
            require(
                0 < i < n and c[a + i - 1 : a + i + 1] == [2, 1],
                'legal disjoint swap site',
            )
            b[a + i] = value
    word = tuple(c[i] + b[i] - b[i + 1] for i in range(K))
    require(
        set(word) == {1, 2} and sum(word) == spec['A'],
        'primitive positive upper-cell word',
    )
    require(
        len({word[a : a + n] for a in starts}) == 2**m,
        'single-word window complexity, not a language census',
    )
    doubled = word + word
    p = len({doubled[i : i + n] for i in range(K)})
    require(
        p == spec['expected_complexity'] == 845 and p > 4 * n,
        'cyclic p(16)=845 exceeds 64',
    )
    require(
        len({word[i : i + n] for i in range(K - n + 1)}) > 4 * n,
        'actual nonwrapping windows also violate the linear bound',
    )
    require(
        len({doubled[i : i + 38] for i in range(K)}) == 3269,
        'last repeated length boundary',
    )
    require(
        len({doubled[i : i + 39] for i in range(K)}) == K,
        'all factors of length 39 are distinct',
    )
    A = sum(word)
    D = 2**A - three
    require(D > 0, 'full original positive conductor')
    carry, power = 0, 1
    for e in word:
        carry = 3 * carry + power
        power *= 2**e
    modulus = 2 ** (A + 1)
    residue = ((2**A - carry) * pow(three, -1, modulus)) % modulus
    seed = residue + modulus * spec['lift_multiplier']
    states = [seed]
    for e in word:
        value = 3 * states[-1] + 1
        require(valuation(value, 2) == e, 'every actual integer exponent')
        states.append(value // 2**e)
    require(
        len(set(states)) == K + 1 and all(x > 0 and x % 2 for x in states),
        'distinct positive odd integer path',
    )
    M = 2 ** (min(states).bit_length() - 1)
    heights = [x.bit_length() - 1 - (M.bit_length() - 1) for x in states]
    require(
        max(heights) == spec['expected_max_height'] == 1 and min(heights) == 0,
        'two actual adjacent bands',
    )
    z = [F(x, 2**bb) for x, bb in zip(states, heights, strict=True)]
    H = [3 * z[i] + pow2(-heights[i]) for i in range(K)]
    require(
        all(
            M + pow2(-heights[i]) <= z[i] <= 2 * M - pow2(-heights[i])
            for i in range(K + 1)
        ),
        'genuine integer endpoint spacing',
    )
    order, _ = ranks(z[:-1])
    _, target_rank = ranks(z[1:])
    rank_labels = [word[i] for i in order]
    rank_heights = [heights[i] for i in order]
    require(
        sum(rank_labels[j] != rank_labels[(j + 1) % K] for j in range(K)) == 990,
        'actual exponent-label fragmentation cost',
    )
    require(
        sum(rank_heights[j] != rank_heights[(j + 1) % K] for j in range(K)) == 496,
        'actual two-height fragmentation cost',
    )
    source_rank = [0] * K
    for j, i in enumerate(order):
        source_rank[i] = j
    artificial_pi = [source_rank[(i + 1) % K] for i in order]
    artificial_breaks = [
        j for j in range(K) if artificial_pi[(j + 1) % K] != (artificial_pi[j] + 1) % K
    ]
    require(
        artificial_breaks == [1007, 1008, 2926],
        'three breaks after artificial index closure only',
    )
    require(all(H[i] < H[j] for i, j in pairwise(order)), 'actual local rank order')
    normalized_exponents = [word[i] + heights[i + 1] - heights[i] for i in range(K)]
    require(set(normalized_exponents) <= {1, 2}, 'two normalized branches')
    t = normalized_exponents.count(2)
    require(
        [target_rank[i] for i in order] == [(j + t) % K for j in range(K)],
        'rank rotation between distinct source and target sets',
    )
    require(
        states[-1] != states[0] and D * seed - carry == 2**A * (seed - states[-1]),
        'complete failed closing guard',
    )
    path_spread = max(states[:-1]) - min(states[:-1])
    require(
        path_spread > 2 * 3**38 * (K - 1),
        'path spread defeats every proper repeated-length pigeonhole bound',
    )


def main() -> int:
    """Run all five finite evidence groups with active failure guards."""
    evidence_parser(__doc__).parse_args()
    inputs = json.loads((ASSETS / 'inputs.json').read_text())
    checker = Checker()
    for name, test in [
        ('all 128 actual rank/carry rows and joint p/S witnesses', check_diagnostic),
        (
            'closed rational controls and exact failed implications',
            check_closed_controls,
        ),
        ('actual odd-integer path with failed cyclic closure', check_integer_path),
        ('full excursions, cylinders, permutations and height costs', check_excursions),
        (
            'one two-band integer path with p(16)=845 and exact failed closure',
            check_integer_window_family,
        ),
    ]:
        try:
            test(inputs)
        except (ValueError, ArithmeticError, KeyError, OSError) as error:
            checker.check(f'{name}: {error}', False)
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
