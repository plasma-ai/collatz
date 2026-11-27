"""Exact first tests of the switch identity and literal GE_bin arithmetic.

Finite checks do not prove an all-depth lower bound.
"""

from __future__ import annotations

import itertools
from collections import defaultdict
from math import gcd

from util.energies import require

P, Q = (243, 128)


def step(t: int) -> tuple[int, int] | None:
    """Return the unique outgoing edge, when its source guard holds."""
    d = {88: 8, 19: 9}.get(t % Q)
    return None if d is None else ((P * t - d) // Q, d)


def pred(t: int) -> tuple[int, int] | None:
    """Return the unique positive predecessor and its digit, if present."""
    d = -Q * t % P
    return None if d not in (8, 9) else ((Q * t + d) // P, d)


def history(t: int) -> tuple[int, list[int]]:
    """Recover the finite history by strictly decreasing predecessors."""
    ds = []
    while (edge := pred(t)) is not None:
        t, d = edge
        ds.append(d)
    return (t, ds[::-1])


def native(t: int, d: int, y: int) -> None:
    """Check all seven literal parity and halt guards of a block."""
    n = 36 * t - 5
    for bit in map(int, '1101110' if d == 8 else '1110110'):
        require(n > 1 and n % 2 == bit, 'exact switch obligation')
        n = (3 * n + 1) // 2 if bit else n // 2
    require(n == 36 * y - 5, 'exact switch obligation')


def word_source(ds: tuple[int, ...]) -> int:
    """Compute the least positive source of one exact digit word."""
    D = 0
    for i, d in enumerate(ds):
        D = P * D + d * Q**i
    modulus = Q ** len(ds)
    t = D * pow(P ** len(ds), -1, modulus) % modulus
    return t or modulus


def identity_tests() -> dict[str, object]:
    """Replay switch identities and witnesses through twelve digits."""
    tests = 0
    modular_witness = {}
    clock_witness = None
    same_source_forcing_witness = None
    minimum_smoothed_drop = None
    minimum_smoothed_rank = None
    nonlinear_clock_witness = None
    require(P**100 < 2**793, 'exact switch obligation')
    for length in range(1, 13):
        for ds in itertools.product((8, 9), repeat=length):
            t0 = word_source(ds)
            ts = [t0]
            for d in ds:
                e = step(ts[-1])
                require(e is not None and e[1] == d, 'exact switch obligation')
                native(ts[-1], d, e[0])
                ts.append(e[0])
            j = len(ds)
            r = sum((x != y for x, y in itertools.pairwise(ds)))
            require(
                j * 7 ** (r + 1)
                <= (t0.bit_length() + 6) * (8 ** (r + 1) - 7 ** (r + 1)),
                'exact switch obligation',
            )
            a, b = (115 * t0 - ds[0], 115 * ts[-1] - ds[-1])
            terms = [
                (ds[i] - ds[i - 1]) * Q**i * P ** (j - i)
                for i in range(1, j)
                if ds[i] != ds[i - 1]
            ]
            A, B = (P**j * a, Q**j * b)
            require(sum(terms) == A - B, 'exact switch obligation')
            require(a > 0 and b > 0 and (b % P == 0), 'exact switch obligation')
            require(min(A, B) > sum(map(abs, terms)), 'exact switch obligation')
            if terms:
                g = gcd(A, B)
                for term in terms:
                    g = gcd(g, abs(term))
                require(g <= a * b, 'exact switch obligation')
                rest = g
                for prime in (2, 3):
                    while rest % prime == 0:
                        rest //= prime
                require(rest == 1, 'exact switch obligation')
                if length <= 7:
                    full = [A, -B, *[-u for u in terms]]
                    for mask in range(1, (1 << len(full)) - 1):
                        require(
                            sum((v for i, v in enumerate(full) if mask >> i & 1)) != 0,
                            'exact switch obligation',
                        )
            else:
                require(a % Q**j == 0, 'exact switch obligation')
            if j >= 2:
                b1 = 115 * ts[1] - ds[0]
                modular_witness.setdefault(
                    ds[1],
                    {
                        'source': t0,
                        'first_digit': ds[0],
                        'endpoint': ts[1],
                        'b': b1,
                        'b_mod_243': b1 % P,
                        'next_digit': ds[1],
                        'b_mod_128': b1 % Q,
                    },
                )
                if ds[0] != ds[1] and ts[2].bit_length() == ts[1].bit_length() + 1:
                    root, hs = history(ts[1])
                    _, ht = history(ts[2])
                    rs = sum((x != y for x, y in itertools.pairwise(hs)))
                    rt = sum((x != y for x, y in itertools.pairwise(ht)))
                    if rt == rs + 1 and clock_witness is None:
                        clock_witness = {
                            'source': ts[1],
                            'target': ts[2],
                            'root': root,
                            'source_history': hs,
                            'target_history': ht,
                            'source_height': ts[1].bit_length(),
                            'target_height': ts[2].bit_length(),
                            'uncorrected_drop': 1,
                            'drop_for_kappa_21r_over_20': '-1/20',
                        }
            if ds == (8, 8, 9):
                bs = [115 * ts[i] - ds[i - 1] for i in (1, 2)]
                require([v % P for v in bs] == [0, 0], 'exact switch obligation')
                same_source_forcing_witness = {
                    'source': t0,
                    'a': 115 * t0 - 8,
                    'chain': ts,
                    'digits': ds,
                    'endpoint_b_values': bs,
                    'endpoint_b_mod_243': [0, 0],
                    'next_digits': [8, 9],
                }
            values = []
            for t in ts[-2:]:
                root, hs = history(t)
                changes = sum((x != y for x, y in itertools.pairwise(hs)))
                rank = (t**100).bit_length() - 200 * len(hs) + 105 * changes
                values.append(rank)
                minimum_smoothed_rank = (
                    rank
                    if minimum_smoothed_rank is None
                    else min(rank, minimum_smoothed_rank)
                )
            drop = values[0] - values[1]
            require(drop >= 2, 'exact switch obligation')
            minimum_smoothed_drop = (
                drop
                if minimum_smoothed_drop is None
                else min(drop, minimum_smoothed_drop)
            )
            if ds == (8, 9):
                values = []
                for t in ts[-2:]:
                    root, hs = history(t)
                    changes = sum((x != y for x, y in itertools.pairwise(hs)))
                    m = changes + 1
                    rank = (root.bit_length() + 6) * (8**m - 7**m) - 7**m * len(hs)
                    require(rank >= 0, 'exact switch obligation')
                    values.append(rank)
                nonlinear_clock_witness = {
                    'source': ts[-2],
                    'target': ts[-1],
                    'rank_values': values,
                }
            tests += 1
    return {
        'word_tests': tests,
        'next_digit_counterexample': modular_witness,
        'bitlength_margin_counterexample': clock_witness,
        'same_source_next_digit_counterexample': same_source_forcing_witness,
        'elementary_switch_bound_checked': True,
        'natural_nonlinear_clock_switch_failure': nonlinear_clock_witness,
        'smoothed_integer_clock': {
            'power': 100,
            'B_coefficient': 200,
            'switch_coefficient': 105,
            'minimum_tested_drop': minimum_smoothed_drop,
            'minimum_tested_rank': minimum_smoothed_rank,
            'global_lower_bound': 'unproved',
        },
    }


def bounded_source_tree(bound: int) -> dict[str, object]:
    """All starts below bound, grouped by exact maximal prefix and height.

    The compatible starts for word w are precisely one residue class
    modulo 128^len(w). Children are disjoint. All represented values are
    positive integers, and the tree empties at a finite depth here.
    """
    rows = [((), 0, 1)]
    counts = []
    histogram = defaultdict(int)
    minima = {}
    depth = 0
    while rows:
        nxt = []
        total = 0
        for ds, r, m in rows:
            first = r or m
            if first >= bound:
                continue
            count = (bound - 1 - first) // m + 1
            children = []
            for d in (8, 9):
                newds = (*ds, d)
                mm = m * Q
                rr = word_source(newds) % mm
                low = rr or mm
                cc = 0 if low >= bound else (bound - 1 - low) // mm + 1
                if cc:
                    children.append((newds, rr, mm, cc))
                    nxt.append((newds, rr, mm))
            if ds:
                switches = sum((x != y for x, y in itertools.pairwise(ds)))
                exact_count = count - sum(c[-1] for c in children)
                if exact_count:
                    for start in (first, first + m, first + 2 * m):
                        if start >= bound:
                            break
                        t = start
                        for d in ds:
                            edge = step(t)
                            require(
                                edge is not None and edge[1] == d,
                                'exact switch obligation',
                            )
                            t = edge[0]
                        if step(t) is None:
                            key = (len(ds), switches)
                            minima[key] = min(start, minima.get(key, start))
                            break
                    else:
                        raise AssertionError('three residues all continue')
                for height in range(1, bound.bit_length() + 1):
                    lo, hi = (1 << height - 1, min(bound - 1, (1 << height) - 1))
                    if hi < lo:
                        continue

                    def inrange(
                        res: int, mod: int, lower: int = lo, upper: int = hi
                    ) -> int:
                        least = res or mod
                        return max(
                            0,
                            (upper - least) // mod
                            - max(-1, (lower - 1 - least) // mod),
                        )

                    c = inrange(r, m) - sum(inrange(row[1], row[2]) for row in children)
                    if c:
                        histogram[height, len(ds), switches] += c
                total += count
        if depth:
            counts.append(
                {'depth': depth, 'nonempty_words': len(rows), 'prefix_sources': total}
            )
        rows = nxt
        depth += 1
        require(depth < 30, 'exact switch obligation')
    require(
        sum(histogram.values()) == counts[0]['prefix_sources'],
        'exact switch obligation',
    )
    return {
        'exclusive_bound': bound,
        'depth_counts': counts,
        'maximal_run_histogram': [
            [*key, val] for key, val in sorted(histogram.items())
        ],
        'minimum_sources_by_length_switches': [
            {
                'length': key[0],
                'switches': key[1],
                'source': val,
                'height': val.bit_length(),
            }
            for key, val in sorted(minima.items())
        ],
        'minimum_source_height_minus_twice_length': min(
            (h - 2 * j for h, j, r in histogram)
        ),
    }


def check() -> dict[str, object]:
    """Replay the complete declared word and bounded-source domains."""
    words = identity_tests()
    sources = bounded_source_tree(1 << 28)
    require(words['word_tests'] == 8190, 'all words of lengths one through twelve')
    require(
        words['smoothed_integer_clock']['minimum_tested_drop'] == 2,
        'declared minimum integer clock drop',
    )
    require(
        words['smoothed_integer_clock']['minimum_tested_rank'] == 317,
        'declared finite minimum, not a global lower bound',
    )
    require(
        words['natural_nonlinear_clock_switch_failure']['rank_values'] == [13, 202],
        'natural capacity fails at its actual switch',
    )
    require(
        words['same_source_next_digit_counterexample']['source'] == 386520,
        'fixed-source modular counterexample',
    )
    require(
        [x['prefix_sources'] for x in sources['depth_counts']]
        == [4194304, 65536, 1024, 16],
        'full bounded-source census',
    )
    require(
        sources['minimum_source_height_minus_twice_length'] == 3,
        'declared finite height margin',
    )
    return {'word_tests': words, 'bounded_sources': sources}
