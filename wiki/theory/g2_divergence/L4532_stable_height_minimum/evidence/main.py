"""Exact evidence for L4532 and L4533; run from the repository root."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser

INPUT_WORD = '111110' + '110' * 10 + '111011011'
GUARD_WORD = '1111111100001001110010'


def require(condition: bool, message: str) -> None:
    """Keep all checks active under optimization."""
    if not condition:
        raise ValueError(message)


def depth(n: int) -> int:
    """Return the exact depth of a positive integer."""
    return ((n + 1) & -(n + 1)).bit_length() - 1


def oddpart(n: int) -> int:
    """Return the odd part of n+1."""
    return (n + 1) >> depth(n)


def height(n: int, p: int = 9) -> int:
    """Evaluate a proper integer height."""
    return 2 ** depth(n) * oddpart(n) ** p


def step(n: int, a: int = 3, c: int = 1) -> int:
    """Evaluate a literal shortcut branch."""
    return (a * n + c) // 2 if n % 2 else n // 2


def coefficients(word: str, a: int = 3) -> tuple[int, int, int]:
    """Compose a word's exact affine branches."""
    p, c = 1, 0
    for i, bit in enumerate(word):
        if bit == '1':
            p *= a
            c = a * c + 2**i
    return p, c, 2 ** len(word)


def residue(word: str, a: int = 3) -> int:
    """Find the unique binary residue of a word."""
    p, c, den = coefficients(word, a)
    return -c * pow(p, -1, den) % den


def replay(n: int, word: str) -> int:
    """Reject any nonliteral positive integer replay."""
    for bit in word:
        require(n > 0 and n % 2 == int(bit), 'nonliteral positive replay')
        n = step(n)
    return n


def companion(n: int, a: int = 3, c: int = 1) -> int:
    """Evaluate B from the actual five-step orbit."""
    values = [n]
    for _ in range(5):
        values.append(step(values[-1], a, c))
    return values[0] + values[1] + values[2] - values[4] - values[5]


def stable_minimum_controls() -> None:
    """Check a changing small exponent and the eventual fixed minimum."""
    values = (95, 2**20 - 1, 2**21 - 1, 2**10 * 5 - 1)
    n = min(values, key=lambda x: (oddpart(x), depth(x)))
    require(n == 2**20 - 1, 'lexicographic minimum')
    require(min(values, key=height) == 95, 'a J9 minimum need not be lexicographic')
    p0 = 9
    while Q(oddpart(n) + 2, oddpart(n)) ** p0 <= 2 ** depth(n):
        p0 += 1
    require(p0 == 13, 'exact sufficient stability threshold')
    for p in (13, 24, 50):
        require(min(values, key=lambda x: height(x, p)) == n, 'stable original minimum')
    for p in (9, 24, 50):
        a = height(95, p).bit_length()
        m = 2**a - 1
        require(oddpart(m) < oddpart(95), 'lexicographically cheaper source')
        require(height(m, p) > height(95, p), 'no fixed bank from the lex order')


def tenth_delay() -> None:
    """Recompute the whole-cylinder identity and the exact exponent boundary."""
    n0, modulus = residue(INPUT_WORD), 2 ** len(INPUT_WORD)
    require((n0, modulus) == (17948509257119, 2**45), 'input cylinder')
    prefix = '111110' + '110' * 10
    px, cx, dx = coefficients(prefix)
    ay, by = Q(17 * px, 32 * dx), Q(17 * cx - 55 * dx, 32 * dx)
    am, bm = 8 * ay / 27, 8 * (by + 1) / 27 - 1
    require(am == Q(17 * 3**22, 2**38), 'source coefficient')
    require(bm == Q(17 * 3**19 * 59, 2**38) - 2, 'source constant')
    m0, ms = am * n0 + bm, am * modulus
    require(m0 == 34834138427455 and ms == 68285185709184, 'source progression')
    require(depth(int(m0)) == 6 and int(ms) % 128 == 0, 'uniform source depth')
    alpha = Q(153, 256) * Q(9, 8) ** 10
    r0 = Q(544283412929, 560890914285)
    require(alpha == Q(533478013353, 274877906944), 'exact slope')
    require(32 * alpha / 27 - 1 > 0, 'ratio decreases with the source')
    require(alpha / 2 < r0 < 1, 'odd-part interval')
    require(2 * r0**24 < 1, 'exponent twenty-four pays')
    require(2 * (alpha / 2) ** 23 > 1, 'exponent twenty-three fails')
    require(alpha * Q(9, 16) > 1, 'next-delay leading odd part increases')
    for lift in (0, 1, 2, 3, 7, 10**6):
        n = n0 + modulus * lift
        x = replay(n, prefix)
        replay(x, '111011011')
        y = companion(x)
        m = am * n + bm
        require(m.denominator == 1 and m > 0, 'ordinary positive source')
        m = int(m)
        require(replay(m, '111') == y, 'literal three-odd pullback')
        require((depth(n), depth(m), depth(y)) == (5, 6, 3), 'phase depths')
        ratio = Q(oddpart(m), oddpart(n))
        require(alpha / 2 < ratio <= r0, 'uniform ratio interval')
        require(height(m, 24) < height(n, 24), 'original J24 payment')
        require(height(m, 23) > height(n, 23), 'original J23 failure')
        if lift == 2:
            require(n == 88317253434783 and n % 3 == 0, 'three-divisible lift')
            require(m == 171404509845823, 'three-divisible source')


