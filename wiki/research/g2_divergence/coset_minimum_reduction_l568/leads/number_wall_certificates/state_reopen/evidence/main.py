"""Exact retained witnesses for the reopened local-coding route.

Run from repository root with uv run --no-sync python <this path>.
Both modes retain both signs at the prescribed columns, compression
failures, unit cores, four physical covers and two compatible long-run
examples. Full checks edge widths1..3 (997 minors); quick widths1..2
(74 minors). Integer arithmetic only, stdlib plus tools, no files written.
The source_windows leg then checks the source-sensitive window and actual
parent-continuation interfaces, including a large arithmetic certificate
in full mode. These controls supply no fixed-orbit event inventory.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from itertools import combinations
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser


HERE = Path(__file__).resolve().parent
WIKI = next(parent for parent in HERE.parents if parent.name == 'wiki')


def load(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, WIKI / relative)
    if spec is None or spec.loader is None:
        raise RuntimeError('missing declared claim helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STRIP = load(
    'route_strip',
    'theory/g2_divergence/L789_reciprocal_carry_strip/evidence/util/strip.py',
)
WALL = load(
    'route_wall',
    'theory/g2_divergence/L790_unit_skip_wall_identity/evidence/util/wall.py',
)
HALO = load(
    'route_halo',
    'theory/g2_divergence/L796_periodized_halo_wall_code/evidence/util/periodic.py',
)
require = STRIP.require


def covering(witnesses: list[list[int]], length: int, columns: range) -> set[int]:
    covered = set()
    for m, k, _ in witnesses:
        covered.update(n for n in columns if k + m + 1 <= n <= k - m + length)
    return covered


def inversion_count(order: list[int]) -> int:
    return sum(x > y for i, x in enumerate(order) for y in order[i + 1 :])


def unit_core(word: list[int], witness: dict) -> None:
    a = WALL.toeplitz(word, witness['row'], witness['column'])
    rows, columns = witness['rows'], witness['columns']
    rr = [i for i in range(len(a)) if i not in rows]
    cc = [j for j in range(len(a)) if j not in columns]
    p = WALL.determinant([[a[i][j] for j in columns] for i in rows])
    k = [
        [
            WALL.determinant([[a[i][j] for j in columns + [v]] for i in rows + [u]])
            for v in cc
        ]
        for u in rr
    ]
    sign = (-1) ** (inversion_count(rows + rr) + inversion_count(columns + cc))
    target = WALL.determinant(a)
    require(
        (p, k, sign, target)
        == (
            witness['determinant'],
            witness['border_minors'],
            witness['sign'],
            witness['target_determinant'],
        ),
        'retained unit core changed',
    )
    require(
        p % 2 == 1 and sign * WALL.determinant(k) == target * p ** (len(rr) - 1),
        'integer bordered-minor identity',
    )
    for q in (1, 2, 8, 16):
        modulus = 1 << q
        value = sign * WALL.determinant(k) * pow(p, 1 - len(rr), modulus) % modulus
        require(value == target % modulus, 'unit-core finite-ring formula')


def edge_holes(maximum: int) -> int:
    count = 0
    for width in range(1, maximum + 1):
        n, shift = 4 * width, 2 * width
        a = [[int((j - i) % n == shift) for j in range(n)] for i in range(n)]
        require(WALL.determinant(a) == 1, 'cyclic target not a unit')
        edge = list(range(width)) + list(range(n - width, n))
        require(
            set(edge).isdisjoint({(i + shift) % n for i in edge}), 'edge bands overlap'
        )
        for size in range(1, len(edge) + 1):
            for removed_rows in combinations(edge, size):
                rows = [i for i in range(n) if i not in removed_rows]
                for removed_columns in combinations(edge, size):
                    columns = [j for j in range(n) if j not in removed_columns]
                    require(
                        WALL.determinant([[a[i][j] for j in columns] for i in rows])
                        == 0,
                        'edge-hole counterfamily has an unexpected unit core',
                    )
                    count += 1
    return count


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    try:
        data = json.loads((HERE / 'assets/witnesses.json').read_text())
        domain = data['domain']
        p, q = domain['source_modulus'], domain['modulus']
        require(
            domain['source_shift'] == 19, 'prescribed source-column alignment changed'
        )
        columns = range(*domain['inverse_columns'])
        physical = range(*domain['physical_doubling_columns'])
        require(
            set(physical) == {-n for n in columns}, 'physical sign/address mismatch'
        )
        generated = []
        # This entire prescribed test precedes any larger scan or negative control.
        for case in data['cases']:
            source = STRIP.rational_digits(case['original_source'], p, 147)[19:]
            correction = STRIP.correction_bits((8, 5), (19, 12), case['sign'], 128)
            word, carries = STRIP.add_streams(source, correction)
            states = [[correction[n], carries[n]] for n in (64, 76)]
            require(
                states == case['states_at_64_76'] and states[0] != states[1],
                'first split',
            )
            require(
                source == STRIP.rational_digits(case['transported_source'], p, 128),
                'shift +19',
            )
            require(
                word == STRIP.rational_digits(case['target'], q, 128),
                'independent digits',
            )
            generated.append((case, word, correction, carries))
            checks.check(f'prescribed collision state, sign {case["sign"]:+d}', True)
        for case, word, correction, carries in generated:
            current = [[correction[n], carries[n]] for n in (17, 29)]
            successors = [[correction[n], carries[n]] for n in (18, 30)]
            require(
                current == case['projection_at_17_29'] and current[0] == current[1],
                'projection input',
            )
            require(
                successors == case['successors_at_18_30']
                and successors[0] != successors[1],
                'projection did not fail as retained',
            )
            require(17 % 12 == 29 % 12, 'source phases changed')
            unit_core(word, case['unit_core'])
            direct = WALL.DirectWall(word)
            require(
                [direct.at(8, n) for n in (64, 76)] == case['row8_at_64_76'],
                'row-eight control',
            )
            states = []
            state = case['target']
            for n in range(max(columns) + 1):
                if n in columns:
                    states.append((state, n))
                state = (state + q * (state % 2)) // 2
            require(list(min(states)) == case['minimum'], 'exact finite minimum')
            for cover in case['covers']:
                length, witnesses = cover['length'], cover['witnesses']
                row_zero_witnesses = []
                for m, k, value in witnesses:
                    residue, _ = HALO.wall_residue(word[k - m : k + m + 1], 8)
                    require(
                        residue == value % 256 and residue != 0,
                        'empty-state halo certificate failed',
                    )
                    require(
                        direct.at(m, k) == value and value % 256 != 0,
                        'nonzero wall witness',
                    )
                    h = next(j for j in range(k - m, k + m + 1) if word[j])
                    require(
                        h + 1 <= k + m + 1 and h + length >= k - m + length,
                        'row-zero support does not dominate determinant coverage',
                    )
                    row_zero_witnesses.append([0, h, 1])
                require(
                    covering(witnesses, length, columns) == set(columns),
                    'physical cover incomplete',
                )
                require(
                    covering(row_zero_witnesses, length, columns) == set(columns),
                    'extracted row-zero cover incomplete',
                )
                floor = (q + (1 << length) - 1) // (1 << length)
                require(
                    floor == cover['floor'] and min(states)[0] >= floor,
                    'dyadic cover floor',
                )
                require(
                    covering(witnesses[:-1], length, columns) != set(columns),
                    'missing-witness mutation',
                )
                relocated = [[m, k + 1705, value] for m, k, value in witnesses]
                require(
                    covering(relocated, length, columns) != set(columns),
                    'period relocation accepted',
                )
            checks.check(
                f'compression failure, unit core and both physical covers, sign {case["sign"]:+d}',
                True,
            )
        maximum = 2 if args.quick else 3
        count = edge_holes(maximum)
        checks.check(
            'fixed-edge unit-core counterfamily', count == (74 if args.quick else 997)
        )
        for witness in data['long_zero_runs']:
            s, r, a, k, run = (witness[key] for key in ('s', 'r', 'a', 'k', 'zero_run'))
            require(
                r == 4 * s + 1 and k == 2**r and 5 * a == 8 * k - 1 and run == r + 2,
                'family coordinates',
            )
            target_modulus = 2**a - 3**k
            require(
                target_modulus > 0 and target_modulus % 13 == 12, 'family conductor'
            )
            b = (target_modulus + 1) // 13
            require((b & -b).bit_length() - 1 == run, 'exact family valuation')
            correction = STRIP.correction_bits((8, 5), (a, k), -1, run + 2)
            out, _ = STRIP.add_streams(
                STRIP.rational_digits(1, 13, run + 2), correction
            )
            require(
                out == STRIP.rational_digits(b, target_modulus, run + 2),
                'family strip output',
            )
            require(out[:run] == [0] * run and out[run] == 1, 'family zero-run length')
        checks.check('compatible unimodular pairs with zero runs 7 and 11', True)
        checks.check(
            'even nonzero certificate missed by parity',
            WALL.DirectWall(generated[1][1]).at(2, 86) == 2,
        )
        print(
            {
                'edge_widths': [1, maximum],
                'edge_minors': count,
                'inverse_window': list(domain['inverse_columns']),
                'physical_window': list(domain['physical_doubling_columns']),
                'floors': [448, 56],
                'long_runs': [7, 11],
            }
        )
        command = [sys.executable, str(HERE / 'source_windows' / 'main.py')]
        if args.quick:
            command.append('--quick')
        sys.stdout.flush()
        result = subprocess.run(command, check=False)
        checks.check(
            'source-sensitive windows and actual parent continuations',
            result.returncode == 0,
        )
    except (ValueError, ArithmeticError, TypeError, KeyError, OSError) as error:
        checks.check('complete retained route instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
