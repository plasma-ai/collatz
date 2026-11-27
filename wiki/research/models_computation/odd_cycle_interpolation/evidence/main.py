"""Exact finite evidence for odd-cycle interpolation and its tested repairs.

Run from the repository root with uv run --no-sync python <this path>.
All inputs are embedded; arithmetic is integral or rational. Typical runtime
is seconds to tens of seconds. The program checks the displayed examples,
not the universal no-cycle assertion or any external period theorem.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

from tools import Checker, evidence_parser


def valuation(x: F | int, p: int = 3) -> int:
    """Return the finite p-adic valuation of a nonzero rational."""
    x = F(x)
    if not x:
        raise ValueError('zero has no finite valuation')
    numerator, denominator, result = abs(x.numerator), x.denominator, 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def integral(x: F | int, p: int = 3) -> bool:
    """Test membership of a rational in Z_p."""
    return not x or valuation(x, p) >= 0


def residue(x: F | int, p: int = 3) -> int:
    """Reduce a p-integral rational modulo p."""
    x = F(x)
    return x.numerator * pow(x.denominator, -1, p) % p


def odd_step(x: F | int, m: int = 3, c: int = 1) -> tuple[F, int]:
    """Compute the actual odd successor and its exponent."""
    y, a = m * F(x) + c, 0
    if not y or y.denominator % 2 == 0:
        raise ValueError('nonzero odd-denominator branch required')
    while y.numerator % 2 == 0:
        y /= 2
        a += 1
    if a < 1:
        raise ValueError('odd input branch required')
    return y, a


def through(start: F | int, m: int = 3, c: int = 1) -> list[F]:
    """Reconstruct a specified periodic control, rejecting a transient start."""
    seq, seen, x = [], {}, F(start)
    while x not in seen:
        if len(seq) >= 1000:
            raise ValueError('control cycle not found within guard')
        seen[x] = len(seq)
        seq.append(x)
        x = odd_step(x, m, c)[0]
    if seen[x] != 0:
        raise ValueError('control start is not periodic')
    return seq


def exponents(cyc: Sequence[F], m: int = 3, c: int = 1) -> list[int]:
    """Check a cycle and extract its literal exponents."""
    result = []
    for i, x in enumerate(cyc):
        y, a = odd_step(x, m, c)
        if y != cyc[(i + 1) % len(cyc)]:
            raise ValueError('literal cycle equation fails')
        result.append(a)
    return result


def affine_data(word: Sequence[int], m: int = 3, c: int = 1) -> tuple[int, int]:
    """Return the denominator D and affine numerator S."""
    numerator, total = 0, 0
    for a in word:
        numerator, total = m * numerator + c * 2**total, total + a
    return 2**total - m ** len(word), numerator


def from_word(word: Sequence[int], m: int = 3, c: int = 1) -> list[F]:
    """Construct a distinct rational cycle and check every actual exponent."""
    denominator, numerator = affine_data(word, m, c)
    cyc = [F(numerator, denominator)]
    for a in word:
        y, actual = odd_step(cyc[-1], m, c)
        if a != actual:
            raise ValueError('prescribed exponent is not actual')
        cyc.append(y)
    if cyc[-1] != cyc[0] or len(set(cyc[:-1])) != len(word):
        raise ValueError('word does not give a distinct closed cycle')
    return cyc[:-1]


def newton(xs: Sequence[F | int], ys: Sequence[F | int]) -> list[F]:
    """Compute leading divided differences in the specified node order."""
    xs, row = list(map(F, xs)), list(map(F, ys))
    leads = [row[0]]
    for k in range(1, len(xs)):
        row = [(row[i + 1] - row[i]) / (xs[i + k] - xs[i]) for i in range(len(row) - 1)]
        leads.append(row[0])
    return leads


def interpolable(cyc: list[F], p: int = 3, shift: int = 1) -> bool:
    """Test nodes and all coefficients for integral interpolation of a shift."""
    ys = [cyc[(i + shift) % len(cyc)] for i in range(len(cyc))]
    return all(integral(x, p) for x in cyc + newton(cyc, ys))


def lead_valuations(cyc: list[F]) -> list[int | None]:
    """Return Newton valuations, with None denoting a zero coefficient."""
    return [valuation(x) if x else None for x in newton(cyc, cyc[1:] + cyc[:1])]


def shift_identity(cyc: Sequence[F], word: Sequence[int], m: int) -> bool:
    """Check the rational product and signed valuation sum at every shift."""
    r = len(cyc)
    for s in range(1, r):
        diffs = [cyc[(i + s) % r] - cyc[i] for i in range(r)]
        lhs, rhs, drop, agreements = F(1), F(1), 0, 0
        for i in range(r):
            if word[i] == word[(i + s) % r]:
                rhs *= F(2 ** word[i], m)
                agreements += 1
            else:
                lhs *= diffs[(i + 1) % r] / diffs[i]
                drop += valuation(diffs[i]) - valuation(diffs[(i + 1) % r])
        if lhs != rhs or drop != valuation(m) * agreements:
            return False
    return True


def cardinal(vectors: Sequence[Sequence[F | int]]) -> bool:
    """Construct and evaluate all unit-denominator cardinal products."""
    r, dimension = len(vectors), len(vectors[0])
    if len({tuple(map(residue, row)) for row in vectors}) != r:
        return False
    products = []
    for i in range(r):
        factors = []
        for j in range(r):
            if i != j:
                k = next(
                    k
                    for k in range(dimension)
                    if residue(vectors[i][k] - vectors[j][k])
                )
                den = vectors[i][k] - vectors[j][k]
                if valuation(den) != 0:
                    return False
                factors.append((k, vectors[j][k], den))
        products.append(factors)
    for t in range(r):
        values = []
        for i, factors in enumerate(products):
            value = F(1)
            for k, base, den in factors:
                value *= (vectors[t][k] - base) / den
            if value != int(i == t):
                return False
            values.append(value)
        image = tuple(
            sum(values[i] * vectors[(i + 1) % r][k] for i in range(r))
            for k in range(dimension)
        )
        if image != vectors[(t + 1) % r]:
            return False
    return True


def least_delay(cyc: Sequence[F]) -> tuple[int, bool]:
    """Find the least isometric delay and test its normalized cardinal map."""
    r = len(cyc)
    differences = [
        [valuation(cyc[(i + s) % r] - cyc[i]) for i in range(r)] for s in range(1, r)
    ]
    scale = min((min(row) for row in differences), default=0)
    normalized = [(x - cyc[0]) / F(3) ** scale for x in cyc]
    for n in range(1, r + 1):
        if all(
            len({min(row[(i - j) % r] for j in range(n)) for i in range(r)}) == 1
            for row in differences
        ):
            vectors = [
                tuple(normalized[(i - j) % r] for j in range(n)) for i in range(r)
            ]
            return n, cardinal(vectors)
    raise ValueError('full delay must be isometric')


def pair_spacing(cyc: Sequence[F], word: Sequence[int]) -> tuple[int, F]:
    """Check every pair divisor and return the largest divisor and span."""
    r, q = len(cyc), lcm(*(x.denominator for x in cyc))
    if gcd(q, 6) != 1:
        raise ValueError('spacing domain requires denominator coprime to 6')
    scaled = [q * x for x in cyc]
    strongest = 1
    for s in range(1, r):
        for i in range(r):
            back, forward, weight = 0, 0, 0
            while word[(i - back - 1) % r] == word[(i + s - back - 1) % r]:
                back += 1
                if back >= r:
                    raise ValueError('repeated exponent word')
            while word[(i + forward) % r] == word[(i + s + forward) % r]:
                weight += word[(i + forward) % r]
                forward += 1
                if forward >= r:
                    raise ValueError('repeated exponent word')
            divisor = 3**back * 2**weight
            if (scaled[(i + s) % r] - scaled[i]) % divisor != 0:
                raise ValueError('pair-spacing divisibility failed')
            strongest = max(strongest, divisor)
    return strongest, max(scaled) - min(scaled)


def rank3(rows: Sequence[Sequence[int]]) -> int:
    """Compute matrix rank over F_3 by exact elimination."""
    mat, rank = [list(row) for row in rows], 0
    for j in range(len(mat[0])):
        pivot = next((i for i in range(rank, len(mat)) if mat[i][j] % 3), None)
        if pivot is None:
            continue
        mat[pivot], mat[rank] = mat[rank], mat[pivot]
        inverse = pow(mat[rank][j] % 3, -1, 3)
        mat[rank] = [inverse * x % 3 for x in mat[rank]]
        for i in range(len(mat)):
            if i != rank:
                factor = mat[i][j] % 3
                mat[i] = [(x - factor * y) % 3 for x, y in zip(mat[i], mat[rank])]
        rank += 1
        if rank == len(mat):
            break
    return rank


def binomial_polynomial(x: int, k: int) -> F:
    """Evaluate the binomial polynomial at an integer, including negatives."""
    result = F(1)
    for i in range(k):
        result *= F(x - i, i + 1)
    return result


def main() -> int:
    """Run every retained finite obligation and propagate failures."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    controls = [
        (3, 1, F(1)),
        (3, 1, F(19, 5)),
        (3, 1, F(5, 7)),
        (3, -1, F(5)),
        (3, -1, F(17)),
        (5, 1, F(13)),
        (5, 1, F(17)),
    ]
    cycles = [through(x, m, c) for m, c, x in controls]
    words = [exponents(cyc, m, c) for cyc, (m, c, _) in zip(cycles, controls)]
    check.check(
        'control lengths and literal exponents',
        words
        == [
            [2],
            [1, 1, 3],
            [1, 3],
            [1, 2],
            [1, 1, 1, 2, 1, 1, 4],
            [1, 1, 5],
            [1, 3, 3],
        ],
    )
    check.check(
        'all control Newton coefficients tested',
        [interpolable(cyc) for cyc in cycles]
        == [True, False, True, True, False, True, True],
    )
    check.check(
        'higher-scale control Newton valuations',
        lead_valuations(cycles[1]) == [0, 1, -2]
        and lead_valuations(cycles[4]) == [0, 1, None, -3, -3, -4, -7],
    )
    check.check(
        'signed shift identity at every control shift',
        all(
            shift_identity(cyc, w, m)
            for cyc, w, (m, _, _) in zip(cycles, words, controls)
        ),
    )
    path = [F(27)]
    while path[-1] != 1 and len(path) < 1000:
        path.append(odd_step(path[-1])[0])
    check.check(
        '31/121 conflict belongs to the 27 trajectory',
        path[-1] == 1
        and F(31) in path
        and F(121) in path
        and odd_step(31) == (47, 1)
        and odd_step(121) == (91, 2)
        and (valuation(121 - 31), valuation(91 - 47)) == (2, 0),
    )
    check.check(
        '19/5 expansion from scale two to one',
        (valuation(cycles[1][2] - cycles[1][1]), valuation(cycles[1][0] - cycles[1][2]))
        == (2, 1),
    )
    check.check(
        'coprime generators fail and seventh iterate loses period',
        all(not interpolable(cycles[4], shift=k) for k in range(1, 7))
        and newton(cycles[4], cycles[4]) == [F(17), F(1)] + [F(0)] * 5,
    )

    c4 = from_word([1, 1, 3, 2])
    delta, following = c4[2] - c4[0], c4[3] - c4[1]
    term1, term2 = 3 * delta, (1 - 2**2) * (3 * c4[0] + 1)
    check.check(
        'switch cancellation defeats the truncated valuation rule',
        c4 == [F(x, 47) for x in (89, 157, 259, 103)]
        and min(c4) > 1
        and (term1, term2) == (F(510, 47), F(-942, 47))
        and term1 + term2 == 8 * following
        and (valuation(delta), valuation(term1), valuation(term2), valuation(following))
        == (0, 1, 1, 3),
    )
    small = from_word([1, 2, 5])
    check.check(
        'second cancellation witness reconstructed',
        small == [F(x, 229) for x in (23, 149, 169)]
        and valuation(small[2] - small[0]) == 0
        and valuation(small[0] - small[1]) == 2,
    )

    odometer = []
    for r in (3, 9, 27):
        cyc = from_word([2 * i + 1 for i in range(r)])
        exact_distances = all(
            valuation(cyc[(i + s) % r] - cyc[i]) == 1 + valuation(s)
            for i in range(r)
            for s in range(1, r)
        )
        vals = lead_valuations(cyc)
        bad = next(
            ((i, v) for i, v in enumerate(vals) if v is not None and v < 0), None
        )
        odometer.append((exact_distances, bad, vals))
    check.check(
        'isometric rational cycles need higher Newton conditions',
        all(row[0] for row in odometer)
        and [row[1] for row in odometer] == [None, (3, -1), (4, -1)]
        and odometer[1][2] == [0, 0, 1, -1, -2, -3, -5, -6, -7],
    )
    check.check(
        'least control delays and actual cardinal maps',
        [least_delay(cyc) for cyc in cycles]
        == [
            (1, True),
            (2, True),
            (1, True),
            (1, True),
            (6, True),
            (1, True),
            (1, True),
        ],
    )

    marker_ok = True
    for r in range(3, 13):
        b = 2
        while 2 ** (r - 1 + b) <= 3**r:
            b += 2
        cyc = from_word([1] * (r - 1) + [b])
        residues = list(map(residue, cyc))
        marker_ok &= (residues.count(1), residues.count(2)) == (1, r - 1)
        marker_ok &= r - 1 + b <= 2 * r
        marker_ok &= cyc[0] == F(3**r - 2**r, 2 ** (r - 1 + b) - 3**r)
        for n in range(1, r):
            vectors = [tuple(residues[(i - j) % r] for j in range(n)) for i in range(r)]
            functional = all(
                vectors[i] != vectors[j] or vectors[(i + 1) % r] == vectors[(j + 1) % r]
                for i in range(r)
                for j in range(i + 1, r)
            )
            marker_ok &= functional == (n == r - 1)
        marker_ok &= cardinal(
            [tuple(cyc[(i - j) % r] for j in range(r - 1)) for i in range(r)]
        )
        if r == 5:
            marker_ok &= min(cyc) == F(211, 13)
    check.check(
        'one-marker family requires r-1 coordinates, lengths 3 through 12', marker_ok
    )

    lift_ok = True
    base = cycles[1]
    for n in range(3, 9):
        modulus = 2**6 * 3**n
        start = base[0].numerator * pow(base[0].denominator, -1, modulus) % modulus
        path, actual = [F(start)], []
        for _ in words[1]:
            y, a = odd_step(path[-1])
            path.append(y)
            actual.append(a)
        lift_ok &= actual == words[1] and all(
            x.denominator == 1 and x > 0 for x in path
        )
        lift_ok &= all(valuation(path[i] - base[i % 3]) >= n for i in range(4))
        lift_ok &= path[0] != path[-1] and valuation(path[-1] - path[0]) >= n
        lift_ok &= (valuation(path[2] - path[1]), valuation(path[3] - path[2])) == (
            2,
            1,
        )
        if n == 3:
            lift_ok &= path == [695, 1043, 1565, 587]
    check.check('positive integer trajectory lifts close only modulo 3^N', lift_ok)

    integer_valued_ok = True
    for r in (5, 7, 10, 27):
        xs = list(range(1, r + 1))
        ys = [x + 1 - r * binomial_polynomial(x - 1, r - 1) for x in xs]
        integer_valued_ok &= ys == xs[1:] + xs[:1]
        integer_valued_ok &= any(not integral(c) for c in newton(xs, ys))
        integer_valued_ok &= all(
            (x + 1 - r * binomial_polynomial(x - 1, r - 1)).denominator == 1
            for x in range(-20, 51)
        )
    check.check(
        'integer-valued polynomial witnesses have excluded scalar periods',
        integer_valued_ok,
    )
    check.check(
        'integer-valued analytic map can expand',
        F(3**3 - 3, 3) == 8 and valuation(8) < valuation(3),
    )

    data = [affine_data(w, m, c) for w, (m, c, _) in zip(words, controls)]
    check.check(
        'denominator arithmetic uses the actual multiplier and offset',
        data[1] == (5, 19)
        and data[2] == (7, 5)
        and data[4] == (-139, -2363)
        and all(d == 3 and s % 3 == 0 for d, s in data[5:])
        and 19 * pow(2**5, -1, 5) % 5 == 2
        and 5 * pow(2**4, -1, 7) % 7 == 6,
    )
    denominators, congruences = [], []
    for n in range(1, 5):
        word = [1, 1, 3 + 2 * 3 ** (n - 1)]
        cyc = from_word(word)
        denominators.append(cyc[0].denominator)
        congruences.append(all(valuation(y - x) >= n for x, y in zip(base, cyc)))
    check.check(
        'bounded local precision permits different ordinary denominators',
        all(congruences) and denominators == [101, 2021, 8388581, 576460752303423461],
    )
    check.check(
        'two-prime pair spacing, all phase pairs on multiplier-three controls',
        [pair_spacing(cycles[i], words[i]) for i in (1, 2, 3, 4)]
        == [(3, 30), (1, 6), (1, 2), (9, 74)],
    )

    raw_ranks = []
    for alpha, beta, gamma in product(range(3), repeat=3):
        y = [alpha, alpha + 3 * beta, alpha + 3 * gamma]
        columns = []
        for k in range(3):
            powers = [x**k for x in y]
            columns.append(
                [
                    powers[0] % 3,
                    (powers[1] - powers[0]) // 3 % 3,
                    (powers[2] - powers[0]) // 3 % 3,
                ]
            )
        raw_ranks.append(rank3(list(zip(*columns))))
    check.check(
        '19/5 algebra generators and all residues modulo 3A',
        4 * (-4) - 10 * 6 == -76
        and valuation(-76) == 0
        and len(raw_ranks) == 27
        and max(raw_ranks) == 2,
    )
    split_ranks = []
    for r in (1, 2, 3, 4, 5, 7):
        split_ranks.append(
            max(
                rank3([[pow(x, k, 3) for k in range(r)] for x in y])
                for y in product(range(3), repeat=r)
            )
        )
    check.check(
        'single-generator ranks in split algebras modulo three',
        split_ranks == [1, 2, 3, 3, 3, 3],
    )
    algebra_cases = [*cycles, from_word([1, 1, 1, 1, 4]), c4]
    check.check(
        'full residue itineraries construct coordinate idempotents',
        [
            cardinal(
                [
                    tuple(cyc[(i + j) % len(cyc)] for j in range(len(cyc)))
                    for i in range(len(cyc))
                ]
            )
            for cyc in algebra_cases
        ]
        == [True, False, False, True, True, True, True, True, True]
        and min(algebra_cases[-2]) > 1
        and min(c4) > 1,
    )
    check.check(
        'normalization repairs the 19/5 labeling',
        newton([0, 1, 2], [1, 2, 0]) == [F(1), F(1), F(-3, 2)]
        and newton([0, 1, 2], base) == [F(19, 5), F(12, 5), F(3, 5)],
    )
    check.check(
        'proper stable algebra gives period four but no integral decoder',
        newton([0, 1, 3, 4], [1, 3, 4, 0]) == [F(1), F(2), F(-1, 2), F(-1, 4)]
        and newton([0, 1, 3, 4], c4) == [F(89, 47), F(68, 47), F(-17, 141), F(-95, 282)]
        and valuation(3) == 1
        and valuation(c4[2] - c4[0]) == 0,
    )

    other_prime_words = {
        5: [[2, 2, 3, 2, 1, 3], [2, 2, 2, 4, 2, 2, 2, 2], [2, 2, 2, 2, 1, 2, 2, 2]],
        7: [
            [1, 4, 3, 1, 1, 1, 3, 4],
            [1, 4, 2, 4, 2, 1, 1, 3, 1, 2],
            [4, 1, 1, 4, 1, 2, 4, 1, 1, 4, 4, 1],
        ],
    }
    check.check(
        'other-prime rational examples and the negative-offset control',
        all(
            interpolable(from_word(word), p)
            for p, ws in other_prime_words.items()
            for word in ws
        )
        and all(not interpolable(cycles[4], p) for p in (5, 7)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
