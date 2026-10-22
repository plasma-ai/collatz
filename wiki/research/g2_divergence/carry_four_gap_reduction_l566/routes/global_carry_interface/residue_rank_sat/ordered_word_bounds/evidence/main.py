"""Exact ordered max-plus simulation replay and boundary controls.

Run from the repository root with uv run --no-sync python <this path>.
The retained depth-one certificate covers every positive guarded step;
finite arithmetic controls use inputs below 2048. Ordinary matrix controls
check five exact carry-loop pairs, a shear coefficient grid and literal
positive rank increases, including a mixed-mode failure. Full and quick
scopes are identical. Retained sparse candidates are replayed against
their finite samples and exact positive counterexamples; no solver
infeasibility report is consumed.
Standard library, tools and retained local helpers only. No solver, files
written or depth-two certificate; expected runtime a few seconds.
"""

from __future__ import annotations

import copy
import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

HELPER = Path(__file__).resolve().parents[2] / 'evidence/util'
sys.path.insert(0, str(HELPER))
from transducer import bits, graph, start  # noqa: E402
from util.ordinary import checks as ordinary_checks  # noqa: E402

Weight = Fraction | None
Matrix = list[list[Weight]]


def add(a: Weight, b: Weight) -> Weight:
    """Add path weights, with None representing an absent path."""
    return None if a is None or b is None else a + b


def maximum(values: list[Weight]) -> Weight:
    """Take a maximum in the extended max-plus order."""
    finite = [x for x in values if x is not None]
    return max(finite) if finite else None


def multiply(left: Matrix, right: Matrix) -> Matrix:
    """Multiply rectangular max-plus matrices exactly."""
    if not left or not right or any(len(row) != len(right) for row in left):
        raise ValueError('matrix product shape')
    width = len(right[0])
    if any(len(row) != width for row in right):
        raise ValueError('ragged matrix')
    return [
        [
            maximum([add(row[k], right[k][j]) for k in range(len(right))])
            for j in range(width)
        ]
        for row in left
    ]


def dominates(left: Matrix, right: Matrix) -> bool:
    """Check the componentwise extended-real comparison."""
    return len(left) == len(right) and all(
        len(a) == len(b)
        and all(
            y is None or (x is not None and x >= y) for x, y in zip(a, b, strict=True)
        )
        for a, b in zip(left, right, strict=True)
    )


def read_matrix(raw: list, rows: int, columns: int) -> Matrix:
    """Read a rational matrix with a checked shape and explicit support."""
    if len(raw) != rows or any(len(row) != columns for row in raw):
        raise ValueError('coefficient dimensions')
    return [[None if x is None else Fraction(x) for x in row] for row in raw]


class WordBound:
    """A rational weighted automaton on canonical LSB-first words."""

    def __init__(self, data: dict) -> None:
        """Validate the dimensions and read all exact digit coefficients."""
        self.bound, self.memory, self.dimension, self.prefix = (
            data[key] for key in ('bound', 'memory', 'dimension', 'prefix_length')
        )
        if any(
            type(x) is not int or x < 1
            for x in (self.bound, self.memory, self.dimension)
        ):
            raise ValueError('positive integer parameters required')
        if type(self.prefix) is not int or self.prefix < max(
            self.memory, self.bound + 1
        ):
            raise ValueError('insufficient fixed prefix')
        self.modulus = 1 << self.memory
        d = self.dimension
        expected = {f'{q}:{bit}' for q in range(self.modulus) for bit in range(2)}
        if set(data['matrices']) != expected:
            raise ValueError('digit matrix coverage')
        self.matrices = {
            (q, bit): read_matrix(data['matrices'][f'{q}:{bit}'], d, d)
            for q in range(self.modulus)
            for bit in range(2)
        }
        self.initial = read_matrix(data['initial'], 2, d)
        self.terminal = read_matrix(data['terminal'], self.modulus, d)

    def prefix_value(self, word: tuple[int, ...]) -> tuple[int, Matrix]:
        """Evaluate a nonempty read prefix without its terminal column."""
        q = word[0]
        vector = [self.initial[q]]
        for bit in word[1:]:
            vector = multiply(vector, self.matrices[q, bit])
            q = (2 * q + bit) % self.modulus
        return q, vector

    def tail(self, q: int, flush: tuple[int, ...]) -> Matrix:
        """Evaluate a complete carry flush followed by the terminal column."""
        d = self.dimension
        product = [
            [Fraction(0) if i == j else None for j in range(d)] for i in range(d)
        ]
        for bit in flush:
            product = multiply(product, self.matrices[q, bit])
            q = (2 * q + bit) % self.modulus
        return multiply(product, [[value] for value in self.terminal[q]])

    def rank(self, n: int) -> Fraction:
        """Evaluate one whole canonical positive word."""
        q, vector = self.prefix_value(bits(n))
        value = multiply(vector, self.tail(q, ()))[0][0]
        if value is None:
            raise ValueError('rank has no finite path')
        return value


