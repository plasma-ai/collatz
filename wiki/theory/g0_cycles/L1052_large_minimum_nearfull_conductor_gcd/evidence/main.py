"""Exact author evidence for L1052.

Checks the five elementary-regime and three near-critical witnesses listed in the proof, up to K=65600 and A=108240: exact rational quotient, reduced denominator, primitive word, gcd size, every cyclic value, minimum and spread bounds, and maximum run of ones. These finite checks diagnose the explicit construction; the proof establishes its unbounded conclusions.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/evidence/main.py
The associated proof supplies every infinite reduction; these checks
alone do not establish an infinite theorem or independent verification.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    """Record obligations without optimization-sensitive asserts."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def data(word, multiplier=3, offset=1):
    rho = 0
    power = 1
    for e in word:
        rho = multiplier * rho + offset * power
        power <<= e
    return (rho, power - multiplier ** len(word))


def primitive(word):
    pi = [0] * len(word)
    for i in range(1, len(word)):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    period = len(word) - pi[-1]
    return period == len(word) or len(word) % period != 0


def high_minimum_decorations():
    cases = [(k, (3**k).bit_length() + 1, 2 * k, False) for k in (3, 5, 8, 12, 20)]
    cases += [(5, 8, 2, True), (41, 65, 3, True), (306, 485, 6, True)]
    for k, a, p, near_critical in cases:
        base = [(i + 1) * a // k - i * a // k for i in range(k)]
        require(
            set(base) <= {1, 2} and base[-1] == 2,
            'set(base) <= {1, 2} and base[-1] == 2',
        )
        r, base_delta = data(base)
        x, y = (2**a, 3**k)
        require(
            base_delta == x - y and y < x < 4 * y,
            'base_delta == x - y and y < x < 4 * y',
        )
        if not near_critical:
            require(2 * y < x, '2 * y < x')
        q = p + 1
        d = 2 * p * q
        bits = [
            int(
                j % 2 == 0 and j // 2 % p == 0 or (j % 2 == 1 and (j - 1) // 2 % q == 0)
            )
            for j in range(d)
        ]
        word = []
        for j in range(d):
            word.extend(base[:-1])
            word.append(base[-1] + bits[(j + 1) % d] - bits[j])
        require(
            primitive(word) and min(word) >= 1, 'primitive(word) and min(word) >= 1'
        )
        rho, delta = data(word)
        f2p, f2q = (x ** (2 * p) - y ** (2 * p), x ** (2 * q) - y ** (2 * q))
        formula = Fraction(r, 2) * (
            Fraction(1, x - y)
            + Fraction(y ** (2 * p - 1), f2p)
            + Fraction(x * y ** (2 * q - 2), f2q)
        )
        require(Fraction(rho, delta) == formula, 'Fraction(rho, delta) == formula')
        common = gcd(rho, delta)
        reduced_denominator = delta // common
        lcm = f2p * f2q // (x * x - y * y)
        require(
            lcm % reduced_denominator == 0 and reduced_denominator > 1,
            'lcm % reduced_denominator == 0 and reduced_denominator > 1',
        )
        alpha, beta = (f2p // (x * x - y * y), f2q // (x * x - y * y))
        require(
            gcd(alpha, beta * y) == 1 and alpha > r,
            'gcd(alpha, beta * y) == 1 and alpha > r',
        )
        require(
            reduced_denominator < 2 ** (2 * a * (p + q)),
            'reduced_denominator < 2 ** (2 * a * (p + q))',
        )
        require(delta >= 2 ** (a * (d - 1)), 'delta >= 2 ** (a * (d - 1))')
        require(
            common > 2 ** (a * (d - 1 - 2 * (p + q))),
            'common > 2 ** (a * (d - 1 - 2 * (p + q)))',
        )
        if not near_critical:
            correction = formula - Fraction(r, 2 * (x - y))
            require(
                0 < correction < Fraction(1, 2 * (x - y)),
                '0 < correction < Fraction(1, 2 * (x - y))',
            )
        else:
            require(x**k < 2 * y**k, 'x ** k < 2 * y ** k')
            require(delta < 3 ** len(word), 'delta < 3 ** len(word)')
        current = rho
        lo = hi = current
        for e in word:
            lo, hi = (min(lo, current), max(hi, current))
            require(
                (3 * current + delta) % (1 << e) == 0,
                '(3 * current + delta) % (1 << e) == 0',
            )
            current = 3 * current + delta >> e
        require(current == rho, 'current == rho')
        require(
            lo * 36 > k * delta and hi < 16 * lo, 'lo * 36 > k * delta and hi < 16 * lo'
        )
        if near_critical:
            require(lo * 24 > k * k * delta, 'lo * 24 > k * k * delta')
        run = 0
        for e in word + word:
            run = run + 1 if e == 1 else 0
            require(run <= 3, 'run <= 3')
        print(
            'high-minimum',
            {
                'k': k,
                'K': len(word),
                'A': sum(word),
                'near_critical': near_critical,
                'm': sum((e >= 2 for e in word)),
                'minimum_floor': lo // delta,
                'gcd_bits': common.bit_length(),
                'denominator_bits': reduced_denominator.bit_length(),
            },
        )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    high_minimum_decorations()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
