"""Exact native half-source and source-pair trace evidence.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/main.py

Standard-library integers and Fractions, tools.Checker, local exact inputs.
Full and --quick have identical coverage; normally a few minutes. Reconstructs
five period-least minus-linked native sources, 164 supplied plus-linked sources
and a literal pair-sum period descent for each, the half-trace failures, the
105-seed rational terminal, and 200 specified census rows. This does not replay
the discovery census or assert the 164 sources exhaust a range. It proves no
ordinary coverage, termination on untested inputs, or conjecture.
"""

import json
import sys
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from arithmetic import (beta, carry, conductor, decode, follow, halves,
                        least_period, literal, need, oddpart, prefix_sieve)


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def period_minimal():
    rows = asset('minus_sources.json')
    need([r['d'] for r in rows] == [59, 499, 149, 3607, 1091], 'five specified native forcings')
    bounds = [0]+[beta(k) for k in range(1, 94)]
    leaves = prefix_sieve(12)
    for r in rows:
        w, d = r['word'], r['d']
        xs = literal(w, d)
        need(conductor(w) == d and min(xs) >= 3*d, 'native conductor and size')
        need((len(w), sum(w), min(xs)) == (r['K'], r['A'], r['minimum']), 'witness counts and minimum')
        hs = halves(w)
        need(hs and any(h['minus'] for h in hs) and not any(h['plus'] for h in hs), 'one cancellation only')
        need(least_period(d, len(w)-1, bounds, leaves, 12) == (0, []), 'no shorter nontrivial native cycle')
    # A direct scan cross-checks the exact pruning on small cases, including
    # exceptional period-one cycles. The forcing-251 target is a larger control.
    for d, cap in ((1, 12), (5, 4), (13, 5), (59, 6), (125, 3)):
        need(least_period(d, cap, bounds, leaves, 12) == least_period(d, cap, bounds), 'prefix sieve agrees with direct enumeration')
    p, cycles = least_period(251, 40, bounds, leaves, 12)
    need(p == 40 and cycles == [(91, 40, 74)], 'forcing-251 positive control')


def pair_supplies():
    rows = asset('plus_sources.json')
    need(len(rows) == len({(r['d'], tuple(r['word'])) for r in rows}) == 164, 'distinct finite source set')
    trace_success, trace_period = 0, 0
    for r in rows:
        w, d = r['word'], r['d']
        xs = literal(w, d)
        k, a = len(w), sum(w)
        need(min(xs) >= 3*d and conductor(w) == d, 'native half source')
        hs = [h for h in halves(w) if h['plus']]
        need(hs, 'plus linkage')
        for h in hs:
            need(decode(oddpart(h['cu']+h['cv']), k//2, a//2) is None, 'direct normalized trace lacks half-cell membership')
        i, j = r['pair']
        need(0 <= i < j < k, 'two distinct original phases')
        seed = oddpart(xs[i]+xs[j])
        need(seed == r['seed'] and 0 < seed < max(xs), 'strictly smaller integral seed')
        target = follow(seed, d)
        need(target['transient'] == r['transient'] and target['word'] == r['target'], 'specified literal transient and target')
        ys = literal(target['word'], d)
        need(1 <= len(ys) < k and ys != [d], 'nontrivial actual period decrease')
        need(conductor(target['word']) == d//gcd(d, seed), 'entire conductor, including prime powers')
        ts = {oddpart(xs[h['cut']]+xs[(h['cut']+k//2) % k]) for h in hs}
        outcomes = [follow(z, d) for z in ts]
        good = [v for v in outcomes if (v['K'], v['M']) < (k, max(xs)) and not (v['K'] == 1 and v['anchor'] == d)]
        trace_success += bool(good)
        trace_period += any(v['K'] < k for v in good)
    need((trace_success, trace_period) == (14, 13), 'restricted half-trace coverage')
    # A real trace-decoder positive control from the retained equal-clock grammar.
    u = [1,1,1,1,2,1,2,1,1,1,4,1,2,2,3]
    v = [2,1,3,3,1,2,1,2,1,1,2,1,1,2,1]
    f = [1,1,2,1,1,1,1,2,1,1,3,1,1,6,1]
    need(decode(oddpart(carry(u)+carry(v)), 15, 24) == f, 'nonempty trace-decoder domain')
    xs, ys = literal(u+v, 186793), literal(f, 186793)
    need(oddpart(xs[0]+xs[15]) == ys[0], 'literal grammar trace')


def pair_terminal():
    d, p = 2428309, 186793
    w = [1,1,2,1,2,1,3,1,2,1,2,1,1,4,1]
    xs = literal(w, d)
    need((len(w), sum(w), min(xs), max(xs), conductor(w)) == (15, 24, 31844251, 169026569, d), 'rational terminal')
    seeds = {oddpart(xs[i]+xs[j]) for i in range(15) for j in range(i+1, 15)}
    need(len(seeds) == 105, 'complete pair seed set')
    for n in seeds:
        need(n % p, 'retained prime in seed')
        v = follow(n, d)
        need((v['K'], v['M']) >= (15, max(xs)), 'every pair seed closes without rank decrease')
    need(all(p % r for r in range(2, isqrt(p)+1)), 'prime modulus')
    order = 46698
    need(pow(2, order, p) == 1 and all(pow(2, order//r, p) != 1 for r in (2, 3, 43, 181)), 'exact dyadic order')
    need(pow(2, 6228, p) == 3 and pow(2, 23349, p) == p-1, 'two exact logarithms')
    ds = []
    for r in range(1, 15):
        for s in range(r, r+10):
            a = (6228*r+23349-s) % order
            ds.append((min(a, order-a), r, s))
    need(min(ds) == (1550, 4, 13), 'bounded positive-pair cancellation obstruction')
    # Required sign controls: fixed endpoints cannot be accepted as descents.
    for start, dsign in ((5, -1), (-5, 1)):
        xs = [start, 7 if start > 0 else -7]
        v = follow(oddpart(sum(xs)), dsign)
        need(v['K'] == 1 and abs(v['anchor']) == 1, 'least sign control reaches only fixed point')


def sampled_census():
    rows = asset('sampled_census.json')
    need(len(rows) == len({r['d'] for r in rows}) == 200, 'specified census sample')
    bounds = [0]+[beta(k) for k in range(1, 94)]
    need(max(bounds) == 1193 and bounds.index(1193) == 41, 'complete minimum budget')
    leaves = prefix_sieve(12)
    for r in rows:
        got = least_period(r['d'], r['P'] or 93, bounds, leaves, 12)
        need(got == (r['P'], [tuple(t) for t in r['cycles']]), 'entire sampled least-period row')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for check in (period_minimal, pair_supplies, pair_terminal, sampled_census):
        try:
            check()
        except (ArithmeticError, ValueError, KeyError, TypeError) as error:
            checker.check(check.__name__, False, str(error))
        else:
            checker.check(check.__name__, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
