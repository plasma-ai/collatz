"""Replay timed affine Grams, source exceptions and complete signed repairs.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3721_timed_affine_source_grams/evidence/main.py

Allow three minutes, one thread and 4 GiB. Default and --quick have the
same finite coverage. Integer and rational arithmetic; no output files.
Uses the checked Bareiss solver from L3717. Finite tests do not prove the
general three-sum lemma or a cofinal H1 estimate; the prose supplies the lemma.
"""

from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from checks import checker, require
from source_tests import formal_test, lemma_w, orbit, source_cases
from affine_lift import evaluate, lifted, mul, norm
from center_profiles import work as centers
from coupled_returns import work as joined
from cumulative_source import work as transport
from source_profile import case as scalar
from timed_slopes import test


def compare(actual, expected, name):
    if isinstance(expected, dict):
        for key, value in expected.items():
            require(key in actual, f'{name}: required field {key}')
            compare(actual[key], value, f'{name}/{key}')
    elif isinstance(expected, list):
        require(len(actual) == len(expected), f'{name}: exact list length')
        for i, (a, b) in enumerate(zip(actual, expected)):
            compare(a, b, f'{name}/{i}')
    elif isinstance(expected, str) and isinstance(actual, (int, Q)):
        require(actual == Q(expected), f'{name}: exact rational witness')
    else:
        require(actual == expected, f'{name}: exact witness')


def pinned_source():
    xs = orbit(9, 11)
    labels = lifted(xs)
    A, B = (labels[8][j] - labels[0][j] for j in range(2))
    AA, BB = (labels[10][j] - labels[2][j] for j in range(2))
    require((A - AA, B - BB) == (-13, 117), 'source-9 affine equation')
    F = {(t, *label): Q(1) for t, label in enumerate(labels)}
    h = {(0, 0, 0): Q(1), (8, A, B): Q(-1, 6)}
    require(norm(h) + norm(mul(h, F)) == 12, 'complete independent-label energy')
    H, FF = evaluate(h, 9), evaluate(F, 9)
    require(norm(H) == Q(37, 36), 'complete multiplier norm')
    require(norm(mul(H, FF)) == Q(383, 36), 'complete product norm')
    require(max(k[0] for k in mul(H, FF)) == 18, 'full terminal time')
    changed = orbit(1033, 11)
    require(lifted(changed) == labels, 'same word and affine labels at source 1033')
    require(
        norm(evaluate(h, 1033)) + norm(evaluate(mul(h, F), 1033)) == 12,
        'source-specific gain disappears on the separate control',
    )


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(100000)
    pinned_source()
    require(len(source_cases()) == 6, 'six fixed-source core and collision cases')
    require(lemma_w()['cases'] == 896, 'local divisibility test domain')
    require(
        len(formal_test()['finite_realizers']) == 4,
        'four separately labelled finite realizers',
    )
    for alphabet, length, expected in [
        ((1, 3), 13, 8192),
        ((1, 5), 13, 8192),
        ((1, 3, 5, 7, 9), 6, 15625),
    ]:
        count = 0
        for branches in product(alphabet, repeat=length):
            test(branches)
            count += 1
        require(count == expected, 'full timed slope test domain')
    print('Timed slope and pinned-source checks passed.', flush=True)
    data = json.loads((HERE / 'assets/cases.json').read_text())
    require(
        [len(data[k]) for k in ['scalar', 'centers', 'joined']] == [8, 8, 5],
        'full retained source domain',
    )
    for kind, work in [('scalar', scalar), ('centers', centers), ('joined', joined)]:
        for row in data[kind]:
            actual = work(row['n'], row['N'], row['a'], row['c'])
            compare(actual, row, kind)
            if kind == 'centers' and row['n'] == 9:
                require(
                    Q(9159, 1000) < actual['full_gradient']['energy'] < Q(229, 25),
                    'source-9 complete-gradient witness interval',
                )
            print(f'{kind}: source {row["n"]}, cut {row["N"]} passed.', flush=True)
    for n, N in [(9, 11), (123, 12), (65535, 23), (27, 60)]:
        result = transport(n, N)
        gains = [row['cumulative_source_gain'] for row in result['rows']]
        if n in [9, 27]:
            require(gains[0] > 0 > gains[-1], 'same-source cumulative sign reversal')
        elif n == 65535:
            require(
                all(x == 0 for x in gains),
                'deep-run reference and actual center equality',
            )
        else:
            require(
                gains[-1] > 0 and any(x < 0 for x in gains),
                'source-123 signed cumulative repair',
            )
    for a, c, n, p in [(3, -1, 5, 3), (3, -1, 17, 11), (5, 1, 13, 7)]:
        xs = orbit(n, 3 * p, a, c)
        require(xs[:p] == xs[p : 2 * p] == xs[2 * p :], 'actual positive control cycle')
        h = {(0, 0): 1, (p, 0): -1}
        F = {(t, x): 1 for t, x in enumerate(xs)}
        require(
            norm(h) + norm(mul(h, F)) == 2 + 2 * p, 'complete periodic control energy'
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
