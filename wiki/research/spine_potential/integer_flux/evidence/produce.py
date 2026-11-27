"""Optional floating diagnostic for capped 3-adic residue potentials.

Run from the repository root:
    uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/produce.py

This is not part of main.py and is not a certificate. NumPy floating-point
values do not certify roundoff, an uncapped potential, or an infinite sum.
The default reproduces capped levels 1 through 12 with 52 fixed-point
iterations per level. --levels may select a smaller diagnostic run.
Results go to standard output; no file is read or written.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as Q

import numpy as np

from tools import Checker, evidence_parser


class DiagnosticFailure(RuntimeError):
    """A bounded diagnostic or its exact preliminary check failed."""


def require(checker: Checker, name: str, ok: bool) -> None:
    """Keep diagnostic failures active under optimized Python."""
    if not checker.check(name, ok):
        raise DiagnosticFailure(name)


def run(checker: Checker, levels: int) -> dict:
    """Reproduce the finite capped-residue experiment, without certification."""
    require(checker, 'diagnostic level range 1..12', 1 <= levels <= 12)
    af, bf, cf = Q(9, 25), Q(63, 100), Q(59, 20)
    require(checker, 'exact even growth factor', af**2 * 8 > 1)
    require(
        checker,
        'exact odd growth factor outside 1..100',
        (bf * cf) ** 2 > Q(301, 200) ** 3,
    )
    maximum_time = 0
    for start in range(1, 101):
        value, count = start, 0
        while value != 1:
            value = value // 2 if value % 2 == 0 else (3 * value + 1) // 2
            count += 1
            require(checker, 'diagnostic preliminary orbit cap', count < 10000)
        maximum_time = max(maximum_time, count)

    a, b, c = 0.36, 0.63, 2.95
    previous = np.array([100.0])
    records = []
    samples = (1, 2, 3, 5, 7, 27, 31, 41, 97, 871, 6171)
    for level in range(1, levels + 1):
        modulus = 3**level
        indices = np.arange(modulus, dtype=np.int64)
        kernel = np.ones(modulus)
        for index in range(1, level + 1):
            kernel[(indices + 1) % (3**index) == 0] = c**index
        forcing = kernel + 63.0
        gate = indices % 3 == 2
        forcing[gate] = (
            kernel[gate]
            + b * c * previous[((2 * indices[gate] - 1) // 3) % (modulus // 3)]
        )
        twice = (2 * indices) % modulus
        current = np.zeros(modulus)
        for _ in range(52):
            current = forcing + a * current[twice]
        require(
            checker,
            'diagnostic values remain finite',
            bool(np.all(np.isfinite(current))),
        )
        tail = a**52 * float(np.max(forcing)) / (1 - a)
        normalized = current[1:] / indices[1:] ** 1.5
        winner = int(np.argmax(normalized)) + 1
        haar_expected = 100 * (
            1 + (c - 1) / 3 * sum((c / 3) ** index for index in range(level))
        )
        require(
            checker,
            'floating Haar-mean diagnostic',
            abs(float(np.mean(current)) - haar_expected) < 1e-8 * haar_expected,
        )
        require(
            checker,
            'floating multiple-of-three diagnostic',
            float(np.max(np.abs(current[indices % 3 == 0] - 100))) < 1e-8,
        )
        if level > 1:
            require(
                checker,
                'floating level-monotonicity diagnostic',
                float(np.min(current - previous[indices % (modulus // 3)])) > -1e-8,
            )
        records.append(
            {
                'J': level,
                'modulus': modulus,
                'samples': {
                    str(target): float(current[target % modulus]) for target in samples
                },
                'max_normalized_in_residue_interval': {
                    'n': winner,
                    'value': float(normalized[winner - 1]),
                },
                'mean': float(np.mean(current)),
                'haar_mean_formula_evaluated_in_float': haar_expected,
                'iteration_tail_without_roundoff': tail,
            }
        )
        previous = current
    return {
        'scope': 'finite capped valuations; floating diagnostics only',
        'all_starts_through_100_reach_1': True,
        'max_steps': maximum_time,
        'levels': records,
    }


def main() -> int:
    """Run only the optional diagnostic and return a failing exit on errors."""
    parser = evidence_parser(__doc__ or '', quick=False)
    parser.add_argument(
        '--levels', type=int, default=12, help='capped levels 1..12; default 12'
    )
    args = parser.parse_args()
    checker = Checker(quiet=True)
    print(
        'FLOATING DIAGNOSTIC ONLY; no roundoff or infinite-limit certificate.',
        flush=True,
    )
    try:
        result = run(checker, args.levels)
    except DiagnosticFailure as error:
        print(f'FAILED: {error}', file=sys.stderr)
        return checker.finish()
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
