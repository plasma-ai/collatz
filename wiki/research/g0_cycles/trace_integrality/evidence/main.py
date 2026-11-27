"""Exact finite evidence for trace integrality and its selection limits.

Checks the declared 126 signed targets, scalar cancellation, named map controls,
singular matrices, full-complement witnesses, complete least-rank certificates,
literal window tests and finite residue/equal-half/subsequence censuses.
Requires the repository Python environment, SymPy and a C++17 compiler.
Full run: uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/evidence/main.py
Expected runtime: under a few minutes; no infinite ordinary-source supplier is checked.
"""

from __future__ import annotations

import json
from pathlib import Path

from util.arithmetic import compositions, literal, scalar_census, window_test
from util.census import run as run_census
from util.common import CHECKER, need
from util.probes import test_density, test_equal_halves, test_scalar_cancellation
from util.ranks import check_rank
from util.transport import cell, controls, singular, support_counter

from tools import evidence_parser

HERE = Path(__file__).resolve().parent


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    cell()
    control_rows = controls()
    singular()
    for r in asset('support.json'):
        got = support_counter(
            r['q'], tuple(r['source_word']), r['t'], r['a'], r['target_minimum_bound']
        )
        need(
            json.loads(json.dumps(got)) == r,
            'accepted full-complement source and target bound',
        )
    print(
        'Checked signed target rows, named controls, singular modes and three exact target absences.',
        flush=True,
    )
    witnesses = asset('ranks.json')
    need(
        sorted(r['forcing'] for r in witnesses) == [191, 233, 251, 277, 499],
        'rank witness domain',
    )
    for r in witnesses:
        check_rank(r)
    print(
        'Checked five complete rank certificates, with the 251 height restriction kept explicit.',
        flush=True,
    )
    scalar = scalar_census()
    need(len(scalar['targets']) == 120, 'scalar target domain')
    count = 0
    for w in compositions(8, 13):
        xs = literal(w, forcing=233)
        if xs is not None:
            count += 1
            need(max(xs) >= 4201, 'coprime same-cell maximum')
    need(count == 120, 'coprime same-cell integral count')
    for c in control_rows:
        sign = 1 if c['values'][0] > 0 else -1
        out = window_test(c['word'], c['m'], sign * c['b'])
        expected = int(c['m'] == 3 and abs(c['values'][0]) == 17)
        need(out['nonbaseline'] == expected, 'named-control window outcome')
    cp = asset('coprime.json')
    need(
        cp['forcing'] == 5 and len(cp['source']) == 17 and sum(cp['source']) == 27,
        'coprime source counts',
    )
    need(
        literal(tuple(cp['source']), forcing=5) == cp['source_values'],
        'coprime source rows',
    )
    need(len(set(cp['source_values'])) == 17, 'coprime source primitive period')
    out = window_test(cp['source'], forcing=5)
    target = next(v for v in out['targets'] if v['word'] == (1, 1, 3))
    need(target['values'] == [19, 31, 49], 'density-changing literal target')
    need(
        min(cp['source_values']) > 15 and min(target['values']) > 15,
        'normalized minima above three',
    )
    old = window_test((1, 1, 2, 2, 1, 1, 3, 3), forcing=11)
    need(
        any(v['word'] == (1, 5) and v['values'] == [1, 7] for v in old['targets']),
        'free closing repairs unmodified-window failure',
    )
    print(
        'Checked scalar cancellation, coprime maximum, all named windows and the density change.',
        flush=True,
    )
    probes = dict(
        scalar_cancellation=test_scalar_cancellation(),
        equal_halves=test_equal_halves(),
        density=test_density(),
    )
    need(
        json.loads(json.dumps(probes)) == asset('probes.json'),
        'exact finite repair probes',
    )
    run_census(asset('census.json'), HERE / 'output')
    print(
        'Checked all equal-half pairs, the 167500-word domain and the 490983735-word census.',
        flush=True,
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
