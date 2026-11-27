"""Exact author evidence for L2787-L2790 and their finite coverage controls.

Run: uv run --no-sync python -O <this path>. Uses only standard-library
integer/rational arithmetic and the repository Checker. The default run
includes every declared finite cone test; --quick omits those enumerations
and shortens the ternary grid. No computation establishes ordinary coverage.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm

from tools import Checker, evidence_parser
from util.convolution import (
    Cone,
    bounded_cone,
    canonical,
    compositions,
    conductor,
    guards,
    inverse,
    literal,
    numerator,
    orbit,
    prefixes,
    primitive,
    require,
)

HIGH = (1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2, 1, 1, 1, 1, 3)
LOW = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)
BINARY = (1, 1, 2, 2, 1, 2, 2, 2)
BALANCED = (1, 2, 1, 2, 1, 2, 2, 2)


def witness(
    check,
    name,
    w,
    v,
    c,
    expected_beta,
    expected_guard,
    periods,
    denominators,
    maxima,
    expected_lam=None,
):
    cone = Cone(w)
    beta, lam, X, Y = cone.admit(v, c)
    if expected_beta is not None:
        check.check(name + ': coefficients', beta == tuple(map(Q, expected_beta)))
    sorted_gap, ordered_gap, _ = guards(w, v, c, beta)
    check.check(name + ': exact sorted guard', sorted_gap == expected_guard)
    check.check(
        name + ': primitive periods', (len(primitive(w)), len(primitive(v))) == periods
    )
    check.check(
        name + ': reduced denominators',
        (X[0].denominator, Y[0].denominator) == denominators,
    )
    check.check(name + ': actual maxima', (max(X), max(Y)) == maxima)
    if expected_lam is not None:
        check.check(name + ': full modular multiplier', lam == expected_lam)
    return beta, ordered_gap


def exact_witnesses(check):
    _, order = witness(
        check,
        'binary span 15',
        BINARY,
        BALANCED,
        (14, 11, 7, 12, 11, 0, 10, 15),
        (
            '1654305/8388608',
            '82117/1048576',
            '105185/524288',
            '755657/262144',
            '269419/65536',
            '396683/32768',
            '20073/2048',
            '986755/1024',
        ),
        Q(1984895, 1048576),
        (8, 8),
        (1631, 233),
        (Q(29887, 1631), Q(4201, 233)),
        1001,
    )
    check.check('binary ordered guard', order == Q(-4599275, 4194304))
    beta, _ = witness(
        check,
        'prime 186793 cancellation',
        (1,) * 12 + (2, 3, 7),
        (1, 2, 1, 2, 2) * 3,
        (0, 2, 0, 2, 0, 2, 0, 0, 3, 0, 2, 1, 0, 2, 1),
        None,
        Q(-993672743226191889256468042152551, 513484360136194921854113187199358),
        (15, 5),
        (2428309, 13),
        (Q(2188171493, 2428309), Q(557, 13)),
        1307551,
    )
    check.check('prime source strictly positive coefficients', min(beta) > 0)
    check.check(
        'prime source full coefficient denominator',
        lcm(*(b.denominator for b in beta)) == 256742180068097460927056593599679,
    )
    _, order = witness(
        check,
        'binary span 4',
        (2, 2, 2, 2, 2, 1),
        (1, 2, 2, 2, 1, 3),
        (3, 3, 1, 1, 4, 0),
        (Q(5, 64), 0, Q(3, 4), 0, 15, 68),
        Q(-41, 24),
        (6, 6),
        (1319, 1319),
        (Q(3367, 1319), Q(3691, 1319)),
        715,
    )
    check.check('span 4 ordered guard', order == Q(-103, 27))
    _, order = witness(
        check,
        'upward rational counterexample',
        (1, 2, 2),
        (1, 1, 3),
        (15, 3, 0),
        (Q(193131, 16777216), Q(11, 8), Q(2428309, 2097152)),
        Q(1350737, 524288),
        (3, 3),
        (5, 5),
        (Q(37, 5), Q(49, 5)),
    )
    check.check('upward counterexample ordered rejection', order == Q(4285359, 2097152))
    check.check(
        'forcing-five upward literal integer control',
        literal((1, 2, 2), forcing=5) == (23, 37, 29)
        and literal((1, 1, 3), forcing=5) == (19, 31, 49),
    )
    beta, _ = witness(
        check,
        'logarithmic matching exact witness',
        BINARY,
        BALANCED,
        (32, 4, 17, 13, 26, 10, 23, 19),
        None,
        Q(4267397699819, 8796093022208),
        (8, 8),
        (1631, 233),
        (Q(29887, 1631), Q(4201, 233)),
    )
    check.check(
        'logarithmic matching positive dyadic coefficients',
        min(beta) > 0 and all(b.denominator & (b.denominator - 1) == 0 for b in beta),
    )


def family_instance(B):
    w = (1,) + B + (2, 1, 3) + B + (2, 3)
    h, b, K, A = len(B) + 3, sum(B) + 6, len(w), sum(w)
    S = prefixes(w)
    carries = (2,) + (1,) * (h - 2) + (0,)
    carries *= 2
    beta = [Q(0)] * K
    beta[0], beta[1], beta[h] = Q(1), Q(8), Q(2**b)
    H = [None] * K
    for j, c in enumerate(carries):
        z = sum(a * Q(2) ** S(j - t) for t, a in enumerate(beta)) / 3**c
        require(
            z.numerator & (z.numerator - 1) == 0
            and z.denominator & (z.denominator - 1) == 0,
            'family row is a dyadic monomial',
        )
        power = z.numerator.bit_length() - z.denominator.bit_length()
        k = j - c
        require(H[k % K] is None, 'family label permutation')
        H[k % K] = power - (k // K) * A
    target = tuple(H[(i + 1) % K] + (A if i == K - 1 else 0) - H[i] for i in range(K))
    require(
        min(target) >= 1 and sum(target) == A, 'family target positivity and counts'
    )
    require(primitive(w) == w, 'family primitive source')
    X, Y = literal(w), literal(target)
    D = abs(conductor(w))
    require(numerator(target) % gcd(D, numerator(w)) == 0, 'family full conductor')
    for j, c in enumerate(carries):
        raw = [a * Q(2) ** S(j - t) for t, a in enumerate(beta)]
        average = sum(a * X[(j - t) % K] for t, a in enumerate(raw)) / sum(raw)
        correction = Q(1, 2) if c == 0 else Q(-2, 9) if c == 2 else Q(0)
        require(Y[(j - c) % K] == average + correction, 'family exact crossing row')
        if conductor(w) > 0 and max(X) > 5 and c == 0:
            require(Y[j] <= (7 * max(X) + 5) / 8, 'family special peak bound')
    if conductor(w) > 0 and max(X) > 5:
        require(max(Y) < max(X), 'qualified family strict maximum')
    return w, target, X, Y


def ternary_family(check, quick):
    count = 0
    for n in range(5 if quick else 10):
        for B in product((1, 3), repeat=n):
            family_instance(B)
            count += 1
    check.check(
        'all declared ternary family parameters', count == (31 if quick else 1023)
    )
    w, v, X, Y = family_instance((1,))
    check.check(
        'ternary small words and maxima',
        v == (1, 2, 1, 2, 2, 2, 1, 3)
        and (max(X), max(Y)) == (Q(54467, 9823), Q(41183, 9823)),
    )
    matrix = [[2 ** sum((w + w)[t : t + i]) for t in range(8)] for i in range(8)]
    rhs = [2 ** sum(v[:i]) for i in range(8)]
    inv = inverse(matrix)
    alpha = tuple(sum(a * b for a, b in zip(row, rhs)) for row in inv)
    check.check(
        'unique synchronous mixture has negative entries',
        alpha
        == (
            Q(-86, 93),
            Q(29, 31),
            Q(-16, 31),
            Q(23, 31),
            Q(-37, 93),
            Q(29, 31),
            Q(-16, 31),
            Q(23, 31),
        ),
    )
    check.check(
        'unique synchronous mixture solves every row',
        all(sum(a * b for a, b in zip(row, alpha)) == x for row, x in zip(matrix, rhs)),
    )
    B = tuple(1 + 2 * (7 * (j + 1) // 26 - 7 * j // 26) for j in range(26))
    w, v, X, Y = family_instance(B)
    q = 241631459895276264674893207
    check.check(
        'large family primitive counts',
        (len(primitive(w)), len(primitive(v)), sum(w)) == (58, 58, 92),
    )
    check.check(
        'large family exact extrema',
        (min(X), max(X), min(Y), max(Y))
        == (
            Q(25615945963939676243038666121, q),
            Q(287061582507910793547422371835, q),
            Q(29917896783149531203585305785, q),
            Q(223160562812802365175418403063, q),
        ),
    )


def target_and_native_controls(check):
    s = (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1)
    js = (1, 1, 0, 3, 1, 3, 2, 2, 2, 3, 3, 2, 2, 2, 2, 1, 0)
    w = tuple(e for n in s for e in (1,) * n + (2, 2))
    v = tuple(e for n, j in zip(s, js) for e in (1,) * j + (3,) + (1,) * (n + 1 - j))
    X, Y = literal(w), literal(v)
    q = 99230961571191723127
    check.check(
        'period 58 target primitive and conductor data',
        (len(primitive(w)), len(primitive(v)), sum(w), sum(v)) == (58, 58, 92, 92)
        and X[0].denominator == Y[0].denominator == q
        and gcd(conductor(w), numerator(w)) == 2435041,
    )
    check.check(
        'period 58 universal ordered-guard obstruction',
        max(Y) - max(X) - 2 * 57 == Q(4777985722575116549766, q) > 2,
    )
    check.check(
        'period 58 rational source minimum',
        min(X) == Q(15234940056089100658945, q) > 153,
    )
    for word, multiplier, forcing, minimum, maximum in (
        ((1, 2), 3, -1, 5, 7),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 17, 91),
        ((1, 1, 5), 5, 1, 13, 83),
        ((1, 3, 3), 5, 1, 17, 43),
        (HIGH, 3, 5, 347, 3397),
        (LOW, 3, 5, 187, 2773),
    ):
        values = literal(word, multiplier, forcing)
        check.check(
            'ordinary control ' + str((multiplier, forcing, minimum)),
            all(x.denominator == 1 for x in values)
            and (min(values), max(values)) == (minimum, maximum),
        )
        if forcing == -1:
            check.check(
                'negative unit reflection ' + str(minimum),
                literal(word, multiplier, 1) == tuple(-x for x in values),
            )
    beta, _, _, _ = Cone((1, 1, 5), 5).admit((1, 3, 3), (0, 0, 0))
    check.check(
        'multiplier-five larger-to-smaller construction', beta == (Q(4, 5), 0, Q(64, 5))
    )
    necklaces = {
        canonical(w): max(literal(w, 5))
        for w in compositions(7, 3)
        if orbit(w, 5)[0].denominator == 1
    }
    check.check(
        'second necklace need not be a smaller one',
        necklaces == {(1, 1, 5): 83, (1, 3, 3): 43},
    )
    terms = (729, 486, 324, 216, 288, 192, 128)
    check.check(
        'minus-17 complete cancellation but no proper zero subset',
        sum(terms) == 17 * 139
        and all(
            sum(terms[j] for j in range(7) if mask & (1 << j)) % 139
            for mask in range(1, 127)
        ),
    )
    beta, _, _, _ = Cone((3, 1, 1)).admit((2, 2, 1), (0, 0, 0))
    check.check(
        'nonmonomial synchronous transport exists', beta == (Q(1, 3), Q(4, 3), 0)
    )
    X, Y = orbit(HIGH), orbit(LOW)
    i, j = X.index(min(X)), Y.index(min(Y))
    w, v = HIGH[i:] + HIGH[:i], LOW[j:] + LOW[:j]
    X, Y = orbit(w), orbit(v)
    a, b = Q(1, 16), Q(529, 16)
    start = (a, b)
    for e, f, x, y in zip(w, v, X, Y):
        require(a * x + b == y and (y - b) / a == x, 'affine state and inverse')
        an, bn = a * Q(2) ** (e - f), (3 * b + 1 - a) / 2**f
        require(
            3 * a / 2**f == an * 3 / 2**e and (3 * b + 1) / 2**f == an / 2**e + bn,
            'closed affine-state identity',
        )
        require(
            all(q.denominator & (q.denominator - 1) == 0 for q in (a, b)),
            'dyadic state coefficients',
        )
        a, b = an, bn
    check.check(
        'period 17 source-conditioned dyadic dictionary closes', (a, b) == start
    )
    source = (1,) * 12 + (2, 3, 7)
    bits = tuple(bit for e in source for bit in (1,) + (0,) * (e - 1))
    ones = [j for j, bit in enumerate(bits) if bit == 0]
    complement = tuple(
        (ones[(j + 1) % len(ones)] - i) % len(bits) for j, i in enumerate(ones)
    )
    expected = (2, 1, 2, 1, 1, 1, 1, 1, 14)
    check.check(
        'complement introduces a new conductor',
        canonical(complement) == canonical(expected)
        and literal(complement)[0].denominator == 16757533,
    )
    check.check(
        'minus-five complement loses positive integer closure',
        literal((3,), forcing=-1) == (Q(-1, 5),),
    )


def complete_cones(check):
    for cap, expected in ((3, 616), (4, 1776), (5, 4784), (6, 11560), (8, 54768)):
        result = bounded_cone(BINARY, compositions(13, 8), cap)
        check.check(
            'complete binary cone cap ' + str(cap), result == (784, expected, 0, 0)
        )
    for cap, expected in ((3, 0), (4, 374)):
        result = bounded_cone(HIGH, (LOW[i:] + LOW[:i] for i in range(17)), cap)
        check.check('period 17 pair cap ' + str(cap), result == (17, expected, 0, 0))
    for w, m, expected in (
        ((1, 2), 3, (0, 0, 0, 0)),
        ((1, 1, 1, 2, 1, 1, 4), 3, (203, 351827, 30149, 0)),
        ((1, 3, 3), 5, (12, 405, 405, 0)),
    ):
        check.check(
            'complete least control cap 8 ' + str((w, m)),
            bounded_cone(w, compositions(sum(w), len(w)), 8, m) == expected,
        )
    source_counts = []
    for K in range(3, 10):
        seen = set()
        for twos in range(1, K):
            if 2 ** (K + twos) <= 3**K:
                continue
            for ix in combinations(range(K), twos):
                w = tuple(1 + int(j in ix) for j in range(K))
                key = canonical(w)
                if key in seen or primitive(w) != w:
                    continue
                seen.add(key)
                result = bounded_cone(w, compositions(sum(w), K), 3)
                require(result[2:] == (0, 0), 'primitive binary cap-3 countertest')
        source_counts.append(len(seen))
    check.check(
        'all 37 primitive positive binary necklaces at cap 3',
        source_counts == [1, 1, 3, 3, 4, 11, 14],
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    exact_witnesses(check)
    ternary_family(check, args.quick)
    target_and_native_controls(check)
    if args.quick:
        print(
            'QUICK: omits all complete cone enumerations; family lengths only 0 through 4'
        )
    else:
        complete_cones(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
