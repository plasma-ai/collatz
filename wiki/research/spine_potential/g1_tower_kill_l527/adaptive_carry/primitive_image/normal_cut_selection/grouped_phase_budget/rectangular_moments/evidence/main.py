"""Exact source-conditioned contacts and rectangular carry quotients.

Reconstruct polynomial-module metrics and compare independent moment and Schur
formulas, full primitive clearings, actual source valuations and root controls.
Full mode covers four block metrics, two diagonal-price counterexamples, three
smoothing blocks, five rectangular families, 22 one-degree lifts, and a finite
integer-prefix audit. Quick mode retains the TM 40-to-80 block and seed-27
endpoint, omitting the larger families. Arithmetic decisions use integers and
rationals (python-flint and Fraction); decimal logs are display only. Expected
runtime is several minutes in full mode. No finite test proves a cofinal rate.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/main.py
"""

# ruff: noqa: E402
from fractions import Fraction
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(0)

from exact_checks import CHECKS
import slack
import metric_blocks
import innovations
import smoothing
import rectangular
import moment
import moment_schur
import endpoint
import cycle_controls
import prefix_audit


def read(name):
    return json.loads((OUTPUT / name).read_text())


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cycle_controls.run()
    endpoints = [endpoint.run(27, 40)]
    if not args.quick:
        endpoints.append(endpoint.run(16063, 80))
    roots = endpoint.root_and_multiplier_controls()
    checker.check('all three multiplier/sign root controls', len(roots) == 3)
    (OUTPUT / 'endpoint.json').write_text(json.dumps(dict(saturation=endpoints, controls=roots), indent=2) + '\n')

    blocks = [('tm', 40, 80)]
    if not args.quick:
        blocks += [('burst', 120, 170), ('tm', 80, 84), ('seed27', 20, 40)]
    for kind, old, new in blocks:
        metric_blocks.run(kind, old, new)
        record = read(f'metric_{kind}_{old}_{new}.json')
        checker.check(f'positive full trace {kind} {old}:{new}', Fraction(record['tau']) > 0)

    counterexamples = [('tm', 40, 80)]
    if not args.quick:
        counterexamples.append(('burst', 120, 170))
    for kind, old, new in counterexamples:
        innovations.run(kind, old, new)
        record = read(f'innovations_{kind}_{old}_{new}.json')
        checker.check(f'diagonal shortcut fails at the original source {kind}', Fraction(record['correction_over_diagonal']) > 1)

    smooth_cases = [('tm', 40, 80)]
    if not args.quick:
        smooth_cases += [('burst', 120, 170), ('seed27', 20, 40)]
    for case in smooth_cases:
        smoothing.run(*case)

    families = [('tm', 40, 80, [40, 45, 50, 60, 79], 50)]
    if not args.quick:
        families += [
            ('tm', 40, 190, [95, 118, 142, 189], -1),
            ('burst', 120, 170, [85, 95, 106, 127, 169], 106),
            ('seed27', 20, 40, [20, 25, 30, 39], 25),
            ('seed16063', 24, 80, [40, 50, 60, 79], 50),
        ]
    moment_records = []
    for kind, old, new, degrees, test_degree in families:
        rectangular.run(kind, old, new, degrees)
        record = read(f'rectangular_{kind}_{old}_{new}.json')
        checker.check(f'exact rectangular degree domain {kind} {new}', [r['degree'] for r in record['records']] == degrees)
        moment_records += moment.run(kind, old, new, test_degree)
    (OUTPUT / 'moment.json').write_text(json.dumps(moment_records, indent=2) + '\n')
    for row in moment_records:
        checker.check('silent-column count on the stated finite domain', row['silent_columns'] == (row['degree'] + 1 if row['contact_deficit'] == 1 else 0))
    moment_schur.run('tm', 40, 80, 50)
    if not args.quick:
        moment_schur.run('burst', 120, 170, 106)

    if args.quick:
        slack.run('tm', [40])
        print('QUICK: larger blocks, other integer, prefix audit and remaining lift domains omitted')
    else:
        lifts = slack.run('tm', [40, 80, 120, 190])
        lifts += slack.run('burst', [120, 170, 326])
        lifts += slack.run('seed27', [12, 20, 40, 60])
        checker.check('22 guarded one-degree lifts', len(lifts) == 22)
        checker.check('strict finite one-degree improvement', all(Fraction(r['new_cost']) < Fraction(r['old_cost']) for r in lifts))
        audit = prefix_audit.run(16063, 24, [80, 160, 240, 320])
        checker.check('finite actual prefix length', audit['prefix_length'] == 149)
        checker.check('formal continuation is not assigned the prefix integer', [r['inside_integer_prefix'] for r in audit['records']] == [True, False, False, False])

    # These are the inherited implementation guards, not independent reviews.
    import local_checks
    import bootstrap
    checker.check('local exact obligations', CHECKS.finish() == 0)
    if not args.quick:
        checker.check('inherited grouped-kernel obligations', local_checks.CHECKS.finish() == 0)
    checker.check('inherited full-image obligations', bootstrap.CHECKS.finish() == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
