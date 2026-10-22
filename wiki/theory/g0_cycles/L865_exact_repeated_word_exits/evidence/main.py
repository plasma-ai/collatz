"""Check L865 against literal trajectories and signed cyclic controls.

The default domains and limitations are in the adjacent evidence index.
All tests use exact arithmetic and explicit checks, including under -O.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def valuation(n, prime):
    """Return the finite valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def step(n):
    """Take one literal integer shortcut step."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def literal_word(n, word):
    """Return the endpoint only when the entire word and odd end hold."""
    for bit in word:
        if n % 2 != bit:
            return None
        n = step(n)
    return n if n % 2 else None


def affine(word):
    """Compose the formal maps with a common power-of-two denominator."""
    p, q, c = 1, 1, 0
    for bit in word:
        if bit:
            p *= 3
            c = 3 * c + q
        q *= 2
    return p, q, c


def run(n):
    """Read an exact run from literal steps, independent of its formula."""
    if n % 2 == 0 or n == -1:
        raise ValueError('a finite odd climb is required')
    k, e = 0, 0
    while n % 2:
        n = step(n)
        k += 1
    while n % 2 == 0:
        n = step(n)
        e += 1
    return (k, e), n


def coefficients(sigma):
    """Return d and c for a raw type."""
    k, e = sigma
    return 3**k - 2 ** (k + e), 3**k - 2**k


def word_grid(checker, max_length):
    """Compare the exact maximal count with the first failed copy."""
    count = 0
    for length in range(2, max_length + 1):
        for interior in product((0, 1), repeat=length - 2):
            word = (1, *interior, 0)
            p, q, c = affine(word)
            d = p - q
            for n in range(-63, 64, 2):
                coordinate = d * n + c
                if coordinate == 0:
                    checker.check(
                        f'zero word {word} at {n}', literal_word(n, word * 2) == n
                    )
                else:
                    copies = (valuation(coordinate, 2) - 1) // length
                    end = literal_word(n, word * copies)
                    good = (
                        end is not None and literal_word(n, word * (copies + 1)) is None
                    )
                    if end is not None:
                        good = (
                            good and (d * end + c) * q**copies == p**copies * coordinate
                        )
                        good = good and 1 <= valuation(d * end + c, 2) <= length
                    checker.check(f'word {word} at {n}', good)
                    if n > 0 and copies:
                        checker.check(
                            'positive size restriction',
                            2 ** (length * copies + 1) < 3**length * (n + 1),
                        )
                count += 1
    checker.check('complete word grid', count == 64 * (2 ** (max_length - 1) - 1))
    # One missing endpoint bit permits a longer even descent.
    checker.check(
        'trailing equality costs a bit',
        literal_word(5, (1, 0)) is None and step(step(5)) == 4,
    )


def run_grid(checker, maximum):
    """Check maximal repetition and the actual next-type guard."""
    nonzero = 0
    for n in range(1, maximum + 1, 2):
        sigma, _ = run(n)
        d, c = coefficients(sigma)
        coordinate = d * n + c
        if coordinate == 0:
            checker.check('positive zero control in finite grid', n == 1)
            continue
        copies = (valuation(coordinate, 2) - 1) // sum(sigma)
        end = n
        good = copies >= 1
        for _ in range(copies):
            observed, end = run(end)
            good = good and observed == sigma
        tau, _ = run(end)
        dd, cc = coefficients(tau)
        determinant = d * cc - dd * c
        good = good and tau != sigma and determinant != 0
        good = good and valuation(d * end + c, 2) == valuation(determinant, 2)
        good = good and d * (dd * end + cc) == dd * (d * end + c) + determinant
        checker.check(f'maximal raw run from {n}', good)
        nonzero += 1
    checker.check('complete positive run grid', nonzero == (maximum - 1) // 2)


def determinants(checker, bound):
    """Check both valuation formulas on the declared distinct-type grid."""
    types = tuple(product(range(1, bound + 1), repeat=2))
    count = 0
    for sigma in types:
        d, c = coefficients(sigma)
        k, e = sigma
        for tau in types:
            if sigma == tau:
                continue
            dd, cc = coefficients(tau)
            l, f = tau
            determinant = d * cc - dd * c
            depth = min(k, l) if k != l else k + min(e, f)
            good = determinant != 0 and valuation(determinant, 2) == depth
            if e == f:
                good = good and valuation(determinant, 3) == min(k, l) + valuation(
                    2**e - 1, 3
                )
            checker.check(f'determinant {sigma} to {tau}', good)
            count += 1
    checker.check('complete distinct-type grid', count == bound**2 * (bound**2 - 1))


def rational_valuation(x, prime):
    """Extend valuation to a nonzero rational."""
    return valuation(x.numerator, prime) - valuation(x.denominator, prime)


def rational_run(n):
    """Read a rational cycle with denominator prime to two."""
    k = rational_valuation(n + 1, 2)
    peak = 3**k * (n + 1) / 2**k - 1
    e = rational_valuation(peak, 2)
    return (k, e), peak / 2**e


def controls(checker):
    """Retain literal signed cycles and a nonintegral positive control."""
    cycles = (
        (1, 2),
        (-1,),
        (-5, -7, -10),
        (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34),
    )
    for orbit in cycles:
        checker.check(
            f'literal cycle through {orbit[0]}',
            all(step(x) == orbit[(i + 1) % len(orbit)] for i, x in enumerate(orbit)),
        )
    for sigma, n in (((1, 1), 1), ((2, 1), -5)):
        d, c = coefficients(sigma)
        checker.check(
            f'zero-coordinate control {n}', d * n + c == 0 and run(n) == (sigma, n)
        )

    words = ((1, 1, 0) * 2 + (1, 0), (1,) * 4 + (0,) + (1,) * 3 + (0,) * 3)
    for word, expected in zip(words, (Fraction(319, 13), Fraction(-17)), strict=True):
        p, q, c = affine(word)
        start = Fraction(c, q - p)
        checker.check('rational center control', start == expected)
        current = start
        runs = []
        for _ in range(len(word)):
            sigma, end = rational_run(current)
            if runs and runs[-1][0] == sigma:
                runs[-1][2] += 1
                runs[-1][3] = end
            else:
                runs.append([sigma, current, 1, end])
            current = end
            if current == start:
                break
        price = Fraction(1)
        length = 0
        for i, (sigma, _, copies, end) in enumerate(runs):
            tau = runs[(i + 1) % len(runs)][0]
            d, c = coefficients(sigma)
            dd, cc = coefficients(tau)
            old, new = d * end + c, dd * end + cc
            old_norm = abs(old) / Fraction(3) ** rational_valuation(old, 3)
            new_norm = abs(new) / Fraction(3) ** rational_valuation(new, 3)
            price *= new_norm / old_norm
            length += copies * sum(sigma)
        checker.check(
            f'cyclic switch product at {start}',
            current == start and length == len(word) and price == 2**length,
        )
    affine_cycle = (319, 485, 734, 367, 557, 842, 421, 638)
    checker.check(
        'positive 3x+13 control',
        all(
            ((3 * x + 13) // 2 if x % 2 else x // 2)
            == affine_cycle[(i + 1) % len(affine_cycle)]
            for i, x in enumerate(affine_cycle)
        ),
    )


def main():
    """Run exact finite controls; return a nonzero status on any defect."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    word_grid(checker, 5 if args.quick else 8)
    run_grid(checker, 1001 if args.quick else 20001)
    determinants(checker, 5 if args.quick else 12)
    controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
