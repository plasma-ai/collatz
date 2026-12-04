"""Finite source, residue and first-dip checks; no uniform estimate inferred."""

from __future__ import annotations

import json
import runpy
from fractions import Fraction as F
from pathlib import Path


def check(checker):
    modules = [
        'residue_shells',
        'residue_forcing',
        'residue_spectrum',
        'fractional_return_bank',
        'residue_poisson',
        'residue_control',
        'root_dip',
    ]
    for module in modules:
        runpy.run_module('util.' + module, run_name='__main__')
        checker.check(module + ' exact obligations completed', True)
    # Read only results freshly reconstructed by the calls above.
    output = Path(__file__).resolve().parents[1] / 'output' / 'residue'
    plus = json.loads((output / 'root_dip_3_1.json').read_text())
    minus = json.loads((output / 'root_dip_3_-1.json').read_text())
    five = json.loads((output / 'root_dip_5_1.json').read_text())
    frac = lambda item: F(item['exact'])
    checker.check(
        'actual six-root landing witness',
        plus['largest_landing'] == {'y': 388, 'roots': [689, 763, 859, 919, 967, 1017]},
    )
    checker.check(
        'complete ternary root dips',
        plus['prefix_status'] == minus['prefix_status'] == {'dip': 171},
    )
    checker.check(
        'quinary root remainder retained',
        five['prefix_status'] == {'dip': 186, 'unresolved_above_A': 121},
    )
    checker.check(
        'actual pre/post overlap witness',
        [plus['first_cross'][k] for k in ['H', 'exit', 'pre', 'post']]
        == [2048, 2429, 1, 35],
    )
    checker.check(
        'strict failure of complete landing-price contractivity',
        frac(plus['complete_landing_proxy_over_A'][1])
        < frac(plus['prices_over_A']['post'][0]),
    )
    checker.check(
        'strictly positive omitted cross price',
        frac(plus['omitted_cross_price_over_A'][0]) > 0,
    )
    checker.check(
        'weighted first-dip price enclosure',
        F(87958583354, 10**11)
        < frac(plus['prices_over_A']['weighted_landing'][0])
        <= frac(plus['prices_over_A']['weighted_landing'][1])
        < F(87958583358, 10**11),
    )
    checker.check(
        'complete actual ternary tails',
        frac(plus['remaining_root_price_upper_over_A'])
        == frac(minus['remaining_root_price_upper_over_A'])
        == 0,
    )
    checker.check(
        'entire quinary root-price tail enclosed',
        0 < frac(five['remaining_root_price_upper_over_A']) < F(2944534, 10**9),
    )
    poisson = json.loads((output / 'residue_poisson_3_1.json').read_text())
    witness = next(h for h in poisson['levels'][0]['hubs'] if h['M'] == 9)
    checker.check(
        'omitting the cohort forcing is incompatible',
        F(witness['pi_boundary_plus_refinement']) == F(127, 133),
    )
    checker.check(
        'exact three-term mean witness',
        list(map(F, witness['parts'])) == [F(891, 133), F(2538, 133), F(428, 133)],
    )
