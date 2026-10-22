# evidence: full
"""Check two literal qualifying windows and the residue-cover construction.

The default reconstructs L799's normalized cofactors from its literal signs,
checks a retained 16-dimensional congruence basis, and proves the full lifted
height bound. It also freshly replays the r=613 interleaved input and checks
its exact image content and unwrapped-character cover obstruction.

Exact integers, rational numbers and prime fields; one python-flint thread.
No private input, cached success, network or discovery algorithm is used.
The retained basis is checked by congruences and determinant, not LLL quality.
All files are read only. Expected full runtime: about half an hour.
The small stage runs in a sequential subprocess so its native allocations
are released before reconstructing the large chart. The parent reports
that stage's exit as one check; the stage also prints its own checks.
--quick checks both literal qualifications and the entire r=613 result, but
omits the r=12288 integer reconstruction and therefore its height assertion.

From the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L801_residue_cover_height_separation/evidence/main.py
"""

from __future__ import annotations

import importlib.util
import itertools
import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
THEORY = HERE.parents[1]
WIKI = HERE.parents[3]
OLD = THEORY / 'L799_minor_content_height_separation/evidence'
SM = WIKI / (
    'research/spine_potential/g2_prime_top_density_kill_l528/'
    'leads/sum_modulus_selection'
)


