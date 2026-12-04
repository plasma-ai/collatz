"""Exact finite checks; no universal solvency or termination proof.

Default: all declared ranges, single threaded, normally under two minutes
and 1 GiB for the original groups; structured scans can take several minutes.
--quick reduces switching, the exploratory WC scan and the general clock scan,
while preserving the native cutoff and coefficient certificates used in proofs.
Claim wrappers select the groups documented in the evidence index.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import payment_checks
import interaction_checks
import structured_checks
import mixed_checks
import extension_checks


def run(owner=None):
    args = evidence_parser(__doc__).parse_args()
    spec = json.loads((HERE / 'assets' / 'spec.json').read_text())
    groups = {
        'joint': payment_checks.joint,
        'families': payment_checks.families,
        'continuation': payment_checks.continuation,
        'switching': payment_checks.switching,
        'greedy': payment_checks.greedy_scan,
        'counterexamples': payment_checks.counterexamples,
        'controls': payment_checks.controls,
        'quadratic': interaction_checks.quadratic,
        'cubic_scan': interaction_checks.cubic_scan,
        'cubic_fixtures': interaction_checks.cubic_fixtures,
        'horizon': interaction_checks.horizon,
        'critical_words': interaction_checks.critical_words,
        'interaction_controls': interaction_checks.interaction_controls,
        'return_failures': interaction_checks.return_failures,
        'digit_failure': interaction_checks.digit_failure,
        'stopped': interaction_checks.stopped,
        'envelope_examples': interaction_checks.envelope_examples,
        'adaptive_horizons': structured_checks.horizons,
        'simple_payment': structured_checks.simple,
        'periodic_payment': structured_checks.periodic,
        'burst_examples': structured_checks.burst_examples,
        'burst_packing': structured_checks.packing,
        'five_run_payment': structured_checks.five_run,
        'weighted_carry': structured_checks.weighted_carry,
        'expanding_clock': structured_checks.general_clock,
        'source_clock_repairs': mixed_checks.source_repairs,
        'mixed_families': mixed_checks.families,
        'mixed_certificates': mixed_checks.certificates,
        'mixed_finite_clock': mixed_checks.finite_clock,
        'mixed_banks': mixed_checks.banks,
        'falling_continuation': extension_checks.falling,
        'binary_macros': extension_checks.binary,
        'window_reduction': extension_checks.windows,
        'window_boundary': extension_checks.boundary,
        'window_period': extension_checks.period,
        'window_crosscheck': extension_checks.crosscheck,
    }
    selections = {
        'L9283': ('joint', 'controls'),
        'L9284': ('families',),
        'L9285': ('joint', 'continuation', 'switching', 'greedy', 'controls'),
        'L9286': ('counterexamples',),
        'L9287': ('quadratic', 'return_failures', 'interaction_controls'),
        'L9288': ('cubic_fixtures', 'return_failures'),
        'L9289': ('cubic_scan', 'cubic_fixtures', 'critical_words', 'interaction_controls'),
        'L9290': ('cubic_scan', 'horizon'),
        'L9291': ('stopped', 'envelope_examples'),
        'L9292': ('cubic_scan', 'cubic_fixtures', 'return_failures'),
        'L9293': ('digit_failure',),
        'L9294': ('return_failures',),
        'L9295': ('adaptive_horizons',),
        'L9296': ('simple_payment', 'cubic_scan'),
        'L9297': ('burst_examples',),
        'L9298': ('burst_packing',),
        'L9299': ('five_run_payment', 'cubic_scan', 'burst_examples', 'periodic_payment'),
        'L9300': ('weighted_carry',),
        'L9301': ('expanding_clock',),
        'L9302': ('mixed_certificates', 'mixed_families'),
        'L9303': ('mixed_families', 'mixed_certificates'),
        'L9304': ('mixed_banks', 'mixed_families'),
        'L9305': ('mixed_finite_clock',),
        'L9306': ('falling_continuation',),
        'L9307': ('binary_macros',),
        'L9568': ('binary_macros',),
        'L9309': ('window_reduction', 'window_boundary', 'window_crosscheck'),
        'L9310': ('window_period',),
        'L9311': ('falling_continuation',),
        'L9312': ('binary_macros',),
        'extensions': ('falling_continuation', 'binary_macros', 'window_reduction',
                       'window_boundary', 'window_period', 'window_crosscheck'),
        'mixed': ('source_clock_repairs', 'mixed_families', 'mixed_certificates',
                  'mixed_finite_clock', 'mixed_banks'),
        'structured': ('adaptive_horizons', 'simple_payment', 'periodic_payment',
                       'burst_examples', 'burst_packing', 'five_run_payment',
                       'weighted_carry', 'expanding_clock'),
        'interactions': ('quadratic', 'cubic_scan', 'cubic_fixtures', 'horizon',
                         'critical_words', 'interaction_controls', 'return_failures',
                         'digit_failure', 'stopped', 'envelope_examples'),
    }
    selected = selections[owner] if owner is not None else tuple(groups)
    checker = Checker()
    for name in selected:
        try:
            detail = groups[name](spec, args.quick)
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(f'{name}: {detail}', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(run())
