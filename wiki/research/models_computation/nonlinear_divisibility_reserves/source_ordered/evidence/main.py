"""Replay the complete declared source-order and merger evidence.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py

Default checks include all 8,388,608 sources congruent to 3 modulo 4 below
2^25, 478 original sources, the 191 literal packet edges, source-sorted
certificate replay, all listed native counterexamples, exact affine guards,
incoming-root identities, six joint CRT sources, and four control cycles.
--quick omits only the complete base and does not verify that base claim.
The system C compiler is needed for the full base. All other arithmetic is
exact Python integer or Fraction arithmetic. No optimizer, network call or
cached success is consumed. Generated files stay in ignored output/.
Finite checks do not establish unbounded coverage or the Collatz conjecture.
All obligations remain active under python -O.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from util import attack_checks, joint_mergers, root_coordinates, source_certificates

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def audit_base() -> dict:
    cap = 4096
    data = '25 4096\n' + ' '.join(map(str, attack_checks.coefficient_boundary(cap))) + '\n'
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    binary = output / 'audit_base'
    subprocess.run(
        ['cc', '-std=c11', '-O2', '-Wall', '-Wextra', '-Werror',
         str(HERE / 'util/audit_base.c'), '-o', str(binary)], check=True,
    )
    completed = subprocess.run(
        [str(binary)], input=data, text=True, capture_output=True, check=True,
    )
    result = json.loads(completed.stdout)
    expected = {
        'height': 25, 'literal_3mod4_sources': 8388608,
        'max_tau': 298, 'max_tau_source': 26716671,
        'max_intermediate': 153148462601876,
        'max_tau_minus_2h2': 9, 'excess_source': 27, 'over_quadratic': 2,
    }
    attack_checks.require(result == expected, 'complete declared finite base')
    return result


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    require = attack_checks.require
    try:
        result = {'mode': 'quick without base' if args.quick else 'full'}
        if not args.quick:
            print('Replaying the complete declared base.', flush=True)
            result['base'] = audit_base()
        print('Replaying source-ordered certificates and controls.', flush=True)
        sources = source_certificates.run()
        require(sources['declared_inputs'] == 478, 'declared source count')
        require(sources['packet_edges'] == 191, 'literal packet count')
        require(sources['source_ordered_sparse_certificates'] == 78117,
                'declared sparse certificate coverage')
        require(sources['distinct_certified_edges'] == 314370,
                'declared finite edge coverage')
        require(sources['diagonal_and_exact_payment_checks'] == 921,
                'diagonal stability comparisons')
        result['source_certificates'] = sources
        print('Replaying joint guards, all-length cutoffs and root coordinates.', flush=True)
        mergers = joint_mergers.run()
        last = mergers['exact_odd_cap'][-1]
        require(last['n'] == 258280327 and last['D'] == 17, 'native odd-cap source')
        require([r['max_length'] for r in last['checks']] == [28, 27, 27, 26]
                and all(r.get('none_at_any_length') for r in last['checks']),
                'exhaustive one-extra-digit failure')
        roots = root_coordinates.run()
        crt = roots['adaptive_adversarial_tests']
        require([row['first_merger']['j'] for row in crt] == [13, 53, 87, 213, 668, 956],
                'declared joint CRT first mergers')
        require(roots['targeted_sparse_replay'] == {
            'source_certificates': 1444, 'stored_vertices': 7098, 'declared_sources': 6,
        }, 'independent source-sorted CRT replay')
        result.update({'mergers': mergers, 'roots': roots})
        thresholds = attack_checks.exact_thresholds()
        require(thresholds['first_M_ge_2pow25'] == 22619
                and thresholds['first_extremal_ge_2pow25'] == 23673,
                'exact crossing thresholds')
        floors = thresholds['record_floors']
        require(floors['22618'][0] == 30404188 and floors['22619'][0] == 45086468
                and floors['23672'][1] == 32525517 and floors['23673'][1] == 58068030,
                'reported crude and extremal record floors')
        result.update({
            'thresholds': thresholds,
            'residue_attempt': attack_checks.residue_attempt(),
            'certified_log': attack_checks.repaired_log_interval(),
            'comparison_controls': attack_checks.controls(),
        })
        output = HERE / 'output'
        output.mkdir(exist_ok=True)
        (output / ('quick.json' if args.quick else 'full.json')).write_text(
            json.dumps(result, indent=2) + '\n',
        )
        checker.check('declared exact source-order, merger and arithmetic evidence', True)
    except (ArithmeticError, ValueError, KeyError, IndexError, OSError,
            subprocess.CalledProcessError) as error:
        checker.check('declared exact source-order, merger and arithmetic evidence',
                      False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
