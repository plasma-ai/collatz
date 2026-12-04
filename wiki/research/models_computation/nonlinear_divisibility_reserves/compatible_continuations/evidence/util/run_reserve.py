"""Exact first tests of complete mixed-radix run reserves; no optimizer."""

from __future__ import annotations

import json
from functools import lru_cache
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def step(n, a=3, b=1):
    return (a * n + b) // 2 if n & 1 else n // 2


def odd_exit(n):
    if n == 1 or not n & 1:
        return n, 0
    k = ((n + 1) & -(n + 1)).bit_length() - 1
    return 3**k * ((n + 1) >> k) - 1, k


def runs(n):
    return tuple(len(s) for s in bin(n)[2:].split('0') if s)


def B(n, d):
    return sum(comb(length + d - 1, d) for length in runs(n))


def subsequences(n, pattern):
    counts = [1] + [0] * len(pattern)
    for digit in bin(n)[2:]:
        for j in range(len(pattern) - 1, -1, -1):
            if pattern[j] == digit:
                counts[j + 1] += counts[j]
    return counts[-1]


@lru_cache(maxsize=30000)
def ordered_features(n):
    h = n.bit_length()
    out = []
    for pattern in ('01', '10', '001', '010', '011', '100', '101', '110'):
        for p in (0, 1):
            total, row, j = 0, n, 0
            while row:
                total += (h - j) ** p * subsequences(row, pattern)
                row //= 3
                j += 1
            out.append(total)
    return tuple(out)


@lru_cache(maxsize=30000)
def features(n):
    h = n.bit_length()
    rows = []
    z = n
    while z:
        rows.append(tuple(B(z, d) for d in range(1, 5)))
        z //= 3
    return tuple(
        sum((h - j) ** p * row[d - 1] for j, row in enumerate(rows))
        for d in range(1, 5)
        for p in range(3)
    )


def run():
    all_bad = []
    first_bad = [None] * 12
    hist = [0] * 12
    zero_return = []
    for n in range(4, 1 << 13, 2):
        if n % 3 == 0:
            continue
        e, k = odd_exit(n // 2)
        if e == 1:
            continue
        delta = [a - b for a, b in zip(features(n), features(e))]
        for i, di in enumerate(delta):
            if di <= 0:
                hist[i] += 1
                if first_bad[i] is None:
                    first_bad[i] = [n, e, k + 1, di]
        if max(delta) <= 0 and n.bit_length() <= e.bit_length():
            all_bad.append([n, e, k + 1, delta])
        if not any(delta):
            zero_return.append([n, e, k + 1])

    # Verify the all-input halving identity on first-test inputs, including
    # the declared long-creation family.  This is a finite test of the identity,
    # not its proof (the latter is the binary suffix/run bijection).
    named = [14, 16, 20, 178, 82, 190, 1082, 514, 560, 517, 523, 2**128]
    named += [(7 << (k + 1)) - 2 for k in (15, 31, 63, 95, 127)]
    for n in range(1, 4096):
        r = ((n + 1) & -(n + 1)).bit_length() - 1
        for d in range(1, 5):
            expected = comb(r + d - 2, d - 1) if r else 0
            require(B(n, d) - B(n // 2, d) == expected, 'binary-run identity')
    for n in named:
        if n % 2 == 0:
            half = features(n // 2)
            require(all(a >= b for a, b in zip(features(n), half)), 'halving')
    transitions = []
    for n in named:
        e, k = odd_exit(n // 2) if n % 2 == 0 else odd_exit(n)
        transitions.append(
            {
                'n': n,
                'e': e,
                'k': k,
                'delta': [a - b for a, b in zip(features(n), features(e))],
            }
        )
    out = {
        'features': [(d, p) for d in range(1, 5) for p in range(3)],
        'first_nonpositive': first_bad,
        'counts_nonpositive': hist,
        'all_nonpositive_first': all_bad[:5],
        'all_nonpositive_count': len(all_bad),
        'complete_returns': zero_return[:10],
        'named': transitions,
    }
    repaired_bad = []
    for n in range(4, 1 << 13, 2):
        if n % 3 == 0:
            continue
        e, k = odd_exit(n // 2)
        if e == 1:
            continue
        delta = [
            a - b
            for a, b in zip(
                features(n) + ordered_features(n), features(e) + ordered_features(e)
            )
        ]
        if max(delta) <= 0 and n.bit_length() <= e.bit_length():
            repaired_bad.append([n, e, k + 1, delta])
    out['ordered_repair_38'] = [
        a - b for a, b in zip(ordered_features(38), ordered_features(44))
    ]
    out['ordered_repair_bad'] = repaired_bad[:5]
    out['ordered_repair_bad_count'] = len(repaired_bad)

    def full_rank(n):
        if n == 1:
            return 0
        e, k = odd_exit(n)
        return e.bit_length() + features(e)[4] + k

    controls = []
    for a, b, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cyc = [start]
        x = step(start, a, b)
        while x != start:
            require(x > 1 and x not in cyc, 'actual control cycle')
            cyc.append(x)
            x = step(x, a, b)
        drops = [full_rank(n) - full_rank(step(n, a, b)) for n in cyc]
        require(sum(drops) == 0 and min(drops) <= 0, 'strict descent control')
        controls.append(
            {
                'a': a,
                'b': b,
                'cycle': cyc,
                'rank_values': [full_rank(n) for n in cyc],
                'drops': drops,
            }
        )
    out['controls_for_H_plus_A21_with_native_odd_lift'] = controls
    # Evaluate the normalization scope literally. R(2m) and R(m)
    # are different readouts; the witness excludes only the first.
    direct = [
        a - b
        for a, b in zip(
            features(103) + ordered_features(103), features(175) + ordered_features(175)
        )
    ]
    out['direct_core_103_175'] = direct
    require(max(direct) > 0, 'direct odd features escape this dominance witness')
    (OUT / 'run_reserve.json').write_text(json.dumps(out, indent=2) + '\n')
    return out
