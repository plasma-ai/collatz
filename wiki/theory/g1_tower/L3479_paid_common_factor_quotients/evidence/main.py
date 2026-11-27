"""Check exact common-factor quotients and finite evaluation-class obstructions.

Default: both deterministic tapes at n=2,4,6,10. Check every allowed
multiplicity through n=6, and s=2,5 plus the evaluation congruence at n=10.
--quick checks n=2,4 only and omits the order-ten class obstruction.
The supported-lift leg also checks n=4,6,8,10, exact outside-line minima
at n=10, and three geometric cycle controls; --quick retains n=4 and
the controls only. The image-escape leg checks projected layers at
n=4,6,8,10, two supported kernels and integral fibers at n=10,
whole-prefix saturation and its three-primary index, and full-content
rational lifts. Quick mode retains small saturation witnesses and n=4
projected layers only. The complete run takes several minutes.
All acceptance decisions use exact integers or rational numbers. Floating
weights only guide LLL; unimodular transformations are checked exactly.
No scratch inputs, cached bases or saved success results are read.
"""

from __future__ import annotations

import json
import math
import sys
from collections.abc import Callable, Iterable
from fractions import Fraction
from typing import TypedDict

from flint import fmpq, fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


class SourceData(TypedDict):
    """Exact source clocks and a saturated paid contact basis."""

    n: int
    central: bool
    a: Callable[[int], int]
    b: Callable[[int], int]
    c: Callable[[int], int]
    h: list[fmpq]
    W: list[int]
    B: list[list[int]]
    Q: list[list[int]]
    P: list[list[int]]
    E: int


def ck(ok: object, label: str) -> None:
    """Keep every acceptance check active under optimized Python."""
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def combine(coefficients: list[int], rows: list[list[int]]) -> list[int]:
    """Form one integral linear combination of coefficient rows."""
    return [
        sum(z * row[j] for z, row in zip(coefficients, rows))
        for j in range(len(rows[0]))
    ]


def kernel(rows: list[list[int]]) -> list[list[int]]:
    """Return a saturated integer kernel, with a checked HNF certificate."""
    A = fmpz_mat(rows).transpose()
    H, T = A.hnf(transform=True)
    ck(T * A == H, 'HNF transformation identity')
    ck(abs(int(T.det())) == 1, 'HNF transformation is unimodular')
    nonzero = [i for i in range(H.nrows()) if any(H[i, j] for j in range(H.ncols()))]
    ck(H.rank() == len(nonzero), 'nonzero HNF rows are independent')
    zero = [i for i in range(H.nrows()) if i not in nonzero]
    return [[int(T[i, j]) for j in range(T.ncols())] for i in zero]


