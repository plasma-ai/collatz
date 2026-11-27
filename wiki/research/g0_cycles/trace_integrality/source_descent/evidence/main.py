"""Exact evidence for source-conditioned height, rotation and window descent.

Checks all primitive necklaces with 2 <= K <= 9 and 3^K < 2^A < 4^K,
each scaled by its minimal positive forcing; this is not an ordinary-source
census. Checks the 13 named literal controls, complete finite graphs below
their maxima when M < 10^6, all feasible heights for the remaining control,
4385 balanced cells through K=120, all bounded proper-window closings, the
coprime 77-letter obstruction, the prime-power and rounded-strip failures,
and the exact comparison populations stated by the mathematical owner.

Arithmetic: Python integers and fractions; repository tools.Checker only.
Inputs: the adjacent assets and the earlier trace-integrality rank witnesses.
Full command, from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_descent/evidence/main.py
Expected runtime: under a few minutes. No infinite ordinary existence claim
is checked, and no cached success or disposable input is consumed.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from util import graphs, heights, rotations, smoothing, strip, windows
from util.common import CHECKER, canon, carry, comps, literal, need, primitive
from util.controls import controls
from util.swap_baseline import run as swap_baseline
from util.window_baseline import run as window_baseline

from tools import evidence_parser

HERE = Path(__file__).resolve().parent


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def fresh_small_words():
    for K in range(2, 10):
        for A in range(K + 1, 2 * K):
            if (1 << A) <= 3**K:
                continue
            for e in comps(A, K):
                if primitive(e) and canon(e) == e:
                    yield e


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    expected = asset('finite_counts.json')
    sources = controls()
    need(len(sources) == 13, 'complete literal control set')
    balanced = heights.balanced_tests()
    need(balanced['coprime_cells'] == 4385, 'balanced adjacent-intercept domain')
    height_rows = heights.control_tests()
    height_counts = [dict(m=r['m'], b=r['b'], K=len(r['source']), counts=r.get('counts'))
                     for r in height_rows]
    need(height_counts == expected['height_controls'], 'complete direct height counts')
    need(heights.census()['counts'] == expected['heights'], 'complete canonical height census')
    for c, h in zip(sources, height_rows):
        if max(c['source_values']) >= 1_000_000:
            need(h.get('counts', {}).get('valid') == 64, 'large source completed directly')
            continue
        g = graphs.test(c)
        if h.get('counts') is not None:
            need(len(g['admissible_heights']) == h['counts']['integral_descents'],
                 'independent complete graph matches height enumeration')
        if c['b'] in (191, 251, 277):
            need(not g['same_cell_cycles'], 'complete same-cell smaller-maximum absence')
    print('Checked balanced cells, all small sources and complete control height families.', flush=True)

    rs = dict(sources=0, sources_with_interpolation=0, interpolations=0,
              two_level=0, integer=0, source_law=0, nonunit_E=0,
              nonunit_integer=0, nonunit_source_law=0)
    ss = dict(sources=0, moves=0, max_moves=0, incomparable_denominator_moves=0,
              denominator_divides_previous_moves=0, previous_divides_denominator_moves=0)
    for e in fresh_small_words():
        D = (1 << sum(e)) - 3**len(e)
        b = D // gcd(D, carry(e, 3))
        need(b != 1, 'small source domain contains no nontrivial ordinary cycle')
        rows = rotations.tests(e, 3, b)
        rs['sources'] += 1
        rs['sources_with_interpolation'] += bool(rows)
        for row in rows:
            rs['interpolations'] += 1
            rs['two_level'] += row['two_level']
            rs['integer'] += row['integral']
            rs['source_law'] += row['source_law']
            if row['E'] > 1:
                rs['nonunit_E'] += 1
                rs['nonunit_integer'] += row['integral']
                rs['nonunit_source_law'] += row['source_law']
        trace = smoothing.smooth(e)['trace']
        moves = len(trace) - 1
        ss['sources'] += 1
        ss['moves'] += moves
        ss['max_moves'] = max(ss['max_moves'], moves)
        for x, y in zip(trace, trace[1:]):
            a, b = x['denominator'], y['denominator']
            ss['denominator_divides_previous_moves'] += a % b == 0
            ss['previous_divides_denominator_moves'] += b % a == 0
            ss['incomparable_denominator_moves'] += bool(a % b and b % a)
    need(rs == expected['rotation_interpolation'], 'complete rotation interpolation census')
    need(ss == expected['smoothing'], 'complete rational smoothing census')
    for c in sources:
        rows = rotations.tests(c['source'], c['m'], c['b'])
        if c['m'] == 5 and c['source_values'][0] == 13:
            hit = next(r for r in rows if r['target'] == (1, 3, 3))
            need(hit['source_law'] and hit['E'] == 3, 'nonunit source-derived multiplier-five descent')
        if c['m'] == 181 and c['source_values'][0] == 27:
            hit = next(r for r in rows if r['target'] == (6, 9))
            need(hit['source_law'] and hit['E'] == 7, 'nonunit source-derived multiplier-181 descent')
        if (c['m'], c['source_values'][0]) in ((5, 17), (181, 35)):
            need(rows and all(not r['integral'] for r in rows), 'primitive residual order obstruction')
    e = (1, 1, 1, 3, 1, 3)
    trace = smoothing.smooth(e)['trace']
    need(trace[0]['denominator'] == 59 and trace[1]['denominator'] == 5,
         'smoothing can introduce a new denominator prime')
    print('Checked partial source supplier, literal rank and rational smoothing.', flush=True)

    rotations.order_census()
    e = (31, 31) + (1,) * 75
    D = (1 << sum(e)) - 3**len(e)
    content = gcd(D, carry(e, 3))
    need(content == 331 and gcd(len(e), sum(e)) == 1, 'coprime literal obstruction input')
    b = D // content
    need(literal(e, 3, b) is not None, 'complete long-source integer rows')
    rows = rotations.tests(e, 3, b)
    two = [r for r in rows if r['two_level']]
    need(len(rows) == 2204 and len(two) == 58 and all(not r['integral'] for r in rows),
         'all long-source interior rotation words fail closure')
    for row in two:
        W = sum((1 << sum(e[:i])) * 3**(len(e)-1-i)
                for i, h in enumerate(row['profile']) if h)
        need(W % 331 != 0 and row['H'] == 30, 'all long-source two-level cuts retain order thirty')
    need(pow(2, 21, 49) == 1 and pow(2, 3, 7) == 1 and pow(2, 3, 49) != 1,
         'full prime power rejects a first-order false admission')
    for n, modulus, expected_max in [(5, 5, 8), (8, 13, 23), (16, 6487, 23)]:
        values = [0]
        for i in range(n):
            values += [3 * value + (1 << i) for value in values]
        counts = {}
        for value in values:
            residue = value % modulus
            counts[residue] = counts.get(residue, 0) + 1
        need(len(values) == 1 << n and max(counts.values()) == expected_max,
             'uniform multiplicity-less-than-length counterexample')
    print('Checked coprime and full-prime-power obstruction witnesses.', flush=True)

    strip_rows = [strip.test(c) for c in sources if c['source_values'][0] < 100_000]
    strip_counts = [dict(m=r['m'], b=r['b'], anchor=r['anchor'], fixed=len(r['fixed']))
                    for r in strip_rows]
    need(strip_counts == expected['strip'], 'complete small-anchor strip counts')
    five = next(r for r in strip_rows if r['m'] == 5 and r['anchor'] == 17)
    need([r['z'] for r in five['fixed']] == [17, 34], 'no forced interior partial fixed point')
    rounded = next(r for r in five['rounded_interior_fixed'] if r['start'] == 18)
    need(rounded['path'] == [18, 46, 29] and rounded['effective_forcing'] == [2, 2, -1],
         'rounding loses literal unit forcing')
    window_rows = [windows.test(c) for c in sources]
    counts = [dict(m=r['m'], b=r['b'], K=r['K'], stats=r['stats']) for r in window_rows]
    need(counts == expected['windows'], 'all bounded closing exponents and source intervals')
    large = next(r for r in window_rows if r['b'] == 137264267)['stats']
    need(large['nonfixed'] == 17 and large['nonfixed_inside_source_box'] == 16,
         'proper-period descent with larger maximum is retained')
    print('Checked partial-return failures and coupled source-window intervals.', flush=True)

    need(window_baseline() == asset('baseline.json'), 'disjoint window comparison populations')
    swaps = json.loads(json.dumps(swap_baseline()))
    need(swaps == asset('swaps.json'), 'source rotations excluded from swap comparison populations')
    print('Checked the complete descriptive window and swap populations.', flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
