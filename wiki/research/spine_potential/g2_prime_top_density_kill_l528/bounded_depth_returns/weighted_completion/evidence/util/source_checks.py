"""Finite source-budget, denominator-cost and full-content checks.

All certificates are recomputed from literal fixed seeds or exact rational
phase cells. Formal phase columns are never treated as Collatz realizers.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

from . import (
    source_cofactors,
    source_controls,
    source_events,
    source_inverse,
    source_kernels,
    source_phase,
    source_regressions,
    source_secants,
    source_tuning,
)
from .common import need
from .source_orbits import certificate, orbit, pd_times, prefix, v2


def pinned_secants():
    path = Path(__file__).resolve().parents[1] / 'assets/source_secant_witnesses.json'
    witnesses = json.loads(path.read_text())
    need(len(witnesses) == 3, 'three explicit uniform-pd counterexamples')
    for row in witnesses:
        xs = orbit(row['seed'])
        z = [x + 1 for x in xs]
        P, E = prefix(xs)
        pd = pd_times(xs)
        a, b = row['starts']
        d = row['d']
        for t in (a, b):
            need(t in pd and t + 1 in pd, 'original global pd adjacent pair')
            need(v2(z[t]) == d + 1 and v2(z[t + 1]) == d, 'pair depths')
        result = source_cofactors.secant(z, P, E, a + d, b + d)
        need(result['eta'] == row['eta'], 'exact counterexample anomaly')
        need(result['z'] == row['z'], 'literal endpoint values')
    need(Q(witnesses[0]['eta']) > Q(1, 4), 'quarter bound is false')
    need(Q(witnesses[1]['eta']) < -1, 'contracting word can increase')
    need(Q(witnesses[2]['eta']) > 3, 'unit anomaly bound is false')

    xs = orbit(1851)
    P, E = prefix(xs)
    pd = pd_times(xs)
    cuts, gamma = [4, 58, 59, 81], [96, -96, -1, 1]
    need(all(t in pd for t in cuts), 'contact fixture uses original pd cuts')
    need(
        sum(g * (xs[t] + 1) for t, g in zip(cuts, gamma)) == 0,
        'initial contact value vanishes',
    )
    result = certificate(xs, P, E, cuts, gamma, 1)
    need(
        result['V'] == 4608 and result['e'] == 0 and result['h'] == 9,
        'entire contact content and first value',
    )
    need(
        result['kappa'] == 1 and result['nu'] == 91,
        'no residual odd factor in the contact fixture',
    )
    need(
        (result['A'] // 9, result['B'] // 9)
        == (9063265152766426446590577, -14309286984352661229287500156),
        'complete primitive contact pair',
    )
    need(2 ** result['nu'] < result['H'], 'contact real ratio can be below one')
    return len(witnesses)


def run():
    phase = source_phase.run()
    need(
        len(phase['averages']) == 20 and len(phase['amplifiers']) == 24,
        'full rational phase test domain',
    )
    need(
        all(Q(r['relative_error']) < Q(1, r['q']) for r in phase['averages']),
        'exact finite phase-average oscillations',
    )
    controls = source_controls.run()
    need(controls['fork_secants']['cases'] == 202, 'fork secant test domain')
    amplifiers = [r for r in controls['amplifiers'] if r.get('map') == 'V']
    need(
        len(amplifiers) == 6 and all(r['first'] and r['first_odd'] for r in amplifiers),
        'all fixed-V amplifiers fire and have an odd later value',
    )
    need(
        all(r['first']['constituents_independent'] for r in amplifiers),
        'fixed-V amplifiers use independent complete directions',
    )
    tuning = source_tuning.run()
    actual_tuning = [r for r in tuning['actual'] if not r.get('no_bank')]
    need(
        len(tuning['ideal']) == 7 and len(actual_tuning) == 15,
        'full fixed-value tuning domain',
    )
    need(all(r['kappa'] == 1 for r in actual_tuning), 'tuning pays all odd content')
    regression = source_regressions.run()
    need(
        regression['six_cyclic_determinant'] == 4
        and regression['augmented_index'] == 2,
        'distinguish the cyclic determinant from the augmented lattice index',
    )
    secants = source_secants.run()
    need(
        sum(r['pairs'] for r in secants if r['map'] == 'collatz') == 5438,
        'local word-scale check domain',
    )
    cofactors = [
        source_cofactors.run(seed) for seed in (27, 387, 1851, 77671, 837799, 2**61 - 1)
    ]
    need(sum(r['forks'] for r in cofactors) == 796, 'local cofactor domain')
    pinned = pinned_secants()
    events = [
        source_events.run(*args)
        for args in (
            ('collatz', 27, 48, 0),
            ('collatz', 387, 32, 0),
            ('collatz', 1851, 60, 0),
            ('V', 1, 1100, 0),
            ('V', 27, 1100, 0),
            ('quinary', 7, 1100, 0),
            ('full_digit', 4, 600, 0),
        )
    ]
    need(sum(r['rows'] for r in events) == 3978, 'actual-event domain')
    need(sum(r['actual_errors'] for r in events) == 10, 'nonvacuous actual event tests')
    kernels = [
        source_kernels.run(*args)
        for args in (
            ('collatz', 27, 48, 11, 8),
            ('collatz', 1851, 60, 28, 8),
            ('V', 1, 700, 20, 8),
            ('V', 1, 700, 20, 19),
            ('V', 1, 700, 20, 65),
        )
    ]
    need(
        all(
            len(r['images']) == 2 and all(x['first'] for x in r['images'])
            for r in kernels
        ),
        'all ten source-nonzero kernel images fire',
    )
    inverse = source_inverse.run()
    need(
        [r.get('T') for r in inverse['actual']] == [44, 52, 136],
        'fixed-seed deconvolution realizations',
    )
    need(
        all(int(r['first']['primitive_odd']) == 1 for r in inverse['actual']),
        'full deconvolution odd content',
    )
    return dict(
        phase_averages=20,
        amplifiers=24,
        fixed_value=15,
        secants=5438,
        contact_forks=796,
        pinned_secants=pinned,
        event_rows=3978,
        kernel_images=10,
        inverses=7,
    )
