"""Exact finite controls for the whole-conductor moment and jet attempts.

Run from the repository root:
uv run --no-sync python
wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/evidence/main.py

The full deterministic run uses integers, fractions and exact SymPy polynomial
arithmetic, takes under a minute, and uses the repository Checker. It checks
balanced witnesses on all positive words with 1 <= K <= 5 and K < A <= 2K;
degree-two and degree-three moment compression on the named controls; exact
scalar and bivariate jet determinants; and six literal primitive large-gcd
words through K=5952. It also checks shifted-resultant and integer-interpolation
identities and a modular-branch countercontrol at K=24960. No full large
resultant is constructed: its comparison uses the separately proved spacing
bound and exact integer inequalities. Cofactor controls retain original
denominators, signed gaps, basis indices, cyclic resultants and the exact
vanishing-component factorization through degree 432. No assertion is proved
by extrapolation. Affine trace controls also reconstruct a 777-step rational
word, compare independent finite permutation and affine calculations, and
check exact bases of the conditional tail and norm-obstruction bounds.
Integral splitting, selected tensor minors and signed conductor traces retain
all original denominators and include independent cyclotomic phase reduction.
Full-carrier division includes exact finite-field and nilpotent arithmetic,
marked annihilators, and globally integral norm certificates. Literal
coprime-denominator controls reach K=31104 with every coordinate retained.
Affine saturation controls retain every invariant factor. Complete-carrier
interpolation compares literal ring determinants, full norms, failed nonlinear
factorial division and a globally integral scalar repair.
Ramified substitutions and their two-cut repair retain original quotients,
first-layer residues, exact complete norms and rational denominator controls.
The general proofs and the still-open integral estimate are on the owner pages.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator, Sequence
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb, gcd, isqrt, lcm, prod

from util.affine_trace import check_affine_trace, check_unit_forcing
from util.auxiliary_points import check_auxiliary_points
from util.cofactor import check_cofactors
from util.divided_calculus import check_divided_calculus
from util.integral_cancellation import check_integral_cancellation
from util.ramified_substitution import check_ramified_substitution
from util.shifted_resultants import check_shifted_resultants

from tools import Checker, evidence_parser

WordData = tuple[int, int, int, int, list[int], list[int], list[int]]
Scalar = int | Fraction
Jet = dict[tuple[int, int], int]


def word_data(word: tuple[int, ...]) -> WordData:
    """Literal numerator, prefixes, and normalized balanced coefficients."""
    K, A = len(word), sum(word)
    E = rho = 0
    prefixes = []
    for e in word:
        prefixes.append(E)
        rho = 3 * rho + 2**E
        E += e
    f = [A * q // K for q in range(K + 1)]
    b = [prefixes[K - 1 - q] + f[q] for q in range(K)]
    c = [value - min(b) for value in b]
    return K, A, 2**A - 3**K, rho, prefixes, f, c


def balanced_matrix(f: list[int]) -> list[list[int]]:
    """Construct multiplication by h in the balanced basis."""
    K = len(f) - 1
    matrix = [[3 * (i == j) for j in range(K)] for i in range(K)]
    for q in range(K):
        matrix[(q + 1) % K][q] -= 2 ** (f[q + 1] - f[q])
    return matrix


def candidate(word: tuple[int, ...], data: WordData) -> list[Fraction]:
    """Recover the balanced witness from the literal affine candidate."""
    K, _, delta, rho, _, _, c = data
    value = Fraction(rho, delta)
    orbit = []
    for e in word:
        orbit.append(value)
        value = (3 * value + 1) / 2**e
    if value != orbit[0]:
        raise ValueError('The literal rational candidate did not close.')
    return [-(2 ** c[q]) * orbit[K - 1 - q] for q in range(K)]


def determinant(matrix: Sequence[Sequence[int]]) -> int:
    """Fraction-free elimination, including singular control matrices."""
    work = [list(row) for row in matrix]
    n = len(work)
    if n == 1:
        return work[0][0]
    sign = previous = 1
    for col in range(n - 1):
        pivot_row = next((row for row in range(col, n) if work[row][col]), None)
        if pivot_row is None:
            return 0
        if pivot_row != col:
            work[col], work[pivot_row] = work[pivot_row], work[col]
            sign = -sign
        pivot = work[col][col]
        for row in range(col + 1, n):
            for j in range(col + 1, n):
                numerator = work[row][j] * pivot - work[row][col] * work[col][j]
                quotient, remainder = divmod(numerator, previous)
                if remainder:
                    raise ValueError('Fraction-free division was not exact.')
                work[row][j] = quotient
            work[row][col] = 0
        previous = pivot
    return sign * work[-1][-1]


def inverse(matrix: Sequence[Sequence[int]]) -> list[list[Fraction]]:
    """Invert a small integer matrix by rational row reduction."""
    n = len(matrix)
    work = [
        [Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for col in range(n):
        pivot_row = next(row for row in range(col, n) if work[row][col])
        work[col], work[pivot_row] = work[pivot_row], work[col]
        pivot = work[col][col]
        work[col] = [x / pivot for x in work[col]]
        for row in range(n):
            if row != col:
                factor = work[row][col]
                work[row] = [
                    x - factor * y for x, y in zip(work[row], work[col], strict=True)
                ]
    return [row[n:] for row in work]


def symmetric(
    matrix: Sequence[Sequence[Scalar]], degree: int
) -> tuple[list[tuple[int, ...]], list[list[Scalar]]]:
    """Direct polynomial expansion in the ordinary monomial basis."""
    K = len(matrix)
    indices = list(combinations_with_replacement(range(K), degree))
    positions = {alpha: i for i, alpha in enumerate(indices)}
    result = []
    for alpha in indices:
        polynomial = {(): 1}
        for i in alpha:
            expanded = defaultdict(Fraction)
            for monomial, value in polynomial.items():
                for j, coefficient in enumerate(matrix[i]):
                    if coefficient:
                        expanded[tuple(sorted((*monomial, j)))] += value * coefficient
            polynomial = expanded
        row = [0] * len(indices)
        for monomial, value in polynomial.items():
            row[positions[monomial]] = value
        result.append(row)
    return indices, result


def words(K: int, A: int) -> Iterator[tuple[int, ...]]:
    """Enumerate all positive compositions in one cell."""
    for cuts in combinations(range(1, A), K - 1):
        boundaries = (0, *cuts, A)
        yield tuple(boundaries[j + 1] - boundaries[j] for j in range(K))


def primitive(word: tuple[int, ...]) -> bool:
    """Test all possible proper periods of a literal word."""
    n = len(word)
    divisors = set()
    for k in range(1, isqrt(n) + 1):
        if n % k == 0:
            divisors.update((k, n // k))
    return all(word != word[:k] * (n // k) for k in divisors if k < n)


def jet_product(left: Jet, right: Jet, degree: int) -> Jet:
    """Multiply bivariate Taylor series with a total-degree cutoff."""
    result = defaultdict(int)
    for (i, j), a in left.items():
        for (r, s), b in right.items():
            if i + j + r + s <= degree:
                result[i + r, j + s] += a * b
    return dict(result)


def jet_power(jet: Jet, exponent: int, degree: int) -> Jet:
    """Power a Taylor series using exact truncated products."""
    result = {(0, 0): 1}
    for _ in range(exponent):
        result = jet_product(result, jet, degree)
    return result


def bivariate_jets(data: WordData, degree: int) -> tuple[list[list[int]], int]:
    """Construct the full two-variable Hasse-jet matrix."""
    K, A, _, _, prefixes, _, _ = data
    indices = [(i, total - i) for total in range(degree + 1) for i in range(total + 1)]
    F, P = {}, {}
    for i, j in indices:
        F[i, j] = (comb(A, i) * 2 ** (A - i) if j == 0 and i <= A else 0) - (
            comb(K, j) * 3 ** (K - j) if i == 0 and j <= K else 0
        )
        P[i, j] = sum(
            comb(E, i) * comb(K - 1 - r, j) * 2 ** (E - i) * 3 ** (K - 1 - r - j)
            for r, E in enumerate(prefixes)
            if i <= E and j <= K - 1 - r
        )
    columns = [
        jet_product(jet_power(F, i, degree), jet_power(P, j, degree), degree)
        for i, j in indices
    ]
    matrix = [[column.get(alpha, 0) for column in columns] for alpha in indices]
    jacobian = F[1, 0] * P[0, 1] - F[0, 1] * P[1, 0]
    return matrix, jacobian


def scalar_jets(data: WordData, degree: int) -> tuple[list[list[int]], int, int]:
    """Construct the powered scalar Hasse-jet matrix."""
    K, A, _, _, prefixes, _, _ = data
    F = {(j, 0): comb(K, j) * 3 ** (K - j) for j in range(min(K, degree - 1) + 1)}
    F[0, 0] -= 2**A
    P = {
        (j, 0): sum(
            comb(K - 1 - r, j) * 2**E * 3 ** (K - 1 - r - j)
            for r, E in enumerate(prefixes)
            if j <= K - 1 - r
        )
        for j in range(degree)
    }
    columns = [
        jet_product(
            jet_power(F, degree - j, degree - 1),
            jet_power(P, j, degree - 1),
            degree - 1,
        )
        for j in range(degree)
    ]
    matrix = [[column.get((i, 0), 0) for column in columns] for i in range(degree)]
    bracket = F[0, 0] * P.get((1, 0), 0) - F.get((1, 0), 0) * P[0, 0]
    return matrix, F[0, 0], bracket


def decorated_word(p: int, q: int) -> tuple[tuple[int, ...], list[int]]:
    """Construct the primitive two-period decoration."""
    d = 2 * p * q
    bits = [
        int((j % 2 == 0 and j // 2 % p == 0) or (j % 2 == 1 and (j - 1) // 2 % q == 0))
        for j in range(d)
    ]
    word = tuple(e for j in range(d) for e in (2, 1, 2 + bits[(j + 1) % d] - bits[j]))
    return word, bits


def check_balanced(checker: Checker) -> None:
    """Check all words in the stated small-cell domain."""
    determinant_ok = witness_ok = denominator_ok = height_ok = valuation_ok = True
    spread_ok = True
    count = 0
    for K in range(1, 6):
        for A in range(K + 1, 2 * K + 1):
            f = [A * q // K for q in range(K + 1)]
            matrix = balanced_matrix(f)
            determinant_ok &= determinant(matrix) == -(2**A - 3**K)
            for word in words(K, A):
                data = word_data(word)
                _, _, delta, rho, _, _, c = data
                gamma = candidate(word, data)
                spread_ok &= max(c) <= A - K
                witness_ok &= all(
                    sum(a * x for a, x in zip(row, gamma, strict=True)) == 2 ** c[i]
                    for i, row in enumerate(matrix)
                )
                denominator_ok &= lcm(*(x.denominator for x in gamma)) == abs(
                    delta
                ) // gcd(delta, rho)
                valuation_ok &= all(
                    (x / 2**v).numerator % 2 != 0 and (x / 2**v).denominator % 2 != 0
                    for x, v in zip(gamma, c, strict=True)
                )
                if delta > 0:
                    height_ok &= all(x < 0 for x in gamma) and max(map(abs, gamma)) < (
                        Fraction(2, 3) * K * Fraction(2**A, delta) * 2 ** max(c)
                    )
                else:
                    height_ok &= all(x > 0 for x in gamma)
                count += 1
    expected = sum(
        comb(A - 1, K - 1) for K in range(1, 6) for A in range(K + 1, 2 * K + 1)
    )
    checker.check('complete bounded-word coverage', count == expected == 345)
    checker.check('balanced full-conductor determinant', determinant_ok)
    checker.check('literal rational candidate solves balanced equations', witness_ok)
    checker.check('original gcd gives the exact witness denominator', denominator_ok)
    checker.check('all coefficient valuations are retained', valuation_ok)
    checker.check('balanced spread is at most A-K on all 345 words', spread_ok)
    checker.check('witness signs and qualified-free real bound', height_ok)


def check_moments(checker: Checker) -> None:
    """Check explicit moment equations and compressed denominators."""
    controls = (
        ('noncoprime', (1, 1, 1, 2, 1, 4), 295, 5, 2, (2, 3), True),
        ('near trivial', (1,) + (2,) * 7, 26207, 1, 1, (2,), True),
        ('minus', (1, 1, 1, 2, 1, 1, 4), -139, 139, 2, (2, 3), True),
        ('trivial', (2,), 1, 1, 0, (2, 3), False),
        ('repetition', (2,) * 5, 781, 781, 0, (2, 3), False),
    )
    equations = dimensions = denominators = compressed_denominators = bounds = True
    for (
        label,
        word,
        expected_delta,
        expected_g,
        expected_W,
        degrees,
        full_den,
    ) in controls:
        data = word_data(word)
        K, _, delta, rho, _, f, c = data
        matrix = balanced_matrix(f)
        gamma = candidate(word, data)
        checker.check(
            label + ': exact input identity',
            delta == expected_delta
            and gcd(delta, rho) == expected_g
            and max(c) == expected_W,
        )
        for degree in degrees:
            indices, Q = symmetric(matrix, degree)
            _, Qi = symmetric(inverse(matrix), degree)
            sums = [sum(c[i] for i in alpha) for alpha in indices]
            support = sorted(set(sums))
            moments = [prod(gamma[i] for i in alpha) for alpha in indices]
            dimensions &= (
                len(indices) == comb(K + degree - 1, degree)
                and len(support) == degree * expected_W + 1
            )
            equations &= all(
                sum(a * x for a, x in zip(row, moments, strict=True)) == 2**s
                for row, s in zip(Q, sums, strict=True)
            )
            bounds &= max(sum(map(abs, row)) for row in Q) <= 7**degree
            denominators &= (
                lcm(*(x.denominator for x in moments))
                == (abs(delta) // expected_g) ** degree
            )
            compressed = [
                sum(row[j] for j, value in enumerate(sums) if value == s)
                for row in Qi
                for s in support
            ]
            expected = abs(delta) ** degree if full_den else 1
            compressed_denominators &= (
                lcm(*(x.denominator for x in compressed)) == expected
            )
    checker.check('moment rank and grouped exponent counts', dimensions)
    checker.check('expanded pure-moment equations', equations)
    checker.check('degree-dependent coefficient bound', bounds)
    checker.check(
        'pure moments retain exactly the powered original denominator', denominators
    )
    checker.check(
        'compressed inverse retains full conductor powers at controls',
        compressed_denominators,
    )

    det_ok = True
    for K, A in ((1, 2), (2, 3), (3, 5), (4, 7)):
        matrix = balanced_matrix([A * q // K for q in range(K + 1)])
        for degree in (2, 3):
            _, Q = symmetric(matrix, degree)
            integer_Q = [[int(x) for x in row] for row in Q]
            det_ok &= determinant(integer_Q) == (3**K - 2**A) ** comb(
                K + degree - 1, degree - 1
            )
    checker.check('symmetric determinant on the specified small cells', det_ok)


def check_jets(checker: Checker) -> None:
    """Test both determinant identities and arithmetic-transfer failures."""
    scalar_ok = bivariate_ok = True
    jacobians = []
    for word in (
        (1, 1, 1, 2, 1, 4),
        (1, 1, 1, 2, 1, 1, 4),
        (1,) + (2,) * 7,
        (2,),
        (2,) * 5,
    ):
        data = word_data(word)
        for degree in (2, 3, 4):
            matrix, F0, bracket = scalar_jets(data, degree)
            scalar_ok &= determinant(matrix) == (
                F0**degree * bracket ** (degree * (degree - 1) // 2)
            )
        for degree in (2, 3):
            matrix, jacobian = bivariate_jets(data, degree)
            bivariate_ok &= determinant(matrix) == jacobian ** comb(degree + 2, 3)
        jacobians.append((gcd(data[2], data[3]), jacobian))
    checker.check('scalar powered-jet determinant identity', scalar_ok)
    checker.check('full bivariate-jet Jacobian identity', bivariate_ok)
    checker.check(
        'arithmetic multiplicity fails at original moduli 5 and 139',
        jacobians[0] == (5, 5204962)
        and jacobians[1] == (139, 49175813)
        and all(gcd(g, jacobian) == 1 for g, jacobian in jacobians[:2]),
    )
    checker.check(
        'trivial and repeated-word jet exceptions',
        jacobians[3] == (1, 0)
        and jacobians[4] == (781, 2733500)
        and gcd(*jacobians[4]) == 781,
    )


def check_families(checker: Checker) -> None:
    """Reconstruct the rational and trivial family controls."""
    near_ok = repeat_ok = True
    for K in range(8, 25):
        data = word_data((1,) + (2,) * (K - 1))
        _, A, delta, rho, _, _, c = data
        near_ok &= (
            A == 2 * K - 1
            and delta == 2 * 4 ** (K - 1) - 3**K
            and rho == 2 * 4 ** (K - 1) - 3 ** (K - 1)
            and gcd(delta, rho) == 1
            and max(c) == 1
        )
    for K in range(1, 25):
        data = word_data((2,) * K)
        _, _, delta, rho, _, _, c = data
        repeat_ok &= (
            rho == delta == 4**K - 3**K
            and max(c) == 0
            and candidate((2,) * K, data) == [Fraction(-1)] * K
        )
    checker.check('near-trivial rational family remains at original gcd one', near_ok)
    checker.check('actual trivial cycle and its repetitions', repeat_ok)

    samples = ((8, 9), (9, 10), (11, 12), (15, 16), (19, 20), (31, 32))
    structure = formula = divisor = nonintegral = spread = height = size = True
    first_identity = None
    for p, q in samples:
        word, bits = decorated_word(p, q)
        data = word_data(word)
        K, A, delta, rho, _, _, c = data
        Fp, Fq = 32 ** (2 * p) - 27 ** (2 * p), 32 ** (2 * q) - 27 ** (2 * q)
        L = Fp * Fq // 295
        g = gcd(delta, rho)
        quotient = Fraction(29, 2) * (
            Fraction(1, 5)
            + Fraction(27 ** (2 * p - 1), Fp)
            + Fraction(32 * 27 ** (2 * q - 2), Fq)
        )
        structure &= (
            gcd(p, q) == 1
            and primitive(word)
            and all(e >= 1 for e in word)
            and (6 * p * q, 10 * p * q) == (K, A)
            and K < A < 2 * K
        )
        formula &= quotient == Fraction(rho, delta)
        divisor &= (
            gcd(Fp, Fq) == 295
            and delta % L == 0
            and g % (delta // L) == 0
            and delta // g <= L
        )
        nonintegral &= Fraction(29, 10) < quotient < 3 and quotient.denominator > 1
        expected_c = [b for b in reversed(bits) for _ in range(3)]
        spread &= c == expected_c and set(c) == {0, 1}
        gamma = candidate(word, data)
        height &= all(-24 < x < 0 for x in gamma)
        size &= (
            delta > 2 ** (A - 1)
            and 2 ** (10 * (p + q)) > L * 295
            and g > 2 ** (A - 10 * (p + q) - 1)
            and lcm(*(x.denominator for x in gamma)) == delta // g
        )
        if first_identity is None:
            first_identity = quotient
    checker.check('six literal large-gcd words are positive and primitive', structure)
    checker.check('literal numerators equal the geometric formula', formula)
    checker.check('large divisor is retained inside the original gcd', divisor)
    checker.check('all large-gcd controls remain nonintegral', nonintegral)
    checker.check('two normalized coefficient values in every basis position', spread)
    checker.check('uniform real witness bound on the large-gcd controls', height)
    checker.check('explicit conductor and denominator size bounds', size)
    checker.check(
        'named first witness prevents a shifted decoration',
        first_identity
        == Fraction(
            13408908658847445211138868127473666687614361537351,
            4515834854814978818284907386967902161224209195135,
        ),
    )
    wrong_word = (2, 1, 2) * (2 * 8 * 9)
    checker.check(
        'mutation: deleting the decoration loses primitivity and changes the quotient',
        not primitive(wrong_word)
        and Fraction(word_data(wrong_word)[3], word_data(wrong_word)[2])
        != first_identity,
    )


def main() -> int:
    """Run all finite author checks and propagate their verdict."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_balanced(checker)
    check_moments(checker)
    check_jets(checker)
    check_families(checker)
    check_shifted_resultants(checker)
    check_cofactors(checker)
    check_unit_forcing(checker)
    check_affine_trace(checker)
    check_integral_cancellation(checker)
    check_divided_calculus(checker)
    check_auxiliary_points(checker)
    check_ramified_substitution(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