def require(condition: bool, message: str) -> None:
    """Retain every obligation under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_module(path: Path, name: str) -> ModuleType:
    """Load one explicitly declared public evidence dependency."""
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ArithmeticError(f'unavailable dependency: {path.name}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def certify_basis(rows: list[list[int]], residues: list[int], d: int) -> None:
    """The unit anchor makes determinant d the exact full-index test."""
    m = len(residues)
    require(d > 0 and m > 0, 'positive congruence domain')
    require(len(rows) == m and all(len(row) == m for row in rows), 'square basis')
    require(math.gcd(residues[0], d) == 1, 'unit anchor')
    require(abs(int(fmpz_mat(rows).det())) == d, 'complete anchor lattice index')
    require(
        all(
            sum(fmpz(x) * y for x, y in zip(row, residues, strict=True)) % d == 0
            for row in rows
        ),
        'all anchor congruences',
    )


def controls() -> None:
    """Check image content, nontrivial clearing and exact rounding directly."""
    arithmetic = load_module(OLD / 'util/arithmetic.py', 'block_boundary_control')
    left = [(i % 17 - 8) * 10**30 for i in range(1027)]
    right = [1 if i % 3 else -1 for i in range(1538)]
    direct = fmpz_poly(left) * fmpz_poly(right)
    window = arithmetic.convolution_window(left, right, 511, 1701, block=512)
    require(
        all(window[i] == direct[i] for i in range(511, 1702)),
        'smaller-block convolution and boundary control',
    )
    rows = [[14, 0, 2, 6, 4], [0, 6, 2, 4, 0]]
    a = fmpz_mat(rows)
    pivot = fmpz_mat([[14, 0], [0, 6]])
    minors = [
        int(fmpz_mat([[row[i], row[j]] for row in rows]).det())
        for i, j in itertools.combinations(range(5), 2)
    ]
    g, maximum = math.gcd(*minors), max(map(abs, minors))
    require(g == 4 and int(pivot.det()) == 84, 'small image content')
    residues, d = [1, 3], 7
    basis = [[-3, 1], [1, 2]]
    certify_basis(basis, residues, d)
    norms = [max(map(abs, row)) for row in basis]
    radius = Fraction(sum(norms), 2)
    representatives = []
    for residue in range(d):
        # (residue,0) = alpha_0*(-3,1)+alpha_1*(1,2).
        coefficients = [Fraction(-2 * residue, 7), Fraction(residue, 7)]
        rounded = [math.floor(value + Fraction(1, 2)) for value in coefficients]
        y = [
            residue - sum(rounded[i] * basis[i][0] for i in range(2)),
            -sum(rounded[i] * basis[i][1] for i in range(2)),
        ]
        require((y[0] + 3 * y[1] - residue) % d == 0, 'rounded residue identity')
        require(max(map(abs, y)) <= radius, 'rounded cover radius')
        representatives.append(y)
    free_family = [[*row, 0] for row in basis]
    y = representatives[2]
    free_family.append([-y[0], -y[1], 1])
    require(fmpz_mat(free_family).rank() == 3, 'complete free projection')
    for gamma in [1, 2, 4]:
        kappa = 84 // (gamma * d)
        lifted = []
        for free in free_family:
            combination = [sum(free[j] * row[j + 2] for j in range(3)) for row in rows]
            numerator = [-kappa * combination[0], -kappa * combination[1]]
            require(
                numerator[0] % 14 == 0 and numerator[1] % 6 == 0,
                'image-relative integral clearing',
            )
            q = [numerator[0] // 14, numerator[1] // 6, *(kappa * x for x in free)]
            require(
                a * fmpz_mat([[x] for x in q]) == fmpz_mat(2, 1),
                'direct original kernel identity',
            )
            weight = sum(map(abs, free))
            require(
                max(map(abs, q[:2])) * gamma * d <= weight * maximum,
                'content-improved pivot height',
            )
            lifted.append(q)
        require(fmpz_mat(lifted).rank() == 3, 'direct full rational span')
    # Omitting the order-three character kernel would give a noninteger lift.
    require((-3 * 2 + 4) % 6 != 0, 'nontrivial clearing is necessary')
    damaged = [row[:] for row in basis]
    damaged[0][0] += 2 * d  # Congruences survive, but the full-index claim does not.
    try:
        certify_basis(damaged, residues, d)
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError('wrong-index congruence family was accepted')
    # A direct finite check distinguishes group coverage from generation.
    covered = {(x - 2 * y) % 101 for x in range(-5, 6) for y in range(-5, 6)}
    require(
        50 not in covered and math.gcd(1, 2, 101) == 1,
        'generation does not imply bounded residue coverage',
    )
    # Original-coordinate completion works with an unsaturated anchor span.
    anchor = [[0, 1, -9, 3, 0], [-3, -5, 3, 6, 0]]
    z = [0, 0, 4, -2, 1]
    target = [Fraction(-2, 7), 0, 0, 0, 1]
    alpha = [Fraction(-10, 21), Fraction(-2, 21)]
    require(
        all(
            Fraction(z[j]) - target[j] == sum(alpha[i] * anchor[i][j] for i in range(2))
            for j in range(5)
        ),
        'exact anchor completion coordinates',
    )
    rounded = [math.floor(value + Fraction(1, 2)) for value in alpha]
    completed = [
        z[j] - sum(rounded[i] * anchor[i][j] for i in range(2)) for j in range(5)
    ]
    family = [*anchor, completed]
    anchor_content = math.gcd(
        *(
            int(fmpz_mat([[row[i], row[j]] for row in rows]).det())
            for i, j in itertools.combinations(range(4), 2)
        )
    )
    require(anchor_content == g, 'anchor columns generate the whole image')
    require(
        all(
            a * fmpz_mat([[value] for value in row]) == fmpz_mat(2, 1) for row in family
        ),
        'all completed original kernel identities',
    )
    require(fmpz_mat(family).rank() == 3, 'completed original rational span')
    require(max(map(abs, completed)) <= 1 + Fraction(9 + 6, 2), 'completion height')
    require(
        abs(int(fmpz_mat([row[2:4] for row in anchor]).det())) == 63 and 84 // g == 21,
        'anchor span is not an integral lattice basis',
    )
    require(
        all(value % 2 == 0 for value in [2, 4]) and 1 % 2 != 0,
        'image generation is a separate integral obligation',
    )


def concentrated(checker: Checker) -> dict[str, int]:
    """Certify the actual r=613 image quotient and its entire free character."""
    owner = SM / 'restricted_minima/evidence'
    record: dict[str, Any] = json.loads((owner / 'assets/interleaved.json').read_text())
    original = load_module(owner / 'main.py', 'retained_interleaved_check')
    original.verify(record, checker)
    quotient = record['quotient']
    r, e, coordinate = 613, 614, 298
    generator = quotient['R']
    remainder_row = quotient['remainder_row']
    require(quotient['remainder_row_index'] == coordinate, 'quotient coordinate')
    d = abs(generator[coordinate])
    free = [coordinate, *range(e, 2 * r + 1)]
    residues = [remainder_row[j] for j in free]
    weight = sum(map(abs, residues))
    require(
        residues[0] == 1 and set(residues) == {-1, 0, 1} and weight == 7,
        'complete unwrapped character values',
    )
    require(d.bit_length() == 708, 'stated quotient modulus')
    require(
        (2 * weight) ** 2 * 2**r < (d - 1) ** 2,
        'every anchor selection fails the stipulated cover radius',
    )
    require(d - 1 > 2 * weight * 2**703, 'every anchor cover radius exceeds 2^703')
    require(d > weight * 2**704, 'every full congruence span has a long direction')
    a = record['a']
    pivot_columns = [j for j in range(e) if j != coordinate]
    determinant = int(
        fmpz_mat(
            [[a[2 * r + 1 + i - j] for j in pivot_columns] for i in range(r)]
        ).det()
    )
    require(determinant % generator[coordinate] == 0, 'primitive cofactor scale')
    content = abs(determinant // generator[coordinate])
    require(content.bit_length() == 1300, 'all-minor content binary length')
    require(content % 2 ** (r - 1) == 0, 'forced sign content divides exact content')
    require(
        (content // 2 ** (r - 1)).bit_length() == 688,
        'content remaining after parity normalization',
    )
    require(
        max(map(abs, generator)) < 2**708 and 9 * r > 2 * 708,
        'asymmetric monic-quotient full span meets c=9/2',
    )
    height = max(map(abs, generator))
    # Omit a coordinate where R is largest. Every inverse pivot entry is
    # b_i - b_j*R_i/R_j for an integral remainder column b, so rho<=22.
    require(
        quotient['max_remainder_row_norm'] == 11 and height >= 44,
        'original-coordinate anchor completion height at most height(R)',
    )
    checker.check('whole image content and natural cyclic quotient', True)
    checker.check('all anchor choices fail the small-cover premise', True)
    checker.check('primitive quotient replacement supplies the last direction', True)
    checker.check(
        'one-anchor image generation and original-coordinate completion', True
    )
    return {
        'r': r,
        'modulus_bits': d.bit_length(),
        'content_bits': content.bit_length(),
        'normalized_content_bits': (content // 2 ** (r - 1)).bit_length(),
        'unwrapped_weight': weight,
    }


def dispersed(checker: Checker, quick: bool) -> dict[str, int] | None:
    """Reconstruct the large chart from literal signs before using its cover."""
    arithmetic = load_module(OLD / 'util/arithmetic.py', 'retained_cofactor_arithmetic')
    r = 12288
    raw = (OLD / 'assets/signs.txt').read_text().strip()
    require(
        len(raw) == 3 * r + 1 and set(raw) == {'+', '-'}, 'large literal sign domain'
    )
    signs = [1 if symbol == '+' else -1 for symbol in raw]
    eligible = arithmetic.qualification(signs, r)
    require(
        eligible['complexities'] == [12287, 12288]
        and eligible['window_ranks'] == [r, r + 1]
        and eligible['jump_index'] == 24574,
        'same-level actual jump and ranks',
    )
    require(
        eligible['scan']
        == {
            'max_length': 28,
            'maximal_runs': 339752633,
            'maximum': {'R': 10, 'bound': 11494, 'i': 3, 'k': 23, 'sigma': -1},
        },
        'complete large signed agreement scan',
    )
    checker.check(
        'large literal actual jump, both ranks and complete signed scan', True
    )
    if quick:
        print('REDUCED COVERAGE: the r=12288 integer chart and height are not checked.')
        return None
    covector = arithmetic.reconstruct_covector(signs, r)
    product = arithmetic.convolution_window(
        list(reversed(covector)), signs, r, 3 * r, block=512, progress=True
    )
    require(
        all(product[j] == 0 for j in range(r, 2 * r - 1)),
        'whole cofactor order interval',
    )
    require(
        sum(covector) % 2 == 0 and product[2 * r - 1] % 2 == 0,
        'integral parity-normalized character',
    )
    delta = int(product[2 * r - 1]) // 2
    d = abs(delta)
    require(d.bit_length() == 64271, 'exact large pivot scale')
    require(math.gcd(sum(covector) // 2, *covector[1:]) == 1, 'primitive character')
    del covector
    require(
        all(product[3 * r - j] % 2 == 0 for j in range(r + 1)),
        'all free images integral',
    )
    images = [int(product[3 * r - j]) // 2 for j in range(r + 1)]
    del product
    require(math.gcd(images[0], d) == 1, 'unit free-column image')
    checker.check('reconstructed whole chart and exact common content', True)
    witness = json.loads((HERE / 'assets/cover_basis.json').read_text())
    require(
        witness['r'] == r and witness['columns'] == list(range(16)),
        'literal anchor basis domain',
    )
    basis = witness['basis']
    require(
        all(type(value) is int for row in basis for value in row), 'integer basis input'
    )
    inverse = fmpz(pow(images[0], -1, d))
    residues = [int(fmpz(value) * inverse % d) for value in images[:16]]
    certify_basis(basis, residues, d)
    norms = [max(map(abs, row)) for row in basis]
    t, twice_radius = max(norms), sum(norms)
    require(
        t < 2**4018 and twice_radius < 2**4021,
        'stated complete fundamental-domain bound',
    )
    require(
        t * t <= 2**r and twice_radius * twice_radius <= 2 ** (r + 2),
        'predetermined cover radius 2^(r/2)',
    )
    radius_ceiling = (twice_radius + 1) // 2
    u = max(t, 1, radius_ceiling)
    s = max(16 * t, 1 + 16 * radius_ceiling)
    require(s < 2**4024 and u < 2**4020, 'whole free-family bounds')
    require(r < 2**14 and d >= 2**64270, 'integer Hadamard simplification')
    require(
        s * s * r**r < d * d * 2 ** (2 * (13483 + r - 1)), 'lifted height below 2^13483'
    )
    require(u < 2**13483 and 9 * r > 2 * 13483, 'full span within fixed c=9/2')
    # The two separately stipulated scalar conditions also hold.
    require(r**r <= d * d * 2 ** (8 * r - 2), 'D_A/d at most 2^(3r)')
    # All selected anchor relations lift without a clearing factor. Unit
    # column 0 generates the cyclic pivot quotient, hence the full image.
    # If C=r^(r/2)/(2^(r-1)d), then C>=1 by Hadamard and |det B|=d.
    # Anchor heights are <=C times their free 1-norms; L802 completes them.
    weights = [sum(map(abs, row)) for row in basis]
    completion_weight = max(max(weights), 1 + (sum(weights) + 1) // 2)
    require(
        completion_weight**2 * r**r < d * d * 2 ** (2 * (13485 + r - 1)),
        'original-coordinate anchor completion below 2^13485',
    )
    require(9 * r > 2 * 13485, 'anchor completion also meets fixed c=9/2')
    checker.check('exact full anchor lattice, not only independent short vectors', True)
    checker.check(
        'all free directions lift integrally and span the entire kernel', True
    )
    checker.check('complete original-coordinate height below 2^13483', True)
    checker.check(
        'sixteen-anchor image generation and original-coordinate completion', True
    )
    return {
        'r': r,
        'anchors': 16,
        'modulus_bits': d.bit_length(),
        'basis_height_bits': t.bit_length(),
        'twice_radius_bits': twice_radius.bit_length(),
        'free_sum_bits': s.bit_length(),
        'height_exponent': 13483,
        'anchor_completion_exponent': 13485,
        'completion_weight_bits': completion_weight.bit_length(),
    }


def main() -> int:
    """Run all applicable obligations and propagate every failure."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--small-only',
        action='store_true',
        help='internal sequential stage: controls and r=613',
    )
    args = parser.parse_args()
    checker = Checker()
    # The exact integer witness is below 1300 decimal digits per entry.
    # No change to Python's ordinary parsing limit is required.
    try:
        if args.small_only:
            controls()
            checker.check(
                'small content, clearing, cover and wrong-index controls', True
            )
            print(json.dumps(concentrated(checker), sort_keys=True), flush=True)
            return checker.finish()
        command = [sys.executable]
        if not __debug__:
            command.append('-O')
        command.extend([str(Path(__file__).resolve()), '--small-only'])
        # Fixed arguments invoke only this entry point with this interpreter.
        stage = subprocess.run(command, check=False)  # noqa: S603
        require(stage.returncode == 0, 'isolated small-stage exit')
        checker.check('complete isolated small controls and r=613 certificate', True)
        result = dispersed(checker, args.quick)
        if result is not None:
            print(json.dumps(result, sort_keys=True), flush=True)
    except (ArithmeticError, ValueError, OSError, KeyError, TypeError) as error:
        checker.check('complete residue-cover certificate', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
