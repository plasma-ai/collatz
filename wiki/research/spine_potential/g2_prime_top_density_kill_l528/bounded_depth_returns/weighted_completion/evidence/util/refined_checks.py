"""Finite checks for refined pd interpolation and level-relative costs.

Exact inputs are the local helper domains and assets/refined_banks.json.
No infinite phase coverage, ordinary integer realization, or minimum
coefficient cost follows from these checks.
"""

import json
from fractions import Fraction
from pathlib import Path

from . import (
    refined_banks,
    refined_delay,
    refined_levels,
    refined_microperiod,
    refined_targets,
    refined_transport,
)
from .common import need


def retained_lifts(computed):
    path = Path(__file__).resolve().parents[1] / 'assets/refined_banks.json'
    witnesses = json.loads(path.read_text())
    need(len(witnesses) == len(computed) == 18, 'complete refined bank domain')
    checked = 0
    for witness, result in zip(witnesses, computed):
        for key in ('map', 'seed', 'm', 'a0', 'starts', 'refinements', 'profile'):
            need(witness[key] == result[key], 'retained exact bank specification')
        tag, seed = witness['map'], int(witness['seed'])
        starts, hh, m = witness['starts'], witness['refinements'], witness['m']
        D = refined_transport.data(tag, seed, max(starts) + m + 1)
        L = refined_transport.normalize(D)
        for kind in ('source_lift', 'unit_lift'):
            gamma = witness[kind]
            if gamma is None:
                continue
            need(len(gamma) == len(starts), 'coefficient input dimensions')
            need(all(isinstance(c, int) for c in gamma), 'integer coefficients')
            need(sum(gamma) == 0, 'retained coefficient-sum row')
            for s in range(m):
                pair, _ = refined_banks.full_pair(D, L, starts, hh, gamma, s)
                need(pair[2] == 0, 'retained zero rows on one literal orbit')
            pair, cost = refined_banks.full_pair(D, L, starts, hh, gamma, m)
            need(
                pair[0] != 0 and pair[2] != 0 and cost > 0,
                'retained nonzero source and first value with charged cost',
            )
            if kind == 'unit_lift':
                need(pair[2] == 1, 'retained unit-value image')
                opt = result['unit_image_lattice']['optimum']
                exact_ratio = Fraction(
                    2 ** (max(starts) + m), abs(pair[0]) + abs(pair[1])
                )
                need(
                    exact_ratio == Fraction(2 ** opt['precision'], int(opt['height'])),
                    'retained lift attains independently recomputed unit-image optimum',
                )
            checked += 1
    return checked


def run():
    targets = refined_targets.run()
    need(
        [r['l1'] for r in targets['ternary']] == [15, 47, 105, 175, 353, 687],
        'retained singleton completion costs',
    )
    transport = refined_transport.run()
    need(
        transport['cases'][0]['rows'][0]['correction'] == '315',
        'full original-pd refinement correction',
    )
    micro = refined_microperiod.run()
    levels = refined_levels.run()
    need(
        [[a['best_count'] for a in r['occupancy']] for r in levels]
        == [[1, 2, 2, 3], [1, 2, 2, 3], [1, 1, 1, 1], [1, 2, 3, 5], [1, 1, 1, 2]],
        'level-relative occupancy witnesses',
    )
    delay = refined_delay.run()
    banks = refined_banks.run()
    for row in banks['cases']:
        if row['map'] == 'collatz':
            lattice = row['unit_image_lattice']
            need(
                lattice['target_multiplier'] == lattice['source_step'] == '1',
                'entire reduced Collatz image is the ordinary integer plane',
            )
    return dict(
        symbol=targets['symbol']['exact_rational_samples'],
        singleton=sum(len(targets[key]) for key in ('ternary', 'quinary', 'refined')),
        transport=sum(len(r['rows']) for r in transport['cases']),
        microperiod=micro['exact_unit_targets'],
        finite_pd=len(micro['actual_pd_cases']),
        level_samples=len(levels),
        spacing=delay['spacing_checks'],
        finite_prefixes=len(delay['periodic']['finite_integer_prefixes']),
        variable_banks=len(banks['cases']),
        retained_lifts=retained_lifts(banks['cases']),
    )
