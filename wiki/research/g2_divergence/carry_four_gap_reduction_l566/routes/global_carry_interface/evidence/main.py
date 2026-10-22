"""Exact controls for the global CARRY interface; --quick is the default.

Run with uv run --no-sync python from the repository root. Only stdlib
and tools; no files written. Finite positive orbit segments are controls,
never asserted divergent or subject to an infinite H2 predicate.
"""

from __future__ import annotations

from itertools import product
from math import gcd, lcm

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    """Compose the affine carry in the specified letter order."""
    c = 0
    for i, bit in enumerate(word):
        c = 3**bit * c + bit * 2**i
    return c


def literal(x: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Return the actual endpoint and parity prefix."""
    bits = []
    for _ in range(length):
        bit = x % 2
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return x, tuple(bits)


def mechanical(a: int, k: int) -> tuple[int, ...]:
    """Expand the lower mechanical exponent word into shortcut bits."""
    word = []
    for i in range(1, k + 1):
        e = i * a // k - (i - 1) * a // k
        word.extend([1] + [0] * (e - 1))
    return tuple(word)


def digits(b: int, d: int, length: int) -> list[int]:
    """Stream the initial two-adic digits of the rational number -b/d."""
    out = []
    for _ in range(length):
        bit = b % 2
        out.append(bit)
        b = (b + d * bit) // 2
    return out


def exact_order(d: int, order: int, primes: tuple[int, ...]) -> bool:
    """Check an order using its complete supplied prime-factor set."""
    remaining = order
    for p in primes:
        while remaining % p == 0:
            remaining //= p
    return (remaining == 1 and pow(2, order, d) == 1
            and all(pow(2, order // p, d) != 1 for p in primes))


def main() -> int:
    """Check actual lifts, mechanical transport and period controls."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    prefix_ok = endpoint_ok = True
    for a in range(1, 7):
        for w in product((0, 1), repeat=a):
            k, c = sum(w), carry(w)
            delta = 2**a - 3**k
            for x in range(1, 97):
                for r in range(1, 4):
                    end, observed = literal(x, r * a)
                    numerator = delta * x - c
                    divisible = numerator % 2 ** (r * a) == 0
                    prefix_ok &= (observed == w * r) == divisible
                    if divisible:
                        y = numerator // 2 ** (r * a)
                        endpoint_ok &= delta * end - c == 3 ** (r * k) * y
    checks.check('repetition iff exact lift is integral', prefix_ok)
    checks.check('signed endpoint transport on every realized finite prefix', endpoint_ok)

    family = True
    for r in range(1, 9):
        q0 = next(q for q in (1, 3, 5, 7, 9) if (23 + 32**r * q) % 5 == 0)
        for m in (0, 1, 17, 10000):
            q = q0 + 10 * m
            x = (23 + 32**r * q) // 5
            end, observed = literal(x, 5 * r + 1)
            family &= observed == (1, 1, 0, 1, 0) * r + (0,)
            family &= (5 * x - 23) // 32**r == q
            family &= end == (23 + 27**r * q) // 10
    checks.check('actual maximal repetitions allow arbitrarily large odd lift', family)

    transport = coprime = smooth = True
    pairs = 0
    cells = [(a, k) for a in range(1, 17) for k in range(1, a + 1)]
    for au, ku in cells:
        for av, kv in cells:
            if au * kv - av * ku != -1:
                continue
            pairs += 1
            u, v = mechanical(au, ku), mechanical(av, kv)
            word = mechanical(au + av, ku + kv)
            cu, cv, c = carry(u), carry(v), carry(word)
            du, dv = 2**au - 3**ku, 2**av - 3**kv
            delta = 2 ** (au + av) - 3 ** (ku + kv)
            d = abs(delta)
            wronskian = cu * dv - cv * du
            remainder = wronskian
            for p in (2, 3):
                while remainder > 0 and remainder % p == 0:
                    remainder //= p
            smooth &= remainder == 1
            transport &= word == u + v
            transport &= (c * dv - 3**kv * wronskian) % d == 0
            transport &= (c * du + 2**au * wronskian) % d == 0
            coprime &= gcd(du, d) == gcd(dv, d) == 1
    checks.check('mechanical concatenation and both parent signs', transport and pairs > 0,
                 f'{pairs} unimodular pairs')
    checks.check('positive smooth Wronskian and parent invertibility', smooth and coprime)
    checks.check('mutation: absolute value changes the signed lift residue',
                 abs(-3) % 13 != (-3) % 13)
    checks.check('mutation: a full-coset address need not be interior to a window',
                 pow(2, 12, 13) == pow(2, 0, 13) and not 0 < 12 < 5)

    plus, minus = digits(2201, 7153, 100), digits(4952, 7153, 100)
    source = digits(5, 13, 130)
    checks.check('row-zero first-pair collision recomputed',
                 source[70:95] == source[82:107]
                 and (plus[64], plus[76]) == (0, 1)
                 and (minus[64], minus[76]) == (1, 0))
    checks.check('minimal digit-period certificates',
                 exact_order(13, 12, (2, 3))
                 and exact_order(139, 138, (2, 3, 23))
                 and exact_order(7153, 1705, (5, 11, 31)))
    checks.check('extra period-138 register leaves the same multiplier cost',
                 lcm(12, 138) == 276 and gcd(276, 1705) == 1)
    checks.check('mutation: nondividing period does not ensure separation',
                 24 % 12 == 0 and 12 % 24 != 0
                 and 64 % 24 != 0 and 76 % 24 != 0)
    checks.check('mutation: affine subsampling can destroy minimal period',
                 all((2 * n + 1) % 4 != 0 for n in range(16)))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
