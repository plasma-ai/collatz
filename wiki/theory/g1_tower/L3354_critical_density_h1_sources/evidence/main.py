"""Exact critical-density words, full bank envelopes and finite quotient probes.

Default: at least 12000 symbols for each of a clock and two coded samples;
quotient orders 24,48,72,96,120,160; six joint/single-row comparisons.
--quick uses 2000 symbols, orders 24,48, and three smaller comparisons.
The proof, not this finite grid, establishes the infinite statements.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction as F
from pathlib import Path

from tools import evidence_parser

SPEC = importlib.util.spec_from_file_location(
    'rectangular_core',
    Path(__file__).resolve().parents[2]
    / 'L3353_rectangular_odd_filters/evidence/util/core.py',
)
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)


def root_rows(word, n, Y, metric):
    N = 9 * n // 5
    form = [[F(z) for z in row] for row in metric]
    rootnorm = c.Q.quadratic([1, -Y], [1, -Y], form)
    f, _, _ = c.source_data(word, N + 1)
    S, acc = [], F(0)
    for j in range(N):
        acc += F(f[j] * 2**j, 3**j)
        S.append(acc)
    best = None
    for j in range(n, N):
        row = [Y + S[j - l] for l in range(n + 1)]
        err = n + 1 - sum(row) ** 2 / sum(v * v for v in row)
        c.check(
            err > 0 and rootnorm * err >= 1,
            'single-row lower bound never exceeds joint root norm',
        )
        if best is None or err < best:
            best = err
    print(
        'root comparison:',
        n,
        'log2 joint norm approximately',
        c.bitlog(rootnorm) / 2,
        'single-row bound approximately',
        -c.bitlog(best) / 2,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    count = 2000 if args.quick else 12000
    c.check(3**12 > 2**19 and 3**5 < 2**8, 'exact critical-density coefficient bounds')
    c.check(
        F(160, 7) * 2**30 + F(1, 31) < 2**35, 'complete infinite source upper bound'
    )
    sources = [
        ('critical_clock', *c.critical_clock(count), 512),
        ('critical_code1', *c.critical_codes(count, 1), 2**89),
        ('critical_code2', *c.critical_codes(count, 2), 2**89),
    ]
    for label, word, stages, Y in sources:
        result = c.source_checks(label, word, stages, Y)
        print('all-time finite envelope:', label, result['steps'], 'steps')
        cache = {}
        for n in (24, 48) if args.quick else (24, 48, 72, 96, 120, 160):
            r = c.exact_quotient(word, n, 9 * n // 5, Y=Y, raw=True)
            cache[n] = r
            print(
                'rectangular probe:',
                label,
                n,
                'rank',
                r.get('image_rank'),
                'precision',
                r.get('M'),
                'strict',
                r.get('odd', {}).get('budget_excludes'),
            )
        wanted = (48,) if label == 'critical_clock' else (72,)
        if not args.quick:
            wanted = (48, 96) if label == 'critical_clock' else (72, 96)
        if label != 'critical_code2':
            for n in wanted:
                r = cache.get(n) or c.exact_quotient(word, n, 9 * n // 5, Y=Y, raw=True)
                if r.get('image_rank') == 2:
                    root_rows(word, n, Y, r['metric'])
    word = c.Q.word_integer(27, 4000)
    for n in (24,) if args.quick else (24, 40):
        r = c.exact_quotient(word, n, 9 * n // 5, Y=28, raw=True)
        c.check(not r['odd']['excludes'], 'actual integer control is not excluded')
        root_rows(word, n, 28, r['metric'])
    return c.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
