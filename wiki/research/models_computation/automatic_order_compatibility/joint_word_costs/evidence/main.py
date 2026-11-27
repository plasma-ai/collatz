"""Replay finite evidence for word-cost obstructions and sparse reset tests.

From the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/main.py

Full checks use exact integers and fractions, including one 32369-step
positive integer trajectory, 24 two-window laws, finite periodic rates,
the support transducer, and three bounded synthesis cores. Solver cores
are rerun from exact constraints; no independent proof object is claimed.
Unknown is a failure of a claimed core replay, never an UNSAT verdict.
--quick omits periodic-rate enumeration and the bounded solver cores.
These finite checks do not prove the asymptotic theorems or termination.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run(program, output, *args):
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command += [str(HERE / 'util' / program), *args]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    require(result.returncode == 0, result.stdout + result.stderr)
    return json.loads((HERE / 'output' / output).read_text())


def families():
    result = run('literal_families.py', 'literal_families.json')
    require(len(result['two_run_families']) == 4, 'Four literal families')
    require(len(result['outside_paths']) == 7, 'Seven calibration paths')
    require(sum(x['length'] for x in result['outside_paths']) == 118,
            'All 118 native calibration steps')
    require(len(result['controls']) == 4 and len(result['Q_chains']) == 4,
            'Signed/quinary cycles and finite divisibility-budget chains')


def joint():
    result = run('joint_blocks.py', 'joint_blocks.json')
    require(len(result['two_window_cases']) == 24, 'Exact joint laws')
    require(result['one_integer_chain']['total_actual_steps'] == 32369,
            'Entire frozen positive-integer trajectory replayed')
    require(result['one_integer_chain']['following_even_run_lengths'] == [37, 19, 25],
            'Exact common-prefix phase corrections')
    require(result['infinite_final_counter']['weak_Collatz_payment_failure'] == [5, 8, 1, 2],
            'Missing-final-cost scope control is not a rank')


def support():
    result = run('support_graph.py', 'support_graph.json')
    require(result['canonical_product_states'] == 398, 'Complete paired support graph')
    require(sorted(map(len, result['sccs'])) == [1, 31], 'Exact support components')
    require(result['literal_packet_size'] == 191 and result['literal_packet_failures'] == 68,
            'Whole literal packet tested')
    failure = result['first_failures'][0]
    require(failure['n'] == 41 and failure['target'] == 62,
            'Support-height repair fails on a genuine edge')
    probs = result['uniform_digit_closed_support_classes']
    require(sorted(x['seed1_probability'] for x in probs) == ['1/21', '20/21'],
            'Exact absorbing support probabilities')


def periods():
    result = run('finite_periods.py', 'finite_periods.json')
    require(len(result['models']) == 8, 'Four models and two coordinates')
    require(sum(len(b['periods']) for row in result['models']
                for b in row['bases'].values()) == 192, 'All exact phase-aware rates')
    require(len(result['residue_trackers']) == 16, 'Augmented residue periods')


def core(program, output, fixture, *args):
    result = run(program, output, '--sources', str(HERE / 'assets' / fixture),
                 '--timeout', '60000', *args)
    require(result['verdict'] == 'unsat', 'Finite core replay: ' + str(result))
    require(result['sources'] == json.loads((HERE / 'assets' / fixture).read_text()),
            'Exact retained core, no substituted source constraints')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    operations = [('literal blocks, controls, and finite budgets', families),
                  ('joint windows and one integer with fixed endpoint budgets', joint),
                  ('exact support graph and failed flag repair', support)]
    if not args.quick:
        operations += [
            ('exact finite periodic rates', periods),
            ('four-state cap-two reset core', lambda: core(
                'reset_synthesis.py', 'reset_small_2_bv.json',
                'reset_cap_two_core.json', '--cap', '2', '--bv')),
            ('fixed sparse graph with unguarded resets', lambda: core(
                'guarded_resets.py', 'guarded_resets_1_2_small.json',
                'unguarded_reset_core.json', '--phases', '1', '--cap', '2')),
            ('fixed sparse graph with prefix-parity resets', lambda: core(
                'guarded_resets.py', 'guarded_resets_2_4_small.json',
                'parity_reset_core.json', '--phases', '2', '--cap', '4')),
        ]
    for name, operation in operations:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
