"""Exact positive spanning of dyadic ternary pattern deviations for k<=6.

From the repository root run:
  uv run --no-sync python wiki/theory/models_computation/L9885_dyadic_pattern_deviations/evidence/main.py
All arithmetic is integral, and matrix ranks use python-flint over Q.
Both modes check every k=1,...,6, all 2*3^(k-1) exponent residues starting
at 11, both cosets, and explicit cyclic counts for exponents 3,...,9.
Typical runtime is under ten seconds. The calculation proves a finite
span statement, not a rank-function or convergence theorem.
"""

from __future__ import annotations

import json

import flint

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Keep exact obligations active under Python optimization."""
    if not condition:
        raise ArithmeticError(message)


def counts(width: int, exponent: int, coset: tuple[int, int]) -> list[int]:
    """Count exact dyadic remainders in every ternary block interval."""
    modulus, radix = 2**exponent, 3**width
    result = []
    for block in range(radix):
        low = (block * modulus + radix - 1) // radix
        high = ((block + 1) * modulus + radix - 1) // radix - 1
        result.append(
            sum((high - residue) // 8 - (low - 1 - residue) // 8 for residue in coset)
        )
    require(sum(result) == 2 ** (exponent - 2), 'full period mass')
    vertices = 3 ** (width - 1)
    require(
        all(
            sum(result[3 * q + d] for d in range(3))
            == sum(result[d * vertices + q] for d in range(3))
            for q in range(vertices)
        ),
        'balanced cyclic block flow',
    )
    return result


def explicit_counts(width: int, exponent: int, numerator: int) -> list[int]:
    """Independent direct enumeration of the cyclic ternary word."""
    remainder = numerator
    modulus = 2**exponent
    digits = []
    while True:
        digit, remainder = divmod(3 * remainder, modulus)
        digits.append(digit)
        if remainder == numerator:
            break
        require(len(digits) < modulus, 'finite period bound')
    result = [0] * 3**width
    for i in range(len(digits)):
        block = 0
        for j in range(width):
            block = 3 * block + digits[(i + j) % len(digits)]
        result[block] += 1
    return result


def width_certificate(width: int) -> dict[str, int]:
    """Full rational rank and a strictly positive dependence of all rows."""
    dimension = 2 * 3 ** (width - 1)
    rows = []
    for exponent in range(11, 11 + dimension):
        for coset in ((1, 3), (5, 7)):
            rows.append(
                [
                    3**width * value - 2 ** (exponent - 2)
                    for value in counts(width, exponent, coset)
                ]
            )
    require(
        all(sum(column) == 0 for column in zip(*rows)),
        'sum of all deviation rows is zero with positive coefficients one',
    )
    rank = flint.fmpz_mat(rows[::2]).rank()
    require(rank == dimension, 'first coset spans the full zero-total flow space')
    for exponent in range(3, 10):
        for coset in ((1, 3), (5, 7)):
            require(
                counts(width, exponent, coset)
                == explicit_counts(width, exponent, coset[0]),
                'interval formula agrees with literal period',
            )
    return {
        'width': width,
        'rows': len(rows),
        'rank': rank,
        'flow_dimension': dimension,
    }


def main() -> int:
    """Check every declared width and exponent."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for width in range(1, 7):
        try:
            print(json.dumps(width_certificate(width), sort_keys=True))
            checker.check(f'width {width}: exact positive span', True)
        except (ArithmeticError, ValueError) as error:
            checker.check(f'width {width}: exact positive span', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
