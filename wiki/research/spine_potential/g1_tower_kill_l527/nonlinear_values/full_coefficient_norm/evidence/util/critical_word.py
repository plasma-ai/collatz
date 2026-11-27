"""Exact critical-density H1 word with bounded primitive truncation gain."""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def critical_word(odd_cutoff):
    # E_j is the largest integer <= log2((3/2)**S_j) congruent to j mod 2.
    anchors = []
    S = 0
    power3 = 1
    j = 0
    while S <= odd_cutoff:
        floor_aS = power3.bit_length() - 1 - S
        E = floor_aS - ((floor_aS - j) % 2)
        d = 4 + (j + 1).bit_length() - 1
        anchors.append({'j': j, 'S': S, 'E': E, 'd': d, 'time': S + E})
        S += d
        power3 *= 3**d
        j += 1
    f = {}
    for i, row in enumerate(anchors):
        prior = anchors[i - 1]['E'] if i else 0
        value = 2 ** row['E'] - 2**prior
        if value:
            f[row['S']] = value
        if i + 1 < len(anchors):
            row['g'] = anchors[i + 1]['E'] - row['E']
    return f, anchors


def main():
    f, anchors = critical_word(4096)
    F = Q(0)
    rows = []
    for row in anchors[:-1]:
        j, S, E, d, g = [row[k] for k in ['j', 'S', 'E', 'd', 'g']]
        check(g > 0 and g % 2 == 1, 'positive odd even-run length')
        A = Q(2 ** (S + E), 3**S)
        check(Q(1, 4) < A <= 1, 'critical density rounding interval')
        term = Q(f.get(S, 0) * 2**S, 3**S)
        if j:
            check(Q(1, 8) < term < 1, 'bounded real deposit')
        F += term
        check(Q(j, 8) <= F <= j, 'divergent real partial sum bounds')
        a = 3**S
        b = int(a * F)
        check(Q(b, a) == F and math.gcd(a, b) == 1, 'full primitive pair')
        gain = Q(2 ** (S + E + d), a + b)
        check(gain < 128, 'uniform primitive truncation gain bound')
        nxt = anchors[j + 1]
        tail = f[nxt['S']]
        tail_order = nxt['S'] + (tail & -tail).bit_length() - 1
        check(tail_order == S + E + d, 'exact first-tail valuation')
        if j + 2 < len(anchors):
            later = anchors[j + 2]
            check(
                later['S'] + nxt['E'] > tail_order,
                'later tail has strictly larger valuation',
            )
        score = 3 * d - 2 * (S + E)
        nxt_score = 3 * nxt['d'] - 2 * nxt['time']
        check(nxt_score < score, 'strictly decreasing anchor score')
        threshold = 3 * nxt['d'] - 2 * g
        check(threshold > 0, 'zeros dominated by next anchor')
        min_pd = max(1, (threshold + 4) // 5)
        # Every later run start has smaller absolute score, and scores
        # decrease within each run. The next start is the only future
        # competitor for pd inside this run.
        for u in range(1, d + 1):
            check((5 * u >= threshold) == (u >= min_pd), 'exact pd cutoff')
        for offset in range(1, g + 1):
            check(3 * nxt['d'] - 2 * offset > 0, 'every zero position dominated')
        rows.append(
            {
                **row,
                'F': str(F),
                'gain': str(gain),
                'gain_bits': math.log2(gain),
                'minimum_pd_depth': min_pd,
            }
        )
    # Validate the coefficient rule directly at every coefficient.
    running = 1
    for n in range(anchors[-1]['S'] + 1):
        running += f.get(n, 0)
        check(running.bit_count() == 1, 'literal word coefficient prefix rule')
    result = {
        'anchors_checked': len(rows),
        'all_primitive_gains_below_128': True,
        'max_tested_gain': str(max(Q(r['gain']) for r in rows)),
        'last': rows[-1],
        'rows': rows,
    }
    (OUT / 'critical_word.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        {
            'anchors_checked': len(rows),
            'all_primitive_gains_below_128': True,
            'max_tested_gain': float(Q(result['max_tested_gain'])),
        },
        flush=True,
    )
    print(
        {
            k: result['last'][k]
            for k in ['j', 'S', 'E', 'd', 'g', 'gain_bits', 'minimum_pd_depth']
        },
        flush=True,
    )


if __name__ == '__main__':
    main()