def three_divisible_guard() -> None:
    """Derive the original guard, full affine identity and actual sources."""
    word = '11111011011011'
    require(residue(word) == 15775, 'fourteen-bit input prefix')
    p, c, den = coefficients(GUARD_WORD)
    require((p, c, den) == (3**13, 4780243, 2**22), 'source word coefficients')
    ay, by = Q(37179, 16384), Q(-677, 16384)
    am, bm = den * ay / p, (den * by - c) / p
    require(am == Q(4352, 729) and bm == Q(-2265, 729), 'source identity')
    inverse = pow(17, -1, 729)
    guard = 6 * inverse % 729
    require(inverse == 386 and guard == 129, 'derived original ternary guard')
    n0 = 15775 + 2**14 * ((guard - 15775) * pow(2**14, -1, 729) % 729)
    modulus = 2**14 * 729
    require(n0 == 10321311 and modulus == 11943936, 'least joint cylinder')
    require(am * n0 + bm == 61616383, 'least source')
    require(am * modulus == 17 * 2**22, 'source progression preserves all parities')
    require(8 * Q(544, 729) ** 9 < Q(23, 40), 'strict rational height bound')
    values = [n0 + modulus * j for j in (0, 1, 2, 7, 10**6)]
    values.append(699370840571295)
    for n in values:
        require(n % 2**14 == 15775 and n % 729 == 129, 'original guards')
        replay(n, word)
        x = replay(n, '111110110')
        y = companion(x)
        require(y == ay * n + by, 'literal early B target')
        m = am * n + bm
        require(m.denominator == 1 and m > 0, 'positive integer guarded source')
        m = int(m)
        require(replay(m, GUARD_WORD) == y, 'complete literal source word')
        require((depth(n), depth(m)) == (5, 8), 'original and output depths')
        require(replay(m, '1' * 8) == 153 * n - 55, 'expensive intermediate')
        require(Q(oddpart(m), oddpart(n)) < Q(544, 729), 'odd-part improvement')
        require(40 * height(m) < 23 * height(n), 'original J9 price')
        require(height(m, 24) < height(n, 24), 'larger exponent also pays')


def controls() -> None:
    """Reject extensions to the signed cycle and quinary positive phases."""
    cycle = (5, 7, 10)
    require(tuple(step(n, 3, -1) for n in cycle) == (7, 10, 5), 'signed cycle')
    require(all(companion(n, 3, -1) == n for n in cycle), 'B fixes the cycle')
    require(min(cycle, key=lambda n: (oddpart(n), depth(n))) == 7, 'signed lex minimum')
    for p in (9, 24):
        require(min(cycle, key=lambda n: height(n, p)) == 7, 'signed height minimum')
    p, c, den = coefficients(GUARD_WORD)
    require((p * 61616383 - c) % den != 0, 'signed word is not literal')
    slope = 1 + Q(5, 2) + Q(25, 4) - Q(125, 16) - Q(625, 32)
    require(slope == Q(-563, 32), 'negative quinary phase coefficient')
    x = residue('11011', 5) + 32 * 1024
    z = x
    for bit in '11011':
        require(z % 2 == int(bit), 'literal quinary control prefix')
        z = step(z, 5)
    require(companion(x, 5) < 0, 'quinary output is not positive')
    require(3**27 < 2**43 < 5**27 and 125 > 32, 'ternary pd inequality')


