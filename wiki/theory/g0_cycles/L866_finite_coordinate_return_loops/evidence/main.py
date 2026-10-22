"""Reconstruct finite-coordinate return loops and exact rank witnesses.

The all-polynomial theorem is proved in _proof.md. These finite controls
exercise zero-center avoidance, endpoint parity, both valuations, modular
return, signed quotients, and every shortcut step of each retained witness.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def valuation(n, prime):
    """Return the valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def rational_valuation(x, prime):
    """Extend valuation to nonzero exact rationals."""
    return valuation(x.numerator, prime) - valuation(x.denominator, prime)


def evaluate(coefficients, x):
    """Evaluate coefficients in ascending degree order."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * x + coefficient
    return result


def affine(word):
    """Compose the shortcut branches without integer division."""
    p, q, c = 1, 1, 0
    for bit in word:
        if bit:
            p *= 3
            c = 3 * c + q
        q *= 2
    return p, q, c


def trajectory(checker, n, word, *, odd_end=True):
    """Check the proposed parity word against literal integer steps."""
    orbit = [n]
    for i, bit in enumerate(word):
        if not checker.check(f'parity at step {i}', n % 2 == bit):
            raise ValueError('proposed witness has a wrong parity')
        n = (3 * n + 1) // 2 if n % 2 else n // 2
        orbit.append(n)
    if odd_end:
        checker.check('odd endpoint', n % 2 == 1)
    checker.check(
        'climb cap two within the segment',
        all(word[i : i + 3] != (1, 1, 1) for i in range(len(word) - 2)),
    )
    return orbit


def raw_type(n):
    """Read a positive odd integer's run by literal iteration."""
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd entrance required')
    k, e = 0, 0
    while n % 2:
        n = (3 * n + 1) // 2
        k += 1
    while n % 2 == 0:
        n //= 2
        e += 1
    return (k, e), n


def three_free(n):
    """Remove exactly the power of three from an integer magnitude."""
    return abs(n) // 3 ** valuation(n, 3)


def witnesses(checker):
    """Check named local, equal-valuation and fixed-word failures."""
    w = (1, 1, 0) * 3 + (1, 0)
    cases = (
        (7163, 7651, (2, 6)),
        (187387, 200107, (2, 1)),
        (19553275, 20880379, (2, 1)),
    )
    for start, end, end_type in cases:
        orbit = trajectory(checker, start, w)
        checker.check(f'endpoint at {start}', orbit[-1] == end)
        checker.check(f'no descent at {start}', min(orbit[1:]) > start)
        checker.check(f'exact endpoint type at {start}', raw_type(end)[0] == end_type)
        if start != 7163:
            checker.check(
                f'3-free rank rises at {start}',
                three_free(end + 5) > three_free(start + 5),
            )
    checker.check(
        'first 3-free witness pins',
        (three_free(187387 + 5), three_free(200107 + 5)) == (62464, 66704),
    )
    checker.check(
        'both valuations fixed in the second witness',
        all(valuation(19553275 + 5, p) == valuation(20880379 + 5, p) for p in (2, 3)),
    )

    v = (1, 1, 0) * 4 + (1, 0)
    start = 81020403577900391419
    end = 103940448407092091899
    orbit = trajectory(checker, start, (w + v) * 2)
    checker.check('fixed-word return endpoint', orbit[len(w + v)] == end)
    checker.check(
        'fixed-word return stays above start', min(orbit[1 : len(w + v) + 1]) > start
    )
    old = 139 * start + 3767
    new = 139 * end + 3767
    checker.check(
        'fixed-word valuations return',
        (valuation(old, 2), valuation(old, 3), valuation(new, 2), valuation(new, 3))
        == (21, 8, 21, 8),
    )
    checker.check(
        'fixed-word rank rises',
        (three_free(old), three_free(new))
        == (1716481648731619328, 2202061016397774848),
    )
    p, q, c = affine(w + v)
    old_adaptive = (p - q) * start + c
    new_adaptive = (p - q) * end + c
    checker.check(
        'larger-word coordinate fixes this return',
        q * three_free(new_adaptive) == three_free(old_adaptive) and q == 2**25,
    )
    origin = 193616891
    merge_orbit = trajectory(checker, origin, w + v)
    first_end, merged_end = merge_orbit[len(w)], merge_orbit[-1]
    checker.check(
        'normalized merge endpoints',
        (first_end, merged_end) == (206757883, 248389615)
        and min(merge_orbit[1:]) > origin
        and origin % 3 == 2,
    )
    checker.check(
        'normalizing by the word denominator does not pay for merging',
        (three_free(first_end - origin), three_free(merged_end - origin))
        == (13140992, 54772724)
        and (three_free(139 * first_end + 3767), three_free((p - q) * merged_end + c))
        == (13140992, 54772724),
    )


