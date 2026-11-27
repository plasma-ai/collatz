"""Replay complete carry-cycle and signed source-transport evidence.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3720_affine_carry_cycle_corrections/evidence/main.py

Allow three minutes, one thread and 4 GiB. The default and --quick run
the full declared finite domain. Nothing is written. Checks use exact
arithmetic and remain active under -O. No cofinal estimate is asserted.
"""

from collections import Counter
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from arithmetic import checker, mul, norm, orbit, require
from cycles import abstract_cycle, actual, gram_min, repeated
from mixed_windows import work
from prefixes import indefiniteness, run
from relations import find


def compare(actual_value, expected, location):
    """Check every retained field; diagnostic timing and decimals are absent."""
    if isinstance(expected, dict):
        for key, value in expected.items():
            require(key in actual_value, f'{location}: retained field {key}')
            compare(actual_value[key], value, f'{location}/{key}')
    elif isinstance(expected, list):
        require(len(actual_value) == len(expected), f'{location}: full list length')
        for i, (actual_item, expected_item) in enumerate(zip(actual_value, expected)):
            compare(actual_item, expected_item, f'{location}/{i}')
    else:
        require(actual_value == expected, f'{location}: exact retained value')


def algebra_checks():
    for a, R in [(3, 8), (5, 12)]:
        found = []
        for A in range(-(R // 2), R // 2 + 1):
            for B in range(-(R // a), R // a + 1):
                if A == B == 0:
                    continue
                p = [
                    -a * B,
                    (2 * a + 2) * B - a * A,
                    -(a + 4) * B + (2 * a + 2) * A,
                    2 * B - (a + 4) * A,
                    2 * A,
                ]
                require(
                    sum(p) == sum(j * c for j, c in enumerate(p)) == 0,
                    'balanced cardinality and time',
                )
                require(
                    sum(c * Q(a, 2) ** j for j, c in enumerate(p)) == 0,
                    'balanced spatial exponent',
                )
                order = sum(max(c, 0) for c in p)
                if order <= R:
                    found.append((A, B, order))
        require(found == [(-1, -1, R), (1, 1, R)], 'complete minimum-order enumeration')
    for length in [8, 12]:
        for z in [Q(1, 3), Q(1, 10)]:
            lam, D = z + 1 / z, 1 / z - z
            G = [
                [
                    lam if i == j else int((i - j) % length in [1, length - 1])
                    for j in range(length)
                ]
                for i in range(length)
            ]
            E, _ = gram_min(G)
            require(
                E == D * (1 - z**length) / (1 + z**length),
                'exact cycle inverse formula',
            )
            arm = Q(0)
            for _ in range(length // 2):
                arm = 1 / (lam - arm)
            saving = (
                2
                * D
                * (1 + z * z)
                * z**length
                / ((1 + z**length) * (1 - z ** (length + 2)))
            )
            require(lam - 2 * arm - E == saving > 0, 'paid cycle-versus-arms gain')
    residues = Counter(x % 4096 for x in orbit(65535, 23))
    require(
        sorted(residues.values()) == [1] * 18 + [5], 'complete residue floor witness'
    )
    for a, c, n, p in [(3, -1, 5, 3), (3, -1, 17, 11), (5, 1, 13, 7), (5, 1, 17, 7)]:
        xs = orbit(n, 3 * p, a, c)
        require(xs[:p] == xs[p : 2 * p] == xs[2 * p :], 'actual positive cycle')
        h = {(0, 0): 1, (p, 0): -1}
        F = {(t, x): 1 for t, x in enumerate(xs)}
        require(
            norm(h) + norm(mul(h, F)) == 2 + 2 * p,
            'periodic control with both complete norms',
        )


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(100000)
    print('Full finite domain; --quick has identical coverage.', flush=True)
    algebra_checks()
    cycle_data = json.loads((HERE / 'assets/cycles.json').read_text())
    require(
        [len(cycle_data[k]) for k in ['abstract', 'actual', 'repeated']] == [8, 7, 3],
        'cycle replay domain',
    )
    for row in cycle_data['abstract']:
        compare(abstract_cycle(row['lambda'], row['size']), row, 'abstract cycle')
    for row in cycle_data['actual']:
        compare(
            actual(int(row['n']), row['N'], row['a'], row['c']), row, 'actual cycle'
        )
    for row in cycle_data['repeated']:
        levels = 3 if row['a'] == 5 else 4
        require(len(row['rows']) == levels, 'bounded repeated-correction coverage')
        compare(
            repeated(int(row['n']), row['N'], row['a'], row['c'], levels),
            row,
            'repeated complete factors',
        )
    print('Cycle Grams and complete repeated factors replayed.', flush=True)
    mixed = json.loads((HERE / 'assets/mixed_windows.json').read_text())
    require(len(mixed) == 4, 'four joined-window repairs')
    for row in mixed:
        compare(work(int(row['n']), row['N'], row['a'], row['c']), row, 'mixed windows')
    relations = json.loads((HERE / 'assets/relations.json').read_text())
    require(len(relations) == 7, 'seven bounded relation searches')
    for row in relations:
        compare(
            find(row['a'], row['length'], row['tested_through']),
            row,
            'balanced relations',
        )
    print('All-window full gradients and balanced relations replayed.', flush=True)
    prefixes = json.loads((HERE / 'assets/prefixes.json').read_text())
    compare(indefiniteness(), prefixes['indefinite'], 'indefinite source update')
    require(len(prefixes['prefixes']) == 5, 'five complete prefix-transport cases')
    for row in prefixes['prefixes']:
        compare(
            run(int(row['n']), row['N'], row['a'], row['c']), row, 'prefix transport'
        )
        print(
            f'Replayed every cut at n={row["n"]}, N={row["N"]}, a={row["a"]}, c={row["c"]}.',
            flush=True,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