def return_rescalings() -> None:
    """Reproduce the twelve one-state return maps and their third-profile test."""

    def carry(d: int, j: int) -> int:
        return 3**d + 3 ** (d - j) * 2**j - 2 ** (d + 1)

    n = 88317253434783
    x = replay(n, '111110')
    require(x % 36 == 31, 'ordinary return lies in the integral phase')
    extensions = set()
    for j2, j3 in product(range(3), range(4)):
        a = Q(11 * carry(2, j2) - carry(3, j3), 36)
        b = 5 * a - carry(2, j2)
        y = a * x + b
        require(a > 0 and y.denominator == 1 and y > 0, 'positive integral return map')
        source, output = x, int(y)
        require(height(output) >= height(n), 'initial rescaling is unpaid')
        for d in (2,) * 10 + (3, 2):
            j = j2 if d == 2 else j3
            source = replay(source, '1' * d + '0')
            word = '1' * j + '0' + '1' * (d - j)
            for bit in word:
                output = replay(output, bit)
                require(height(output) >= height(n), 'intermediate rescaling is unpaid')
            require(output == a * source + b, 'complete return identity')
        if any(a * (3**4 - 2**4) - b * (3**4 - 2**5) == carry(4, j) for j in range(5)):
            extensions.add((a, b))
    require(
        extensions
        == {
            (Q(2), Q(0)),
            (Q(4, 3), Q(-1, 3)),
            (Q(8, 9), Q(-5, 9)),
            (Q(1), Q(0)),
            (Q(3, 2), Q(1, 2)),
            (Q(9, 4), Q(5, 4)),
        },
        'only the six stated predecessor or forward maps extend to depth four',
    )


def uniform_oddpart_first_tests() -> None:
    """Complete four specified uniform-word searches with exact optimistic bounds.

    The input is the full binary cylinder, with no ternary guard. Odd steps
    are limited by the progression's initial three-adic valuation. There is
    no inverse length cutoff. The node cap raises an error, never a negative
    answer. These four finite tests are not an all-delay classification.
    """
    for k in (10, 11, 12, 13):
        prefix = '111110' + '110' * k
        incoming = prefix + '111011011'
        n0, modulus = residue(incoming), 2 ** len(incoming)
        y0 = companion(replay(n0, prefix))
        ys = 16 * 17 * 3 ** (2 * k + 5)
        budget = 2 * k + 5
        powers = [3**r for r in range(budget + 1)]
        stack = [(y0, ys, 0, '')]
        hits = []
        visits = 0
        while stack:
            x, xs, used, reverse = stack.pop()
            visits += 1
            require(visits <= 2_000_000, 'incomplete odd-part search: node cap')
            d = depth(x)
            require(xs % 2 ** (d + 1) == 0, 'source depth is constant on the cylinder')
            remaining = budget - used
            # A future odd inverse multiplies slope by 2/3 and adds one
            # depth. A future even inverse increases slope and resets depth.
            # Using all remaining odd steps and no even steps is optimistic.
            if 32 * xs > modulus * 2**d * powers[remaining]:
                continue
            slope = Q(xs, modulus) * Q(2) ** (5 - d)
            first = Q(x + 1, n0 + 1) * Q(2) ** (5 - d)
            if slope <= 1 and first < 1:
                word = reverse[::-1]
                for lift in (0, 1, 2, 7):
                    require(
                        replay(x + lift * xs, word) == y0 + lift * ys,
                        'paid uniform word',
                    )
                hits.append(word)
                continue
            stack.append((2 * x, 2 * xs, used, reverse + '0'))
            if remaining and x % 3 == 2:
                require(xs % 3 == 0, 'guard-free odd step')
                stack.append(((2 * x - 1) // 3, 2 * xs // 3, used + 1, reverse + '1'))
        require(hits == (['111'] if k == 10 else []), 'declared finite odd-part result')


def main() -> int:
    """Run all exact legs and propagate a failed mathematical check."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('fixed minimum and finite-bank limitation controls', stable_minimum_controls),
        ('whole tenth-delay cylinder and exact exponent threshold', tenth_delay),
        (
            'original three-divisible guard and literal paid source',
            three_divisible_guard,
        ),
        ('signed and quinary controls', controls),
        ('twelve rational return maps and the third-profile test', return_rescalings),
        ('four exact uniform odd-part first tests', uniform_oddpart_first_tests),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