def comparisons(bound: int, memory: int, prefix: int) -> list[tuple]:
    """Enumerate every even case and allowed odd-prefix carry graph."""
    modulus = 1 << memory
    result = []
    for bit in range(2):
        states = tuple(range(modulus))
        edges = tuple(
            (q, b, b, (2 * q + b) % modulus) for q in states for b in range(2)
        )
        ends = {q: (q, q, ()) for q in states if q % 2}
        result.append((f'e{bit}', bit, states, edges, (0, bit), (bit,), ends))
    guard = (1 << (bound + 1)) - 1
    for residue in range(1, 1 << prefix, 2):
        if residue & guard == guard:
            continue
        root, states, edges = graph(residue, memory, prefix)
        incoming, outgoing, _ = start(residue, memory, prefix)
        ends = {
            state: (state[0], state[1], bits(state[2]))
            for state in states
            if state[0] % 2
        }
        result.append((f'o{residue}', root, states, edges, incoming, outgoing, ends))
    return result


def certificate_errors(data: dict) -> list[str]:
    """Check complete simulation coverage, inequalities and coercivity."""
    try:
        model = WordBound(data)
        if (
            any(row[0] != 1 for row in model.initial)
            or any(row[0] != 0 for row in model.terminal)
            or any(matrix[0][0] != 1 for matrix in model.matrices.values())
        ):
            return ['missing binary-length path']
        cases = comparisons(model.bound, model.memory, model.prefix)
        if set(data['relations']) != {case[0] for case in cases}:
            return ['comparison graph coverage']
        errors = []
        for name, root, states, edges, incoming, outgoing, ends in cases:
            raw = data['relations'][name]
            if set(raw) != {str(state) for state in states}:
                return [f'{name}: relation state coverage']
            relation = {
                state: read_matrix(raw[str(state)], model.dimension, model.dimension)
                for state in states
            }
            _, vi = model.prefix_value(incoming)
            _, vo = model.prefix_value(outgoing)
            if not dominates(multiply(vi, relation[root]), vo):
                errors.append(f'{name}: initial comparison')
            for state, bit, output, after in edges:
                qi, qo = (state, state) if isinstance(state, int) else state[:2]
                left = multiply(model.matrices[qi, bit], relation[after])
                right = multiply(relation[state], model.matrices[qo, output])
                if not dominates(left, right):
                    errors.append(f'{name}: edge {state},{bit}')
            for state, (qi, qo, flush) in ends.items():
                left = [[value] for value in model.terminal[qi]]
                right = multiply(relation[state], model.tail(qo, flush))
                if not dominates(left, right):
                    errors.append(f'{name}: terminal {state}')
        guard = (1 << (model.bound + 1)) - 1
        for n in range(3, 1 << (model.prefix - 1), 2):
            if n & guard != guard and model.rank(n) < model.rank((3 * n + 1) // 2):
                errors.append(f'short odd input {n}')
        return errors
    except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
        return [f'malformed certificate: {error}']


def sparse_checks(checks: Checker) -> None:
    """Replay exact sparse models, their sample fits and actual failures."""
    calibration = WordBound(
        {
            'bound': 1,
            'memory': 1,
            'dimension': 3,
            'prefix_length': 3,
            'matrices': {
                f'{q}:{bit}': [
                    [1 if (i <= j if bit == 0 else i >= j) else None for j in range(3)]
                    for i in range(3)
                ]
                for q in (0, 1)
                for bit in (0, 1)
            },
            'initial': [[1, 1, 1], [1, 2, 2]],
            'terminal': [[0, 0, 0], [0, 0, 0]],
        }
    )
    checks.check(
        'opposite-triangular depth-one calibration retains length plus parity',
        all(calibration.rank(n) == n.bit_length() + n % 2 for n in range(1, 2048))
        and all(
            calibration.rank(n)
            >= calibration.rank((3 * n + 1) // 2 if n % 2 else n // 2)
            for n in range(2, 2048)
            if n % 4 != 3
        ),
    )
    data = json.loads(
        (
            Path(__file__).resolve().parent / 'assets/sparse_word_counterexamples.json'
        ).read_text()
    )
    coverage = [
        tuple(
            group[key]
            for key in (
                'family',
                'dimension',
                'sample_limit',
                'count',
                'maximum_counterexample_bits',
            )
        )
        for group in data['groups']
    ]
    checks.check(
        'all five sparse sequences retain their stated domains and 36 models',
        coverage
        == [
            ('unit', 3, 32, 12, 8),
            ('zero_ceiling', 3, 32, 20, 12),
            ('two_slopes', 2, 32, 1, 7),
            ('two_slopes', 3, 32, 2, 23),
            ('two_slopes_even', 3, 64, 1, 7),
        ],
    )
    for group in data['groups']:
        samples = {n for n in range(2, group['sample_limit']) if n % 8 != 7}
        consistent = True
        for candidate in group['candidates']:
            model = WordBound(candidate['model'])
            dimension = group['dimension']
            consistent &= (
                model.bound,
                model.memory,
                model.dimension,
                model.prefix,
            ) == (2, 1, dimension, 3)
            consistent &= all(
                x is not None for row in model.initial + model.terminal for x in row
            )
            for (_q, bit), matrix in model.matrices.items():
                consistent &= all(
                    (matrix[i][j] is not None) == (i <= j if bit == 0 else i >= j)
                    for i in range(dimension)
                    for j in range(dimension)
                )
                if group['family'] == 'unit':
                    consistent &= all(matrix[i][i] == 1 for i in range(dimension))
                elif group['family'] == 'zero_ceiling':
                    consistent &= all(
                        matrix[i][i]
                        == (Fraction(4, 3) if bit and i == dimension - 1 else 1)
                        for i in range(dimension)
                    )
                else:
                    endpoint = dimension - 1 if bit else 0
                    consistent &= all(
                        matrix[i][i] == 1 for i in range(dimension) if i != endpoint
                    )
                    lower = (
                        Fraction(1)
                        if group['family'] == 'two_slopes_even' and not bit
                        else Fraction(17, 16)
                    )
                    consistent &= matrix[endpoint][endpoint] >= lower
                    if dimension == 2:
                        consistent &= matrix[endpoint][endpoint] == Fraction(4, 3)
                    consistent &= (
                        matrix[endpoint][endpoint]
                        == model.matrices[0, bit][endpoint][endpoint]
                    )
            if group['family'] in ('unit', 'zero_ceiling'):
                consistent &= all(row[0] == 1 for row in model.initial)
                consistent &= all(row[0] == 0 for row in model.terminal)
            else:
                consistent &= all(x >= 1 for row in model.initial for x in row)
                consistent &= all(x == 0 for row in model.terminal for x in row)
            if group['family'] == 'two_slopes_even':
                consistent &= all(
                    dominates(
                        multiply([model.initial[0]], model.matrices[0, bit]),
                        [model.initial[bit]],
                    )
                    for bit in (0, 1)
                )
            consistent &= all(
                model.rank(n) >= model.rank((3 * n + 1) // 2 if n % 2 else n // 2)
                for n in samples
            )
            n = candidate['counterexample']
            consistent &= n >= 2 and n % 8 != 7 and n not in samples
            consistent &= n.bit_length() <= group['maximum_counterexample_bits']
            consistent &= model.rank(n) < model.rank(
                (3 * n + 1) // 2 if n % 2 else n // 2
            )
            samples.add(n)
        checks.check(
            f'{group["name"]}: every retained sample fit fails on its exact new positive input',
            consistent and len(group['candidates']) == group['count'],
        )


def main() -> int:
    """Replay the depth-one certificate and finite negative controls."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads(
        (Path(__file__).resolve().parent / 'assets/depth_one.json').read_text()
    )
    errors = certificate_errors(data)
    checks.check(
        'stated B=K=1, d=S=2 calibration and all simulation inequalities',
        tuple(data[key] for key in ('bound', 'memory', 'dimension', 'prefix_length'))
        == (1, 1, 2, 2)
        and not errors,
        '; '.join(errors),
    )
    model = WordBound(data)
    formula = guarded = True
    for n in range(1, 2048):
        formula &= model.rank(n) == n.bit_length() + n % 2
        if n >= 2 and n % 4 != 3:
            y = (3 * n + 1) // 2 if n % 2 else n // 2
            guarded &= model.rank(n) >= model.rank(y)
    checks.check(
        'calibration equals binary length plus parity on the finite grid', formula
    )
    checks.check('literal guarded steps on the finite grid', guarded)
    checks.check(
        'depth-two increase 3 to 5 is not hidden', model.rank(3) < model.rank(5)
    )
    changed = copy.deepcopy(data)
    changed['relations']['e0']['0'][0][0] = '100'
    checks.check('incorrect relation is rejected', bool(certificate_errors(changed)))
    changed = copy.deepcopy(data)
    del changed['relations']['o1']['(1, 0, 2)']
    checks.check(
        'missing canonical endpoint is rejected', bool(certificate_errors(changed))
    )
    changed = copy.deepcopy(data)
    changed['matrices']['1:1'][0][0] = '0'
    checks.check('damaged length path is rejected', bool(certificate_errors(changed)))
    ordinary_checks(checks)
    failed = json.loads(
        (
            Path(__file__).resolve().parent / 'assets/dense_word_counterexamples.json'
        ).read_text()
    )
    samples = {n for n in range(2, failed['initial_sample_limit']) if n % 8 != 7}
    sequence = []
    consistent = True
    for candidate in failed['candidates']:
        bound = WordBound(candidate['model'])
        n = candidate['counterexample']
        consistent &= (bound.bound, bound.memory, bound.dimension, bound.prefix) == (
            2,
            1,
            2,
            3,
        )
        consistent &= all(row[0] == 1 for row in bound.initial)
        consistent &= all(row[0] == 0 for row in bound.terminal)
        consistent &= all(
            matrix[0][0] == 1 and all(x is not None for row in matrix for x in row)
            for matrix in bound.matrices.values()
        )
        consistent &= all(
            bound.rank(x) >= bound.rank((3 * x + 1) // 2 if x % 2 else x // 2)
            for x in samples
        )
        consistent &= n >= 2 and n % 8 != 7 and n not in samples
        consistent &= bound.rank(n) < bound.rank((3 * n + 1) // 2 if n % 2 else n // 2)
        samples.add(n)
        sequence.append(n)
    checks.check(
        'six dense rational sample fits each fail on a new actual guarded word',
        failed['initial_sample_limit'] == 64
        and sequence == [121, 921, 65, 89, 99, 129]
        and consistent,
    )
    sparse_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