def reduce_paid(basis: list[list[int]], weights: list[int]) -> list[list[int]]:
    """LLL proposes a basis; exact transforms certify the unchanged lattice."""
    logs = [math.log2(w) for w in weights]
    floor = min(logs)
    trial = [2 ** max(0, round(x - floor)) for x in logs]
    A = fmpz_mat([[v * w for v, w in zip(row, trial)] for row in basis])
    R, T = A.lll(transform=True)
    ck(T * A == R, 'LLL transformation identity')
    ck(abs(int(T.det())) == 1, 'LLL transformation is unimodular')
    ck(
        all(
            int(R[i, j]) % trial[j] == 0
            for i in range(R.nrows())
            for j in range(R.ncols())
        ),
        'trial weights divide reduced coordinates',
    )
    return [
        [int(R[i, j]) // trial[j] for j in range(R.ncols())] for i in range(R.nrows())
    ]


def v2(x: int | fmpq) -> int | float:
    """Return the exact two-adic valuation, with infinity for zero."""
    x = fmpq(x)
    if not x:
        return math.inf
    p, q = abs(int(x.p)), int(x.q)
    return (p & -p).bit_length() - (q & -q).bit_length()


def data(n: int, central: bool) -> SourceData:
    """Reconstruct one fixed tape's source and its original paid lattice."""
    bits = [int(central and k >= 3 * n) for k in range(5 * n + 6)]
    D = [0]
    for bit in bits:
        D.append(D[-1] + bit)

    def a(k: int) -> int:
        return 18 * k * k + k + 3 * D[k]

    def b(k: int) -> int:
        return 29 * k * (k - 1) // 2 + 32 * k + 2 * D[k + 1] + 2

    def c(j: int) -> int:
        return (
            36 * (4 * n * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2)
            + 19 * j
            + 21 * (j // 2)
        )

    h = [
        fmpq(
            2 ** a(k)
            * (3 ** (14 * k + 2 * bits[k] + 2) - 2 ** (21 * k + 3 * bits[k] + 3)),
            3 ** b(k),
        )
        for k in range(5 * n + 5)
    ]
    ck(all(v2(x) == a(k) for k, x in enumerate(h)), 'source two-clock')
    ck(
        all(int(x.q) == 3 ** b(k) for k, x in enumerate(h)),
        'source exact three-denominators',
    )
    ck(all(h[k + 1] * 100 < h[k] for k in range(len(h) - 1)), 'finite real tail ratios')
    W = [2 ** c(j) * 3 ** b(4 * n - 1 - j) for j in range(2 * n + 1)]
    rows = []
    for k in range(4 * n, 5 * n):
        row = [W[j] * h[k - j] for j in range(2 * n + 1)]
        den = math.lcm(*(int(x.q) for x in row))
        ints = [int(x * den) for x in row]
        divisor = math.gcd(*ints)
        rows.append([x // divisor for x in ints])
    B = reduce_paid(kernel(rows), W)
    ck(len(B) == n + 1, 'original kernel rank')
    ck(
        all(sum(x * y for x, y in zip(v, row)) == 0 for v in B for row in rows),
        'original contact equations',
    )
    Q = [[x * w for x, w in zip(v, W)] for v in B]
    P = [prefix(q, h, 4 * n) for q in Q]
    return {
        'n': n,
        'central': central,
        'a': a,
        'b': b,
        'c': c,
        'h': h,
        'W': W,
        'B': B,
        'Q': Q,
        'P': P,
        'E': 414 * n * n - 10 * n + 3 * D[3 * n],
    }


def coefficient(q: list[int], h: list[fmpq], k: int) -> fmpq:
    """Evaluate one coefficient of the full source product."""
    return sum(q[j] * h[k - j] for j in range(min(k + 1, len(q))))


def prefix(q: list[int], h: list[fmpq], length: int) -> list[int]:
    """Reconstruct and check the complete integral prefix polynomial."""
    p = [coefficient(q, h, k) for k in range(length)]
    ck(all(x.q == 1 for x in p), 'integral full prefix')
    return [int(x.p) for x in p]


def divide_one(q: list[int]) -> list[int]:
    """Divide by one minus X after checking the exact root."""
    ck(sum(q) == 0, 'exact factor at one')
    out = []
    running = 0
    for x in q[:-1]:
        running += x
        out.append(running)
    return out


def certify_quotient(
    z: SourceData, s: int, q: list[int], p: list[int]
) -> tuple[list[int], list[int], dict[str, int | bool]]:
    """Check a full quotient pair, its known content and finite bounds."""
    n, h, a, b, c = (z[k] for k in ('n', 'h', 'a', 'b', 'c'))
    for _ in range(s):
        q, p = divide_one(q), divide_one(p)
    ck(len(q) == 2 * n + 1 - s and len(p) == 4 * n - s, 'quotient degrees')
    ck(
        all(x % (2 ** c(j + s) * 3 ** b(4 * n - 1 - j)) == 0 for j, x in enumerate(q)),
        'exact quotient coordinate divisibility',
    )
    content = 2 ** c(s) * 3 ** (b(2 * n + s - 1) - b(2 * n - 1))
    ck(all(x % content == 0 for x in q + p), 'known full-pair content')
    q, p = [x // content for x in q], [x // content for x in p]
    ck(prefix(q, h, len(p)) == p, 'entire quotient prefix reconstructed')
    ck(
        all(coefficient(q, h, k) == 0 for k in range(len(p), 5 * n)),
        'all quotient contacts',
    )
    E = z['E'] + a(3 * n + s) - a(3 * n) - c(s)
    for k in range(5 * n, 5 * n + 3):
        ck(
            v2(coefficient(q, h, k)) >= z['E'] + a(k + s - 2 * n) - a(3 * n) - c(s),
            'first three coefficient precision bounds',
        )
    norm = sum(map(abs, q + p))
    ck(norm > 0, 'nonzero quotient pair')
    bound = fmpq(100, 99) * sum(abs(q[j]) * h[5 * n - j] for j in range(len(q)))
    return (
        q,
        p,
        {
            'precision': E,
            'gain': E - norm.bit_length(),
            'Q_zero': sum(q) == 0,
            'P_zero': sum(p) == 0,
            'real_certificate': 3 * abs(sum(q)) > bound,
        },
    )


def floor_log_ratio(num: int, den: int) -> int:
    """Exact floor(log2(num/den)), for positive integers."""
    ck(num > 0 and den > 0, 'positive logarithmic bound inputs')
    k = num.bit_length() - den.bit_length()
    if num < den * 2**k if k >= 0 else num * 2 ** (-k) < den:
        k -= 1
    return k


def gram(rows: list[list[int]]) -> fmpz_mat:
    """Return the exact Euclidean Gram matrix of coefficient rows."""
    A = fmpz_mat(rows)
    return A * A.transpose()


def dual_lower(
    rows: list[list[int]], coordinates: list[int] | None = None
) -> tuple[int, int]:
    """Every nonzero chosen integer coordinate costs at least 2^lb."""
    G = gram(rows)
    determinant = int(G.det())
    ck(determinant > 0, 'positive Gram determinant')
    if coordinates is None:
        coordinates = list(range(len(rows)))
    cofactors = []
    for i in coordinates:
        ix = [j for j in range(len(rows)) if j != i]
        cofactor = int(fmpz_mat([[G[j, k] for k in ix] for j in ix]).det()) if ix else 1
        ck(cofactor > 0, 'positive dual cofactor')
        cofactors.append(cofactor)
    lb = min(floor_log_ratio(determinant, x) // 2 for x in cofactors)
    if lb >= 0:
        ck(
            all(x * 2 ** (2 * lb) <= determinant for x in cofactors),
            'exact dual lower certificate',
        )
    else:
        ck(
            all(x <= determinant * 2 ** (-2 * lb) for x in cofactors),
            'exact negative-exponent dual lower certificate',
        )
    return lb, determinant


def roots(z: SourceData, multiplicities: Iterable[int]) -> list[dict[str, object]]:
    """Check the prescribed common-root lattices and their dual bounds."""
    n, Q, P, W = (z[k] for k in ('n', 'Q', 'P', 'W'))
    a, b, c, h = (z[k] for k in ('a', 'b', 'c', 'h'))
    previous_s, previous_delta = 0, int(gram(Q).det())
    output = []
    for s in multiplicities:
        equations = []
        for t in range(s):
            equations.append(
                [sum(math.comb(j, t) * q[j] for j in range(t, len(q))) for q in Q]
            )
            equations.append(
                [sum(math.comb(j, t) * p[j] for j in range(t, len(p))) for p in P]
            )
        K = kernel(equations)
        ck(len(K) == n + 1 - 2 * s, 'exact common-root rank')
        reduced = reduce_paid([combine(v, z['B']) for v in K], W)
        paid, records = [], []
        for v in reduced:
            q = [x * w for x, w in zip(v, W)]
            p = prefix(q, h, 4 * n)
            qq, _, record = certify_quotient(z, s, q, p)
            paid.append(qq)
            records.append(record)
        lower, delta_star = dual_lower(paid)
        content = 2 ** c(s) * 3 ** (b(2 * n + s - 1) - b(2 * n - 1))
        delta_raw = delta_star * content ** (2 * len(K))
        coarea_checked = False
        if s == previous_s + 1:
            t = s - 1
            image_lower = 2 ** (z['E'] + a(3 * n + t) - a(3 * n) + c(t)) * 3 ** (
                2 * b(2 * n + t - 1) - b(2 * n - 1)
            )
            upper = (
                fmpq(previous_delta)
                * (fmpq(100, 99) * (2 * n + 1 - t) * h[3 * n + t]) ** 2
                * (2 * n - t) ** (2 * len(K))
                / image_lower**2
            )
            ck(delta_raw <= upper, 'exact coarea covolume upper bound')
            coarea_checked = True
        previous_s, previous_delta = s, delta_raw
        if n == 4 and s == 2:
            ck(
                lower >= (8700 if z['central'] else 8280),
                'order-four maximal-root obstruction',
            )
        if n == 6 and s == 2 and not z['central']:
            ck(
                lower >= 14580 > records[0]['precision'],
                'order-six known-content threshold obstruction',
            )
        if n == 10 and s == 2:
            ck(
                all(
                    r['gain'] >= (1600 if z['central'] else 2100)
                    and r['real_certificate']
                    for r in records
                ),
                'order-ten one-fifth-root finite repair',
            )
        if n == 10 and s == 5:
            ck(
                lower >= (70770 if z['central'] else 64160) > records[0]['precision'],
                'order-ten maximal-root obstruction',
            )
        output.append(
            {
                's': s,
                'rank': len(K),
                'dual_lower_power2': lower,
                'coarea_checked': coarea_checked,
                'vectors': records,
            }
        )
    return output


def congruence(z: SourceData) -> dict[str, object]:
    """Certify the complete finite filtered lattice and its factor repair."""
    n, Q, W, h, E = (z[k] for k in ('n', 'Q', 'W', 'h', 'E'))
    evaluations = [sum(q) for q in Q]
    target = fmpq(100, 297) * h[3 * n] * 2 ** (E - 2)
    J = max(
        0,
        math.ceil((math.log2(int(target.p)) - math.log2(int(target.q))) / math.log2(3)),
    )
    modulus = 3**J
    while modulus <= target:
        J, modulus = J + 1, modulus * 3
    while J and modulus // 3 > target:
        J, modulus = J - 1, modulus // 3
    ck(
        modulus > target and (J == 0 or modulus // 3 <= target),
        'minimal evaluation congruence exponent',
    )
    K = kernel([[*evaluations, -modulus]])
    coefficients = [v[:-1] for v in K]
    ck(
        abs(int(fmpz_mat(coefficients).det()))
        == modulus // math.gcd(modulus, *evaluations),
        'exact congruence sublattice index',
    )
    reduced = reduce_paid([combine(v, z['B']) for v in coefficients], W)
    rows, pairs, records, root_indices = [], [], [], []
    for i, v in enumerate(reduced):
        q = [x * w for x, w in zip(v, W)]
        p = prefix(q, h, 4 * n)
        q1, p1 = sum(q), sum(p)
        ck(q1 % modulus == 0, 'filtered evaluation congruence')
        norm = sum(map(abs, q + p))
        under = norm <= 2 ** (E - 2)
        bound = fmpq(100, 99) * sum(abs(q[j]) * h[5 * n - j] for j in range(len(q)))
        if under and q1:
            ck(3 * abs(q1) > bound, 'nonzero short filtered class is certified')
        if under and not q1:
            ck(not p1, 'short zero Q evaluation forces zero P evaluation')
        record = {
            'gain': E - norm.bit_length(),
            'under_cap': under,
            'Q_zero': not q1,
            'P_zero': not p1,
        }
        if not q1 and not p1:
            root_indices.append(i)
            qq, pp, s = q[:], p[:], 0
            while not sum(qq) and not sum(pp):
                qq, pp, s = divide_one(qq), divide_one(pp), s + 1
            _, _, peeled = certify_quotient(z, s, q, p)
            ck(
                peeled['real_certificate'] and peeled['gain'] >= 2300,
                'same-source paid factor repair',
            )
            record['peeled'] = peeled
        rows.append(q)
        pairs.append((q1, p1))
        records.append(record)
    ck(n == 10 and E == 41300 and J == 23141, 'finite obstruction parameters')
    ck(len(root_indices) == n - 1, 'nine independent exact-root rows')
    ck(all(records[i]['under_cap'] for i in root_indices), 'short root witnesses')
    outside = [i for i in range(n + 1) if i not in root_indices]
    first, second = (pairs[i] for i in outside)
    ck(
        first[0] * second[1] != first[1] * second[0],
        'the two remaining evaluated rows are independent',
    )
    lower, _ = dual_lower(rows, outside)
    ck(
        lower >= (42700 if z['central'] else 43100) > E,
        'every nonroot filtered vector exceeds the precision threshold',
    )
    return {'J': J, 'outside_root_lower_power2': lower, 'vectors': records}


def formulas() -> None:
    """Polynomial coefficient identities, using only rational arithmetic."""
    for c0 in (Fraction(22), Fraction(45, 2), Fraction(23)):
        A0 = 72 + Fraction(41, 3) * c0
        for theta in (Fraction(0), Fraction(1, 5), Fraction(1, 4), Fraction(2, 5)):
            F = (
                A0
                - (252 + 13 * c0) * theta
                - (72 + 7 * c0) * theta**2
                - (c0 - 3) * theta**3
            )
            T = 414 + (108 + 4 * c0) * theta + (18 + c0) * theta**2
            expected = (
                342
                - Fraction(41, 3) * c0
                + (-468 + 17 * c0) * theta
                - 126 * theta**2
                - (39 + c0) * theta**3
            )
            ck(
                (1 - 2 * theta) * T - F == expected,
                'surplus polynomial identity at interpolation points',
            )
            if theta == Fraction(1, 5):
                ck(
                    T - F / (1 - 2 * theta) == (91143 - 3853 * c0) / 225,
                    'one-fifth surplus identity',
                )
    # Both differences are degree at most three in theta and affine in c0;
    # the distinct interpolation points above certify their polynomial identity.
    ck(2**44 < 3**29 < 2**46, 'exact bounds on c0')
    ck(Fraction(2524, 225) > 11, 'uniform leading gain exceeds eleven')


def main() -> int:
    """Run the stated coverage and return the common checker's exit code."""
    from util.image_escape import run as image_escape_checks
    from util.short_lifts import run as short_lift_checks

    args = evidence_parser(__doc__).parse_args()
    formulas()
    orders = [2, 4] if args.quick else [2, 4, 6, 10]
    for n in orders:
        for central in (False, True):
            z = data(n, central)
            multiplicities = [2, 5] if n == 10 else range(1, n // 2 + 1)
            result = {
                'n': n,
                'tape': 'central_flip' if central else 'zero',
                'roots': roots(z, multiplicities),
            }
            if n == 10:
                result['congruence'] = congruence(z)
            print(json.dumps(result), flush=True)
    ck(short_lift_checks(args.quick) == 0, 'supported-lift evidence completed')
    ck(image_escape_checks(args.quick) == 0, 'image-escape evidence completed')
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
