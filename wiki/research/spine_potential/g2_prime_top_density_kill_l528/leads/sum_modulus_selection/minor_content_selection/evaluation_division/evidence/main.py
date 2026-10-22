"""Check integral division completion and its principal-space alternative.

Small exact dense kernels test the construction, full rational independence,
the principal alternative and the endpoint needing the signed-score condition.
The full run also requalifies the literal L803 windows at r=8191 and12287,
including both actual jumps, both same-prime ranks and complete signed scans.
It checks a whole projection certificate and two division-completion columns
at the latter level. Arithmetic is integral or in the fields F_5 and F_23.
Expected full runtime is about five seconds; --quick omits the large windows.

Public dependencies: the adjacent prior research evidence's elementary load
and unit_inverse helpers; L803 literal_checks/first_failure and its
literal window; L799 polynomial rank and complete signed-scan implementation;
tools.Checker/evidence_parser and python-flint. No giant primitive quotient is
reconstructed, and no finite test establishes the general inverse theorem.

Run from the repository root with uv run --no-sync python <this file>.
"""

from __future__ import annotations

import importlib.util
import json
import math
import random
import sys
from pathlib import Path
from types import ModuleType

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / 'evidence/main.py'


def require(condition: bool, message: str) -> None:
    """Retain every mathematical obligation under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_prior() -> ModuleType:
    """Resolve the declared adjacent public helper, without private inputs."""
    spec = importlib.util.spec_from_file_location('division_prior', PRIOR)
    if spec is None or spec.loader is None:
        raise ArithmeticError('public helper is unavailable')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def height(q: fmpz_poly) -> int:
    """Integer coefficient height, including the zero polynomial."""
    return max((abs(int(value)) for value in q.coeffs()), default=0)


def row(q: fmpz_poly, size: int) -> list[int]:
    """Pad a polynomial in the original coordinates."""
    return [int(q[j]) for j in range(size)]


def division_data(q: fmpz_poly, a: list[int], r: int) -> tuple[fmpz_poly, int, int]:
    """Check integral division and every equation of the constant window."""
    require(q.degree() <= 2 * r and q(1) == 0, 'sum-zero degree domain')
    p, rem = divmod(q, fmpz_poly([1, -1]))
    require(not rem and p * fmpz_poly([1, -1]) == q, 'entire integral division')
    require(height(p) <= r * height(q), 'partial-sum height bound')
    product = p * fmpz_poly(a)
    c = int(product[2 * r])
    require(
        all(product[j] == c for j in range(2 * r, 3 * r + 1)),
        'all constant-window coefficients',
    )
    require(abs(c) <= 2 * r**2 * height(q), 'constant height bound')
    return p, c, int(p(1))


def complete(
    qs: list[fmpz_poly], a: list[int], r: int
) -> tuple[fmpz_poly | None, list[tuple[fmpz_poly, int, int]]]:
    """Use the displayed one- or two-column formula, when it exits sum zero."""
    data = [division_data(q, a, r) for q in qs]
    pivot = next((i for i, (_, c, _) in enumerate(data) if c), None)
    if pivot is None:
        selected = next((p for p, _, e in data if e), None)
        return selected, data
    p0, c0, e0 = data[pivot]
    for p, c, e in data:
        if c * e0 - c0 * e:
            return c * p0 - c0 * p, data
    return None, data


def dense_space(a: list[int], r: int) -> tuple[list[list[int]], list[fmpz_poly]]:
    """An independent integer rational basis of the exact sum-zero kernel."""
    rows = [[a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)]
    augmented = fmpz_mat([*rows, [1] * (2 * r + 1)])
    require(
        fmpz_mat(rows).rank() == r and augmented.rank() == r + 1, 'full rational ranks'
    )
    kernel, nullity = augmented.nullspace()
    require(nullity == r, 'sum-zero dimension')
    qs = []
    for j in range(r):
        values = [int(kernel[k, j]) for k in range(2 * r + 1)]
        content = math.gcd(*values)
        require(content > 0, 'nonzero dense direction')
        qs.append(fmpz_poly([value // content for value in values]))
    require(fmpz_mat([row(q, 2 * r + 1) for q in qs]).rank() == r, 'full supplied span')
    return rows, qs


def inspect_space(a: list[int], r: int) -> str:
    """Check both outcomes against full dense linear algebra and a polynomial gcd."""
    rows, qs = dense_space(a, r)
    q, data = complete(qs, a, r)
    h = max(map(height, qs))
    require((4 * r**3) ** 2 <= 2 ** (5 * r), 'exact fixed-rate constant')
    if q is not None:
        require(q(1) != 0 and q.degree() <= 2 * r, 'nonzero evaluation and degree')
        product = q * fmpz_poly(a)
        require(
            all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
            'every completed original kernel equation',
        )
        require(height(q) <= 4 * r**3 * h**2, 'proved completion height')
        require(
            fmpz_mat([row(v, 2 * r + 1) for v in [*qs, q]]).rank() == r + 1,
            'whole rational kernel completed',
        )
        return 'completion'

    require(
        any(c for _, c, _ in data), 'zero-constant degenerate case cannot be closed'
    )
    g = qs[0]
    for v in qs[1:]:
        g = g.gcd(v)
    content = math.gcd(*map(int, g.coeffs()))
    g = fmpz_poly([int(value) // content for value in g.coeffs()])
    require(g(1) == 0 and 1 <= g.degree() <= r + 1, 'principal generator domain')
    shifts = [g.left_shift(j) for j in range(r)]
    require(
        fmpz_mat([row(v, 2 * r + 1) for v in [*qs, *shifts]]).rank() == r,
        'exact equality with the principal interval',
    )
    product = g * fmpz_poly(a)
    require(
        all(product[j] == 0 for j in range(r + 2, 3 * r + 1)),
        'whole extracted prefix',
    )
    source = load_prior().load(
        load_prior().L803 / 'main.py', 'division_small_complexity'
    )
    for prime in (5, 23):
        if (
            nmod_mat(rows, prime).rank() != r
            or nmod_mat([*rows, [1] * (2 * r + 1)], prime).rank() != r + 1
        ):
            continue
        differences = [a[j] - a[j - 1] for j in range(2, 2 * r + 2)]
        for n in (2 * r - 2, 2 * r - 1):
            before = source.direct_complexity(differences[:n], prime)
            after = source.direct_complexity(differences[: n + 1], prime)
            if after <= before:
                continue
            require(after >= r, 'actual jump lower bound without update formula')
            t = next(j for j in range(g.degree() + 1) if g[j] % prime)
            require(t in (0, r), 'constant unit or excluded endpoint')
            if t:
                require(len(set(a[1 : 2 * r + 1])) == 1, 'endpoint forces literal run')
                require(10 * (14 * r - 9) > r, 'endpoint violates the low-score bound')
    return 'principal'


def small_controls(checker: Checker) -> None:
    """Finite implementation controls, never asserted to qualify as low-score inputs."""
    rng = random.Random(3706)
    counts = {'completion': 0, 'principal': 0}
    for r in range(2, 9):
        for _ in range(4):
            for _attempt in range(100):
                a = [rng.choice((-1, 1)) for _ in range(3 * r + 1)]
                rows = [
                    [a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)
                ]
                if (
                    fmpz_mat(rows).rank() == r
                    and fmpz_mat([*rows, [1] * (2 * r + 1)]).rank() == r + 1
                ):
                    break
            else:
                raise ArithmeticError('small full-rank input not found')
            counts[inspect_space(a, r)] += 1
        # This actual jump deliberately violates the low-score condition.
        endpoint = [1] * (2 * r + 1) + [-1] * r
        require(inspect_space(endpoint, r) == 'principal', 'positive-order endpoint')
        counts['principal'] += 1
    require(
        sum(counts.values()) == 35 and all(counts.values()), 'declared branch coverage'
    )
    checker.check(
        '35 dense controls: division, full spans, principal spaces and jump endpoint',
        True,
    )
    print(json.dumps({'dense_controls': counts}, sort_keys=True))


def literal_control(prior: ModuleType, checker: Checker) -> None:
    """Qualify both literal windows before using the new division certificate."""
    arithmetic = prior.load(prior.L799 / 'util/arithmetic.py', 'division_arithmetic')
    source = prior.load(prior.L803 / 'main.py', 'division_literal')
    record = json.loads((prior.L803 / 'assets/window.json').read_text())
    g = source.literal_checks(record, arithmetic, checker)
    a = record['a']
    series = fmpz_poly(a)
    r0 = record['base_r']
    p0, c0, e0 = division_data(g, a[: 3 * r0 + 1], r0)
    product0 = p0 * series
    require(
        all(product0[j] == c0 for j in range(r0 + 1, 3 * r0 + 1)),
        'all principal-shift constants',
    )
    require(c0 != 0 and g[0] % 23 != 0, 'principal alternative and same-prime unit')
    checker.check('r=8191 entire principal space and constant-unit endpoint', True)

    n, r = record['defect_index'], record['first_failure']['r']
    s = 2 * r + 1 - n
    require((n, r, s) == (24574, 12287, 1), 'same later level')
    gf = g * series
    require(all(gf[j] == 0 for j in range(n - r + 1, n)), 'all triangular upper zeros')
    ds = [int(gf[n + i]) // 2 for i in range(r)]
    require(all(gf[n + i] == 2 * ds[i] for i in range(r)), 'integer lower entries')
    inverse = fmpz_poly(prior.unit_inverse(ds))
    norm = sum(abs(int(value)) for value in inverse.coeffs())
    require(ds[0] == -1 and norm == 384, 'complete integral inverse')
    require(2 + 8 * norm == 3074 and 2 * (2 + 8 * norm) == 6148, 'whole-family bounds')

    def project(k: int) -> fmpz_poly:
        h = fmpz_poly([a[2 * r + 1 + i - k] for i in range(r)])
        v = (inverse * h).truncate(r)
        require((fmpz_poly(ds) * v).truncate(r) == h, 'full inverse-column identity')
        q = fmpz_poly([2]).left_shift(k) - (g * v).left_shift(s)
        product = q * series
        require(
            q.degree() <= 2 * r
            and q(1) == 2
            and all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
            'every displayed projection identity',
        )
        require(height(q) <= 3074, 'projection height')
        return q

    origin = project(0)
    qs = [project(k) - origin for k in (4, 2 * r)]
    q, data = complete(qs, a, r)
    require(q is not None, 'the two specified columns complete')
    if q is None:
        raise ArithmeticError('missing literal completion')
    pairs = [(c, e) for _, c, e in data]
    require(pairs == [(-63604, -3713672), (-8648, -505212)], 'literal division forms')
    require([height(v) for v in qs] == [384, 396], 'literal input heights')
    require([height(p) for p, _, _ in data] == [528, 498], 'literal quotient heights')
    require(q(1) == -17668592 and height(q) == 28163704, 'exact new selector')
    require(int(q(1)) % 23 == 8, 'same-prime integral escape')
    product = q * series
    require(
        all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
        'every new selector equation',
    )
    require(
        height(q) <= 4 * r**3 * 396**2 and height(q) ** 2 <= 2 ** (9 * r), 'height rate'
    )
    require(2**r >= 6148, 'whole sum-zero family fits theorem hypothesis')
    checker.check(
        'r=12287 whole-family projection and integral division completion', True
    )

    damaged = q + 1
    damaged_product = damaged * series
    require(
        any(damaged_product[j] for j in range(2 * r + 1, 3 * r + 1)),
        'changed selector fails actual equations',
    )
    p, _, _ = data[0]
    require((p + 1) * fmpz_poly([1, -1]) != qs[0], 'changed quotient fails division')
    require(
        (fmpz_poly(ds) * (inverse + 1)).truncate(r) != 1,
        'changed inverse fails entire convolution',
    )
    checker.check('division, inverse and original-kernel corruption controls', True)
    print(
        json.dumps(
            {
                'principal_r': r0,
                'principal_constant': c0,
                'principal_evaluation': e0,
                'new_r': r,
                'division_pairs': pairs,
                'new_height': height(q),
                'new_sum': int(q(1)),
                'mod23': int(q(1)) % 23,
            },
            sort_keys=True,
        )
    )


def main() -> int:
    """Run the declared checks; cached successes are never inputs."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        small_controls(checker)
        if args.quick:
            print('QUICK: omits both large qualifying windows and their projections.')
        else:
            literal_control(load_prior(), checker)
    except (ArithmeticError, KeyError, ValueError, TypeError, OSError) as error:
        checker.check('all declared obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
