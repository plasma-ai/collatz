"""Check prefix-lift failure and two-boundary closure on actual signed jumps.

The full deterministic run checks the literal r=570 qualification and its
inconsistent rational recurrence chart, small exact boundary completions,
and the literal r=12287 qualification with an entire integral projection
family and two independent boundary values. Arithmetic is integral or in
prime fields; there is no numerical rank decision. Expected runtime is
about five seconds. No universal occurrence or all-witness lower bound is new.

Public dependencies: the primitive_order_basis literal asset and elementary
helper; L803's literal asset and literal_checks/first_failure functions;
L799's elementary rank, qualification and complete signed-scan helper;
tools.Checker/evidence_parser and the pinned python-flint package.
No cached success, private witness or full primitive quotient is read.

Run from the repository root with uv run --no-sync python <this file>.
The optional --quick mode omits the large literal projection test and says so.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
import math
import random
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
WIKI = next(parent for parent in HERE.parents if parent.name == 'wiki')
SUM = HERE.parent.parent
PG = SUM / 'primitive_order_basis/evidence'
L803 = WIKI / 'theory/g2_divergence/L803_actual_jump_height_separation/evidence'
L799 = WIKI / 'theory/g2_divergence/L799_minor_content_height_separation/evidence'


def require(condition: bool, message: str) -> None:
    """Keep every mathematical obligation active under Python optimization."""
    if not condition:
        raise ArithmeticError(message)


def load(path: Path, name: str) -> ModuleType:
    """Load only the named, public implementation dependency."""
    spec = importlib.util.spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None, 'public helper exists')
    if spec is None or spec.loader is None:
        raise ArithmeticError('unavailable public helper')
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def coefficients(poly: fmpz_poly, size: int) -> list[int]:
    """Pad an integer polynomial in the original coefficient coordinates."""
    return [int(poly[j]) for j in range(size)]


def boundary(q: list[int], a: list[int], r: int) -> tuple[int, int]:
    """Return exactly the two boundary forms of the mathematical proof."""
    return q[2 * r], sum(q[k] * a[2 * r - k] for k in range(2 * r))


def determinant(u: tuple[int, int], v: tuple[int, int]) -> int:
    """Return a signed two-column determinant over the integers."""
    return u[0] * v[1] - u[1] * v[0]


def boundary_relations(qs: list[list[int]], a: list[int], r: int) -> list[list[int]]:
    """The two-coordinate or three-coordinate circuit basis in the proof."""
    images = [boundary(q, a, r) for q in qs]
    first = next((i for i, value in enumerate(images) if value != (0, 0)), None)
    if first is None:
        return [q[:] for q in qs]
    second = next(
        (i for i, value in enumerate(images) if determinant(images[first], value)), None
    )
    result = []
    if second is None:
        row = 0 if images[first][0] else 1
        for j in range(len(qs)):
            if j != first:
                result.append(
                    [
                        images[first][row] * qs[j][k] - images[j][row] * qs[first][k]
                        for k in range(2 * r + 1)
                    ]
                )
        return result
    pivot = determinant(images[first], images[second])
    for j in range(len(qs)):
        if j not in (first, second):
            left = determinant(images[j], images[second])
            right = determinant(images[first], images[j])
            result.append(
                [
                    pivot * qs[j][k] - left * qs[first][k] - right * qs[second][k]
                    for k in range(2 * r + 1)
                ]
            )
    return result


def boundary_controls(checker: Checker) -> None:
    """Compare the small circuit spaces with exact dense nullspaces."""
    rng = random.Random(3705)
    checked = 0
    exiting = 0
    for r in range(4, 9):
        for _ in range(3):
            while True:
                a = [rng.choice((-1, 1)) for _ in range(3 * r + 1)]
                matrix = fmpz_mat(
                    [[a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)]
                )
                if matrix.rank() == r:
                    break
            kernel, nullity = matrix.nullspace()
            require(nullity == r + 1, 'dense nullspace dimension')
            qs = []
            for column in range(r):
                q = [int(kernel[k, column]) for k in range(2 * r + 1)]
                content = math.gcd(*q)
                require(content > 0, 'nonzero nullspace column')
                qs.append([value // content for value in q])
            require(fmpz_mat(qs).rank() == r, 'independent supplied space')
            height = max(abs(value) for q in qs for value in q)
            images = fmpz_mat([list(boundary(q, a, r)) for q in qs])
            rank = images.rank()
            relations = boundary_relations(qs, a, r)
            require(len(relations) == r - rank, 'complete boundary-kernel dimension')
            require(
                fmpz_mat(relations).rank() == r - rank, 'boundary basis independent'
            )
            for q in relations:
                require(boundary(q, a, r) == (0, 0), 'both exact boundary equations')
                shifted = [0, *q[:-1]]
                require(
                    all(
                        sum(shifted[k] * a[2 * r + 1 + i - k] for k in range(2 * r + 1))
                        == 0
                        for i in range(r)
                    ),
                    'every shifted integer kernel equation',
                )
                require(
                    max(map(abs, q)) <= 12 * r * height**3, 'uniform circuit height'
                )
                if fmpz_mat([*qs, shifted]).rank() == r + 1:
                    exiting += 1
            require((12 * r) ** 2 <= 2 ** (3 * r), 'exact fixed-rate endpoint')
            checked += 1
    require(
        checked == 15 and exiting > 0, 'declared small coverage and a real completion'
    )

    # A principal space and its shortened version test boundary ranks1 and0.
    r = 5
    pattern = [1, 1, 1, -1, 1, -1]
    a = [1] + [pattern[(j - 1) % len(pattern)] for j in range(1, 3 * r + 1)]
    g = fmpz_poly([1] + [0] * r + [-1])
    qs = [coefficients(g.left_shift(j), 2 * r + 1) for j in range(r)]
    require(
        fmpz_mat([list(boundary(q, a, r)) for q in qs]).rank() == 1, 'rank-one control'
    )
    require(
        fmpz_mat([list(boundary(q, a, r)) for q in qs[:-1]]).rank() == 0,
        'rank-zero control',
    )
    for family in (qs, qs[:-1]):
        relations = boundary_relations(family, a, r)
        for q in relations:
            require(boundary(q, a, r) == (0, 0), 'rank-zero/one boundary equations')
            shifted = fmpz_poly([0, *q[:-1]])
            product = shifted * fmpz_poly(a)
            require(
                all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
                'rank-zero/one complete kernel equations',
            )
    checker.check(
        'small dense boundary bases, actual completions, and ranks0/1/2', True
    )


def prefix_lift(checker: Checker) -> None:
    """Qualify the literal jump before checking rational inconsistency."""
    primitive = load(PG / 'util/primitive.py', 'prefix_primitive')
    with gzip.open(PG / 'assets/qualifying_pg.json.gz', 'rt') as source:
        record = json.load(source)
    a = record['a']
    r, prime, jump = 570, 5, 1139
    require(
        len(a) == 1711 and all(value in (-1, 1) for value in a), 'literal sign domain'
    )
    require(record['r'] == 569 and record['p'] == prime, 'public input identity')
    scan = primitive.signed_runs(a, r)
    require(scan == record['low'][1], 'fresh entire signed scan')
    require(
        scan['runs'] == 731867
        and scan['maximum']['bound'] == 14035 < 25 * r
        and 243**250 > 2**1981,
        'exact complete low-score inequality',
    )
    differences = [a[j] - a[j - 1] for j in range(2, len(a))]
    entries = []
    for length, degree in ((jump, 569), (jump + 1, 571)):
        at_degree = primitive.recurrence_ranks(differences[:length], degree, prime)
        below_degree = primitive.recurrence_ranks(
            differences[:length], degree - 1, prime
        )
        require(at_degree[0] == at_degree[1], 'actual recurrence exists')
        require(below_degree[0] < below_degree[1], 'smaller recurrence impossible')
        entries.append(
            {
                'N': length,
                'L': degree,
                'at_L': at_degree,
                'at_L_minus_one': below_degree,
            }
        )
    require(entries == record['complexity_certificates'][1], 'independent actual jump')
    require((jump + 2) // 2 == r, 'same prescribed level')
    require(primitive.window_ranks(a, r, prime) == [r, r + 1], 'both same-prime ranks')
    snapshot = record['snapshots'][str(3 * r + 1)]
    columns = [[fmpz_poly(row) for row in column] for column in snapshot['columns']]
    primitive.validate_basis(a, columns, snapshot['nu'], 3 * r + 1)
    require(
        sum(2 * r + 1 - degree for degree in snapshot['nu']) == r + 1
        and all(degree <= 2 * r for degree in snapshot['nu']),
        'whole retained integral kernel family',
    )
    checker.check(
        'r=570 actual jump, direct ranks, complete scan and integer identities', True
    )

    rank5 = primitive.recurrence_ranks(differences[:1139], 569, 5)
    rank23 = primitive.recurrence_ranks(differences[:1139], 569, 23)
    require(rank5 == [569, 569] and rank23 == [569, 570], 'exact lift obstruction')
    require(1139 - 569 == 570, 'augmented obstruction is square and full rank')
    checker.check(
        'the field recurrence has no nonzero rational pair at that order', True
    )
    print(
        json.dumps(
            {'r': r, 'prefix': 1139, 'order': 569, 'rank5': rank5, 'rank23': rank23}
        )
    )


def unit_inverse(values: list[int]) -> list[int]:
    """Invert a unit lower triangular Toeplitz matrix over the integers."""
    require(values and abs(values[0]) == 1, 'integer inverse has a unit constant')
    terms = [(i, value) for i, value in enumerate(values) if i and value]
    inverse: list[int] = []
    for i in range(len(values)):
        numerator = int(i == 0) - sum(
            value * inverse[i - j] for j, value in terms if j <= i
        )
        inverse.append(numerator * values[0])
    require(
        (fmpz_poly(values) * fmpz_poly(inverse)).truncate(len(values)) == 1,
        'whole triangular inverse identity',
    )
    return inverse


def projection_control(checker: Checker) -> None:
    """Check the whole projection certificate and the two boundary witnesses."""
    arithmetic = load(L799 / 'util/arithmetic.py', 'prefix_window_arithmetic')
    source = load(L803 / 'main.py', 'prefix_first_failure')
    record: dict[str, Any] = json.loads((L803 / 'assets/window.json').read_text())
    g = source.literal_checks(record, arithmetic, checker)
    a = record['a']
    n, r = record['defect_index'], record['first_failure']['r']
    s = 2 * r + 1 - n
    require((n, r, s) == (24574, 12287, 1), 'same later qualifying level')
    series = fmpz_poly(a)
    gf = g * series
    require(
        all(gf[j] == 0 for j in range(n - r + 1, n)),
        'every upper triangular entry vanishes',
    )
    ds = [int(gf[n + i]) // 2 for i in range(r)]
    require(all(gf[n + i] == 2 * ds[i] for i in range(r)), 'all lower entries integral')
    require(ds[0] == -1, 'unit triangular pivot')
    inverse = unit_inverse(ds)
    inverse_poly = fmpz_poly(inverse)
    norm = sum(map(abs, inverse))
    require(
        norm == 384 and sum(map(abs, g.coeffs())) == 8, 'full inverse norm and weight'
    )
    require(2 + 8 * norm == 3074 and 2 * (2 + 8 * norm) == 6148, 'whole-family bounds')
    require(2**r > 6148, 'short-space budget in original coordinates')

    def project(column: int) -> fmpz_poly:
        h = fmpz_poly([a[2 * r + 1 + i - column] for i in range(r)])
        v = (inverse_poly * h).truncate(r)
        require((fmpz_poly(ds) * v).truncate(r) == h, 'whole column inverse identity')
        q = fmpz_poly([2]).left_shift(column) - (g * v).left_shift(s)
        require(q.degree() <= 2 * r and q(1) == 2, 'integral projection and sum')
        product = q * series
        require(
            all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
            'every displayed original kernel equation',
        )
        require(max(map(abs, q.coeffs())) <= 3074, 'displayed projection height')
        return q

    q0 = project(0)
    require(max(map(abs, q0.coeffs())) == 385, 'retained selector height')
    values = []
    for column, expected in ((4, (0, 4)), (2 * r, (2, 2))):
        q = project(column) - q0
        require(q(1) == 0, 'sum-zero space')
        pair = boundary(coefficients(q, 2 * r + 1), a, r)
        require(pair == expected, 'literal two-boundary witness')
        values.append(pair)
    require(determinant(*values) == -8, 'both boundary directions present')
    require(
        (fmpz_poly(ds) * (inverse_poly + 1)).truncate(r) != 1,
        'corrupt inverse fails the actual product',
    )
    damaged = q0 + 1
    product = damaged * series
    require(
        any(product[j] for j in range(2 * r + 1, 3 * r + 1)),
        'corrupt projection fails its original kernel equations',
    )
    checker.check(
        'complete projection operator, whole-family bounds and integer sum image2Z',
        True,
    )
    checker.check(
        'two independent boundary values in an actual short closed space', True
    )
    checker.check('inverse and integral-kernel corruption controls', True)
    print(
        json.dumps(
            {
                'r': r,
                'inverse_norm': norm,
                'family_height': 3074,
                'space_height': 6148,
                'boundary_columns': [4, 2 * r],
                'boundary_values': values,
                'determinant': -8,
            },
            sort_keys=True,
        ),
        flush=True,
    )


def main() -> int:
    """Run the declared finite checks and report any reduced coverage."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        boundary_controls(checker)
        prefix_lift(checker)
        if args.quick:
            print('QUICK: omits the r=12287 literal qualification and projection test.')
        else:
            projection_control(checker)
    except (ArithmeticError, KeyError, ValueError, OSError, TypeError) as error:
        checker.check('all declared mathematical obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