def affine_order(p, q, c, modulus):
    """Compute the order in the finite affine permutation group."""
    if modulus == 1:
        return 1
    inverse = pow(q, -1, modulus)
    a, b = p * inverse % modulus, c * inverse % modulus
    aa, bb = 1, 0
    for order in range(1, modulus**2 + 1):
        aa, bb = a * aa % modulus, (a * bb + b) % modulus
        if aa == 1 and bb == 0:
            return order
    raise ValueError('affine permutation did not return within its group-size bound')


def polynomial_loops(checker, moduli):
    """Construct integer lifts, then independently inspect their orbits."""
    polynomials = ((5, 1), (3767, 139), (41071, 3299), (1, 1, 1), (5, -1), (-9,))
    repetitions = 3
    while True:
        word = (1, 1, 0) * repetitions + (1, 0)
        p, q, c = affine(word)
        center = Fraction(-c, p - q)
        if all(evaluate(coefficients, center) != 0 for coefficients in polynomials):
            break
        repetitions += 1
        if repetitions > 5:
            raise ValueError('the retained polynomial list has unexpected roots')
    checker.check('avoid both listed word centers', repetitions == 5)
    depths2 = tuple(
        rational_valuation(evaluate(coefficients, center), 2)
        for coefficients in polynomials
    )
    depths3 = tuple(
        rational_valuation(evaluate(coefficients, center), 3)
        for coefficients in polynomials
    )
    for modulus in moduli:
        a = valuation(modulus, 2) if modulus % 2 == 0 else 0
        b = valuation(modulus, 3) if modulus % 3 == 0 else 0
        coprime = modulus // (2**a * 3**b)
        order = affine_order(p, q, c, coprime)
        depth2 = a + 1 + max(depths2)
        depth3 = b + 1 + max(depths3)
        modulus2 = 2 ** (order * len(word) + depth2)
        modulus3 = 3**depth3
        residue2 = center.numerator * pow(center.denominator, -1, modulus2) % modulus2
        residue3 = center.numerator * pow(center.denominator, -1, modulus3) % modulus3
        start = residue2 + modulus2 * (
            (residue3 - residue2) * pow(modulus2, -1, modulus3) % modulus3
        )
        start += modulus2 * modulus3 * (1 + 10**6 // (modulus2 * modulus3))
        orbit = trajectory(checker, start, word * order)
        end = orbit[-1]
        checker.check(
            f'scale and non-descent modulo {modulus}',
            start > 10**6 and min(orbit[1:]) > start,
        )
        checker.check(
            f'entrance residue modulo {modulus}', (end - start) % modulus == 0
        )
        for index, (coefficients, depth_at_2, depth_at_3) in enumerate(
            zip(polynomials, depths2, depths3, strict=True)
        ):
            first, last = evaluate(coefficients, start), evaluate(coefficients, end)
            checker.check(
                f'binary depth {modulus}/{index}',
                first != 0
                and last != 0
                and valuation(first, 2) == valuation(last, 2) == depth_at_2,
            )
            checker.check(
                f'ternary depth {modulus}/{index}',
                valuation(first, 3) == valuation(last, 3) == depth_at_3,
            )
            divisor = 2**depth_at_2 * 3**depth_at_3
            checker.check(
                f'quotient label {modulus}/{index}',
                (last - first) % (modulus * divisor) == 0,
            )
            if len(coefficients) > 1:
                checker.check(
                    f'polynomial magnitude {modulus}/{index}',
                    abs(last) > abs(first),
                )
        for current in orbit[:: len(word)]:
            copies = 0
            while True:
                sigma, following = raw_type(current)
                if sigma != (2, 1):
                    break
                copies += 1
                current = following
                if copies > repetitions:
                    break
            checker.check(
                f'actual maximal A count modulo {modulus}', copies == repetitions
            )


def extra_prime_loops(checker):
    """Check additional primes, including a nonintegral center at five."""
    polynomials = ((5, 1), (3767, 139), (41071, 3299), (1, 1, 1), (5, -1), (-9,))
    word = (1, 1, 0) * 5 + (1, 0)
    p, q, c = affine(word)
    center = Fraction(-c, p - q)
    checker.check(
        'extra-prime control has a nonintegral center',
        rational_valuation(center, 5) < 0,
    )
    for extra_primes, modulus in (((5, 7), 1), ((5,), 16), ((139,), 3)):
        primes = (2, 3, *extra_primes)
        depths = {
            prime: tuple(
                rational_valuation(evaluate(coefficients, center), prime)
                if prime in (2, 3)
                else valuation(evaluate(coefficients, 0), prime)
                for coefficients in polynomials
            )
            for prime in primes
        }
        extra_modulus = 1
        for prime in extra_primes:
            extra_modulus *= prime ** (max(depths[prime]) + 1)
        a = valuation(modulus, 2) if modulus % 2 == 0 else 0
        b = valuation(modulus, 3) if modulus % 3 == 0 else 0
        coprime = modulus // (2**a * 3**b)
        order = affine_order(p, q, c, coprime * extra_modulus)
        modulus2 = 2 ** (order * len(word) + a + 1 + max(depths[2]))
        modulus3 = 3 ** (b + 1 + max(depths[3]))
        residue2 = center.numerator * pow(center.denominator, -1, modulus2) % modulus2
        residue3 = center.numerator * pow(center.denominator, -1, modulus3) % modulus3
        start = residue2 + modulus2 * (
            (residue3 - residue2) * pow(modulus2, -1, modulus3) % modulus3
        )
        period = modulus2 * modulus3
        start += period * (-start * pow(period, -1, extra_modulus) % extra_modulus)
        start += period * extra_modulus
        orbit = trajectory(checker, start, word * order)
        end = orbit[-1]
        checker.check(
            'extra-prime ascending actual return',
            min(orbit[1:]) > start and (end - start) % modulus == 0,
        )
        for index, coefficients in enumerate(polynomials):
            first, last = evaluate(coefficients, start), evaluate(coefficients, end)
            divisor = 1
            for prime in primes:
                exponent = depths[prime][index]
                checker.check(
                    'preserved extra-prime valuation',
                    valuation(first, prime) == valuation(last, prime) == exponent,
                )
                divisor *= prime**exponent
            checker.check(
                'full S-free quotient residue',
                (last - first) % (modulus * divisor) == 0,
            )
            if len(coefficients) > 1:
                checker.check(
                    'extra-prime polynomial magnitude', abs(last) > abs(first)
                )


def reset_families(checker, quick):
    """Check both the non-odd prefix boundary and exact reset families."""
    for copies in (1, 8) if quick else (1, 2, 8, 32):
        start = 8**copies * 7 - 5
        orbit = trajectory(checker, start, (1, 1, 0) * copies, odd_end=False)
        checker.check(
            'cap-only horizon family',
            min(orbit[1:]) > start
            and orbit[-1] == 9**copies * 7 - 5
            and orbit[-1] % 2 == 0,
        )
    parameters = ((3, 4), (3, 20)) if quick else ((3, 4), (3, 20), (5, 4), (11, 60))
    for copies, precision in parameters:
        modulus = 2 ** (precision + 2)
        quotient = (2 ** (precision + 1) - 1) * pow(9**copies, -1, modulus) % modulus
        if quotient % 3 == 0:
            quotient += modulus
        start = 2 ** (3 * copies + 1) * quotient - 5
        orbit = trajectory(checker, start, (1, 1, 0) * copies + (1, 0))
        end = orbit[-1]
        checker.check(
            'independent reset depths',
            valuation(start + 5, 2) == 3 * copies + 1
            and valuation(end + 5, 2) == precision,
        )
        checker.check(
            'reset ternary depths',
            valuation(start + 5, 3) == 0 and valuation(end + 5, 3) == 1,
        )
        checker.check(
            'reset is an actual A return',
            raw_type(end)[0] == (2, 1) and min(orbit[1:]) > start,
        )
    for copies in (5, 13) if quick else (5, 13, 21, 29):
        start = 2 ** (3 * copies + 1) * 7 - 5
        end = trajectory(checker, start, (1, 1, 0) * copies + (1, 0))[-1]
        checker.check(
            'fixed-depth unbounded-length family',
            valuation(end + 5, 2) == 4
            and valuation(start + 5, 3) == 0
            and valuation(end + 5, 3) == 1
            and end > start,
        )


def main():
    """Run the exact witnesses and finite construction controls."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    witnesses(checker)
    polynomial_loops(
        checker, (1, 10, 139) if args.quick else (1, 2, 3, 5, 7, 16, 27, 139, 120096)
    )
    extra_prime_loops(checker)
    reset_families(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
