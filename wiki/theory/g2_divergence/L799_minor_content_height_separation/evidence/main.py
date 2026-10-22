# evidence: full
"""Exact finite common-content and integral-span separation at r=12288.

From the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L799_minor_content_height_separation/evidence/main.py

The default run reads the literal signs, certifies the actual F_5
difference-complexity jump and both window ranks with polynomial
module-basis identities, scans every signed interval, reconstructs the
normalized integer cofactor row by exact modular arithmetic and CRT,
and checks every two-variable congruence basis and the c=9/2 lift bound.
The claimed integer kernel identities follow from these checked data
by L784, not from unverified rational-to-integral rounding.

Expected runtime: about 25 minutes, one python-flint thread, below 2 GiB.
No external data, network, private certificate or cached verdict is read.
No output file is written. --quick checks small independent dense controls
and the entire literal eligibility certificate, but omits the large
integer reconstruction and therefore does not verify the height claims.
This is one finite input, not an asymptotic or optimal-height theorem.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

from flint import fmpz_mat, fmpz_poly, nmod_mat
from util.arithmetic import (
    cofactor_mod,
    congruence_span,
    convolution_window,
    hankel_det_mod,
    hankel_rank_certificate,
    qualification,
    reconstruct_covector,
    require,
    signed_scan,
)

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parent
LEVEL = 12288


def direct_signed_scan(signs: list[int], r: int) -> tuple[int | None, int]:
    """Enumerate maximal signed runs directly for the small controls."""
    best = None
    count = 0
    for lag in range(1, 3 * r):
        position = 1
        while position + lag <= 3 * r:
            sigma = signs[position] * signs[position + lag]
            start = position
            position += 1
            while (
                position + lag <= 3 * r
                and signs[position] * signs[position + lag] == sigma
            ):
                position += 1
            length = position - start
            score = 1750 * length - 231 * (start + lag)
            best = score if best is None else max(best, score)
            count += 1
    return best, count


def controls() -> None:
    """Different arithmetic and direct enumeration check the finite algorithms."""
    rng = random.Random(443)
    for block in [1, 3, 8]:
        left = [rng.randrange(-(10**20), 10**20) for _ in range(19)]
        right = [rng.choice([-1, 1]) for _ in range(31)]
        product = fmpz_poly(left) * fmpz_poly(right)
        for lower, upper in [(0, 48), (7, 30), (18, 18)]:
            window = convolution_window(left, right, lower, upper, block=block)
            require(
                all(window[i] == product[i] for i in range(lower, upper + 1)),
                'bounded convolution exact window control',
            )
    for n in range(2, 15):
        for prime in [5, 23, 2305843009213693951]:
            for _ in range(12):
                values = [rng.randrange(min(prime, 9)) for _ in range(2 * n - 1)]
                rows = [[values[i + j] for j in range(n)] for i in range(n)]
                determinant = int(fmpz_mat(rows).det()) % prime
                require(
                    hankel_det_mod(values, n, prime) == determinant,
                    'structured versus dense determinant',
                )
                if determinant:
                    require(
                        hankel_rank_certificate(values, n, prime) == n,
                        'module-basis versus dense rank',
                    )
                else:
                    try:
                        hankel_rank_certificate(values, n, prime)
                    except ArithmeticError:
                        pass
                    else:
                        raise ArithmeticError('singular Hankel accepted')
    for r in range(3, 17):
        for _ in range(8):
            signs = [rng.choice([-1, 1]) for _ in range(3 * r + 1)]
            scan = signed_scan(signs, r)
            direct_score, direct_count = direct_signed_scan(signs, r)
            require(scan['maximum']['bound'] == direct_score, 'signed score control')
            require(scan['maximal_runs'] == direct_count, 'signed coverage control')
            cofactor = cofactor_mod(signs, r, 2305843009213693951)
            if cofactor is None:
                continue
            hankel = [[signs[1 + i + j] for j in range(r)] for i in range(r - 1)]
            exact = []
            for column in range(r):
                minor = fmpz_mat(
                    [[row[j] for j in range(r) if j != column] for row in hankel]
                )
                exact.append(
                    (-1) ** (r - 1 - column) * int(minor.det()) // 2 ** (r - 2)
                )
            require(
                cofactor == [v % 2305843009213693951 for v in exact],
                'all normalized cofactor controls',
            )
            product = fmpz_poly(list(reversed(exact))) * fmpz_poly(signs)
            require(
                all(product[j] == 0 for j in range(r, 2 * r - 1)),
                'integer covector controls',
            )
            corrupt = exact[:]
            corrupt[0] += 1
            damaged = fmpz_poly(list(reversed(corrupt))) * fmpz_poly(signs)
            require(
                any(damaged[j] != 0 for j in range(r, 2 * r - 1)),
                'corrupt covector rejected',
            )

    # Direct recurrence-system ranks check the rank-extraction argument.
    for r in range(3, 11):
        for _ in range(20):
            values = [rng.randrange(5) for _ in range(2 * r - 1)]
            if not (
                hankel_det_mod(values[: 2 * r - 3], r - 1, 5)
                and hankel_det_mod(values, r, 5)
            ):
                continue
            for size, length, expected in [
                (2 * r - 2, r - 1, [r - 1, r - 1]),
                (2 * r - 2, r - 2, [r - 2, r - 1]),
                (2 * r - 1, r, [r - 1, r - 1]),
                (2 * r - 1, r - 1, [r - 1, r]),
            ]:
                rows = [
                    [values[j - k] for k in range(1, length + 1)]
                    for j in range(length, size)
                ]
                augmented = [
                    [*row, -values[j] % 5]
                    for row, j in zip(rows, range(length, size), strict=True)
                ]
                require(
                    [nmod_mat(rows, 5).rank(), nmod_mat(augmented, 5).rank()]
                    == expected,
                    'recurrence rank extraction',
                )

    # A nontrivial finite kernel in L784 must be cleared by h, not ignored.
    # Here the pivot cokernel is Z/7 + Z/3 and the character is (1,0).
    rows = [[7, 0, 1, 3, 2], [0, 3, 1, 2, 0]]
    pivot = [[row[0], row[1]] for row in rows]
    determinant = int(fmpz_mat(pivot).det())
    clearing = 3
    modulus = 7
    maximum_minor = max(
        abs(int(fmpz_mat([[row[i], row[j]] for row in rows]).det()))
        for i in range(5)
        for j in range(i + 1, 5)
    )
    minors_content = math.gcd(
        *(
            int(fmpz_mat([[row[i], row[j]] for row in rows]).det())
            for i in range(5)
            for j in range(i + 1, 5)
        )
    )
    require(clearing % minors_content == 0, 'finite-kernel content control')
    for column in [3, 4]:
        slope = rows[0][column] % modulus
        pairs = fmpz_mat([[modulus, 0], [-slope, 1]]).lll()
        for index in range(2):
            x, y = (int(pairs[index, j]) for j in range(2))
            free = [0, 0, clearing * x, 0, 0]
            free[column] = clearing * y
            combination = [x * row[2] + y * row[column] for row in rows]
            for coordinate in range(2):
                replaced = [
                    [
                        combination[i] if j == coordinate else pivot[i][j]
                        for j in range(2)
                    ]
                    for i in range(2)
                ]
                numerator = -clearing * int(fmpz_mat(replaced).det())
                require(numerator % determinant == 0, 'actual lift integrality')
                free[coordinate] = numerator // determinant
                require(
                    abs(free[coordinate]) * modulus
                    <= (abs(x) + abs(y)) * maximum_minor,
                    'actual Cramer lift height',
                )
            require(
                all(
                    sum(a * b for a, b in zip(row, free, strict=True)) == 0
                    for row in rows
                ),
                'actual lifted kernel identities',
            )


def main() -> int:
    """Check the literal input and all mathematical obligations."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        controls()
        checker.check(
            'independent small determinant, rank, scan and mutation controls', True
        )
        raw = (ROOT / 'assets/signs.txt').read_text().strip()
        require(
            len(raw) == 3 * LEVEL + 1 and set(raw) == {'+', '-'}, 'literal sign input'
        )
        signs = [1 if symbol == '+' else -1 for symbol in raw]
        eligible = qualification(signs, LEVEL)
        require(
            eligible['scan']
            == {
                'max_length': 28,
                'maximal_runs': 339752633,
                'maximum': {'R': 10, 'bound': 11494, 'i': 3, 'k': 23, 'sigma': -1},
            },
            'stated complete-scan values',
        )
        checker.check('actual difference jump and direct full/untrapped ranks', True)
        checker.check('complete signed-agreement inequality', True)
        print(json.dumps(eligible, sort_keys=True), flush=True)
        if args.quick:
            print('REDUCED COVERAGE: no integer cofactor or height claim checked.')
            return checker.finish()
        covector = reconstruct_covector(signs, LEVEL)
        checker.check(
            'all normalized cofactors reconstructed inside a rigorous CRT bound', True
        )
        result = congruence_span(signs, covector, LEVEL)
        require(
            result['character_content'] == 1
            and result['anchor_column'] == 0
            and result['quotient_bits'] == 64271
            and result['maximum_pair_bits'] <= 32142
            and result['maximum_pair_sum_bits'] <= 32143,
            'stated exact content and compact height certificate',
        )
        checker.check(
            'every exact integral-lifting congruence and full-span projection', True
        )
        checker.check('common-content lower bound above 2^(5r)', True)
        checker.check('entire lifted family has height at most 2^((9/2)r)', True)
        print(json.dumps(result, sort_keys=True), flush=True)
    except (ArithmeticError, ValueError, OSError) as error:
        checker.check('complete certificate execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
