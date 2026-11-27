"""Replay retained construction inputs, exact failures and word-path obstruction.

Run: uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/main.py
Full and --quick have identical coverage, normally under a minute. Python
integers/fractions check the four sampled models, totality completion,
seven literal calibration paths, four control cycles, the 191-source
packet, and scope counterexamples. An exact rational path certificate is
replayed with Z3 used only for linear coefficient extraction. No optimizer
runs and no timeout outcome is promoted to a theorem. Writes nothing.
"""
import ast
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser
from util.elementary import elementary_tests, run_tests, shadow_tests

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').exists())
OWNER = HERE.parent.parent
QUOTIENTS = ROOT / 'wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence'
sys.path.insert(0, str(QUOTIENTS / 'util'))
from quotients import digits, require, value


def read(name):
    return json.loads((HERE / 'assets' / name).read_text())


def T(n):
    return (3*n+1)//2 if n % 2 else n//2


def score(parameters, n, complete=False):
    if n == 1:
        return (0,) * len(parameters)
    result = tuple(value(p, n) for p in parameters)
    if complete:
        return tuple(5*len(digits(n)) if x < 0 else x for x in result)
    return result


def literal_packet():
    packet = read('literal_packet_sources.json')
    require(packet == sorted(set(packet)) and len(packet) == 191, 'Entire distinct source packet')
    require(max(packet) == 10115979434, 'Packet endpoint scope')
    require(all(type(n) is int and n > 1 and n % 3 for n in packet), 'Literal unit sources')
    sources = set(read('packet_extra_sources.json'))
    fixture = json.loads((OWNER / 'ternary_evidence/assets/block_witnesses.json').read_text())
    require(len(fixture['calibrations']) == 7, 'All seven retained paths')
    for row in fixture['calibrations']:
        n = row['n']
        for letter in row['word']:
            require(n > 1 and n % 2 == (letter == 'O'), 'Literal parity and halt guard')
            if n % 3:
                sources.add(n)
            n = T(n)
        require(n == row['end'], 'Actual calibration endpoint')
    for k in (2, 3, 4, 6):
        for j in range(k):
            n, end = 9**j*8**(k-j)-10, 9**(j+1)*8**(k-j-1)-10
            for letter in 'EOO':
                require(n > 1 and n % 2 == (letter == 'O'), 'Q parity and halt guard')
                if n % 3:
                    sources.add(n)
                n = T(n)
            require(n == end, 'Q endpoint on the same integer')
    require(sorted(sources) == packet, 'Every required path source and no unaccounted source')


def model_failures():
    models, packet = read('models.json'), read('literal_packet_sources.json')
    require([m['name'] for m in models] == ['bounded', 'sparse', 'dense', 'policy'], 'Four specified models')
    expected = {'bounded': (25, 43, (8, 7), (8, 7)),
                'sparse': (33, 41, (5, 3), (5, 4)),
                'dense': (41, 55, (115, 115), (115, 117)),
                'policy': (41, 80, (96, 24), (116, 76))}
    for model in models:
        name, parameters, sources = model['name'], model['parameters'], model['sources']
        size, first, x, y = expected[name]
        require(len(sources) == size and model['first_failure'] == first, 'Exact finite sample scope')
        for n in sources:
            require(n > 1 and n % 3, 'Unit sample input')
            a, b = score(parameters, n), score(parameters, T(n))
            require(min(a+b) >= 0 and a > b, 'Sampled strict natural edge')
        for n in range(2, first):
            if n % 3:
                a, b = score(parameters, n), score(parameters, T(n))
                require(min(a+b) >= 0 and a > b, 'Every earlier unit edge')
        require(score(parameters, first) == x and score(parameters, T(first)) == y and x <= y,
                'Exact first failed edge')
        if name in ('sparse', 'dense', 'policy'):
            failed = sum(min(score(parameters, n)+score(parameters, T(n))) < 0 or
                         score(parameters, n) <= score(parameters, T(n)) for n in packet)
            require(failed == {'sparse': 75, 'dense': 65, 'policy': 68}[name], 'Full packet failure count')
    sparse = models[1]['parameters']
    require(score(sparse, 448)[1] < 0 and digits(448) == [1, 2, 1, 1, 2, 1], 'Empty support witness')
    require(score(sparse, 58, True) == (20, 6), 'Total completion at its first hole')
    require(all(x < 0 or x <= 2 for seed, matrices, out in sparse
                for row in seed + [out] + [row for matrix in matrices for row in matrix] for x in row),
            'The bounded-cost completion hypothesis')
    for n in range(2, 10001):
        old, new = score(sparse, n), score(sparse, n, True)
        require(min(new) >= 0 and all(a < 0 or a == b for a, b in zip(old, new)),
                'Completion preserves every finite value in the calibration')
    require(models[2]['parameters'] == json.loads((QUOTIENTS / 'assets/dense_model.json').read_text()),
            'Dense presentation belongs to the retained candidate')


def scopes():
    elementary = elementary_tests()
    require(elementary['binary_tail_correction']['actual_tails'] == [3071, 4373], 'Exact tail correction')
    shadow = shadow_tests()
    require(shadow['max']['failures_through_10000'] == 4775, 'Maximum-shadow edge failure count')
    require(shadow['lex']['failures_through_10000'] == 3750, 'Lex-shadow edge failure count')
    require(len(shadow['exchange']) == 18 and len(shadow['controls']) == 4, 'Every exchange/control test')
    run = run_tests()
    require(run['first_strict_failures']['max2'][:2] == [4, 2], 'Run-maximum failed edge')
    require(run['first_nonterminal_weak_failures']['complement_max2'][:2] == [7, 11],
            'Nonterminal complement increase')


def path_certificate():
    script = OWNER / 'search_inputs/evidence/util/sequential_search.py'
    args = [sys.executable, '-O', str(script), '--machine', str(QUOTIENTS / 'assets/behavioural_0.json'),
            '--machine', str(QUOTIENTS / 'assets/behavioural_1.json'), '--certificate', 'greedy',
            '--weight', '-1', '--replay-report', str(HERE / 'assets/behavioural_path_certificate.json')]
    result = subprocess.run(args, text=True, capture_output=True, timeout=45, check=False)
    require(result.returncode == 0, f'Path replay failed: {result.stderr}')
    graph, verdict = map(ast.literal_eval, result.stdout.strip().splitlines()[-2:])
    require(graph == dict(word_states=50, product_states=276, edges=989), 'Entire comparison graph')
    require(verdict['verified'] and verdict['verdict'] == 'no_finite_lex_tuple_for_fixed_machine',
            'Exact fixed-structure obstruction')
    require(verdict['stages'] == 2 and verdict['residual_edges'] == 988 and
            verdict['literal_residual_edge'] == [4, 2], 'Residual actual edge')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in [('literal 191-source packet', literal_packet),
                             ('finite candidates and their exact failures', model_failures),
                             ('scope counterexamples and literal controls', scopes),
                             ('complete fixed-machine path obstruction', path_certificate)]:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, OSError, SyntaxError,
                subprocess.TimeoutExpired) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
