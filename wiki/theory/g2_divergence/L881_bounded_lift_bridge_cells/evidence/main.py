"""Exact finite controls for L881; default and --quick agree.

Only stdlib and tools are used. No files are written. The controls
check identities and proof boundaries; they do not calculate the
qualitative exponent cutoff or prove the imported S-unit theorem.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def affine(word: tuple[int, ...]) -> tuple[int, int, int, int]:
    """Return length, weight, carry and signed conductor."""
    carry = 0
    for i, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**i
    length, weight = len(word), sum(word)
    return length, weight, carry, 2**length - 3**weight


def orbit(seed: int, steps: int) -> list[int]:
    """Iterate actual positive shortcut branches."""
    values = [seed]
    for _ in range(steps):
        x = values[-1]
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return values


def valuation(x: int, prime: int) -> int:
    """Return a valuation of a nonzero signed integer."""
    x = abs(x)
    if x == 0:
        raise ValueError('valuation needs a nonzero integer')
    count = 0
    while x % prime == 0:
        x //= prime
        count += 1
    return count


def bridge(u: tuple[int, ...], h: tuple[int, ...],
           v: tuple[int, ...]) -> int:
    """Return the exact signed bridge defect."""
    _, _, cu, du = affine(u)
    _, _, cv, dv = affine(v)
    length, weight, ch, _ = affine(h)
    return dv * 3**weight * cu + du * dv * ch - du * 2**length * cv


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Expand the lower mechanical exponent word in shortcut bits."""
    word = []
    for i in range(1, weight + 1):
        exponent = i * length // weight - (i - 1) * length // weight
        word.extend((1,) + (0,) * (exponent - 1))
    return tuple(word)


def terms(a: int, k: int, b: int, n: int, r: int, s: int,
          length: int, weight: int, y: int, z: int) -> tuple[int, ...]:
    """Return the five terms of the pure arithmetic equation."""
    e, f = length + s * b, weight + r * k
    first = z * 2 ** (e + a)
    second = -z * 2**e * 3**k
    third = -y * 2**b * 3**f
    fourth = y * 3 ** (f + n)
    return first, second, third, fourth, -(first + second + third + fourth)


def main() -> int:
    """Run exact controls and return the shared explicit verdict."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    actual = integral = conjugate = True
    actual_count = 0
    for seed in range(1, 129):
        values = orbit(seed, 23)
        parity = tuple(x % 2 for x in values[:-1])
        for a, b, r, s, length in product(range(1, 6), range(1, 6),
                                        (1, 2), (1, 2), range(4)):
            u = parity[:a]
            start = r * a + length
            v = parity[start:start + b]
            if (not sum(u) or not sum(v) or parity[:r * a] != u * r
                    or parity[start:start + s * b] != v * s):
                continue
            h = parity[r * a:start]
            _, k, cu, du = affine(u)
            _, n, cv, dv = affine(v)
            y_num, z_num = du * seed - cu, dv * values[start] - cv
            integral &= y_num % 2 ** (r * a) == 0
            integral &= z_num % 2 ** (s * b) == 0
            y, z = y_num // 2 ** (r * a), z_num // 2 ** (s * b)
            actual &= du * values[r * a] - cu == 3 ** (r * k) * y
            actual &= dv * values[start + s * b] - cv == 3 ** (s * n) * z
            actual &= (du * 2 ** (length + s * b) * z
                       - dv * 3 ** (sum(h) + r * k) * y == bridge(u, h, v))
            _, j, ch, dh = affine(h)
            conjugate &= bridge(u, h, v) == (
                du * dv * (ch + dh) + 3**j * dv * (cu + du)
                - 2**length * du * (cv + dv))
            actual_count += 1
    checks.check('actual-word grid is nonempty and integer lifts are exact',
                 actual_count > 1000 and integral)
    checks.check('signed bridge agrees with literal positive iteration', actual)
    checks.check('general defect keeps all three signed deposit terms', conjugate)

    wronskian = adjacent = True
    neighbor_count = 0
    for a, b in product(range(1, 13), repeat=2):
        for k, n in product(range(1, a + 1), range(1, b + 1)):
            if a * n - b * k != -1:
                continue
            u, v = mechanical(a, k), mechanical(b, n)
            _, _, cu, du = affine(u)
            wronskian &= bridge(u, (), v) == 2 ** (b - 1) * 3 ** (k - 1)
            for r, s in product(range(1, 4), repeat=2):
                word = u * r + v * s
                length, weight, carry, _ = affine(word)
                modulus = 2**length
                seed = (-carry * pow(3**weight, -1, modulus)) % modulus + modulus
                values = orbit(seed, length)
                adjacent &= tuple(x % 2 for x in values[:-1]) == word
                numerator = du * seed - cu
                adjacent &= numerator % 2 ** (r * a) == 0
                lift = numerator // 2 ** (r * a)
                adjacent &= lift != 0
                if lift:
                    adjacent &= valuation(lift, 2) == b - 1
            neighbor_count += 1
    checks.check('canonical neighbor grid has the closed signed Wronskian',
                 neighbor_count > 20 and wronskian)
    checks.check('actual adjacent canonical repetitions have the exact first-lift valuation',
                 adjacent)

    valuations = excluded = exceptional = True
    exceptional_count = 0
    lifts = (-4, -3, -2, -1, 1, 2, 3, 4)
    for a, k, b, n, r, s, length, weight, y, z in product(
            range(3, 6), range(3, 6), range(3, 6), range(3, 6),
            (1, 2), (1, 2), range(3), range(3), lifts, lifts):
        m1, m2, m3, m4, m5 = terms(a, k, b, n, r, s, length, weight, y, z)
        defect = -m5
        valuations &= defect != 0
        if defect:
            valuations &= valuation(defect, 2) == valuation(y, 2)
            valuations &= valuation(defect, 3) == valuation(z, 3)
        excluded &= all(pair != 0 for pair in (
            m1 + m2, m3 + m4, m1 + m3, m1 + m4, m2 + m4))
        excluded &= all(abs(term) > 4 for term in (m1, m2, m3, m4))
        if m2 + m3 == 0:
            exceptional_count += 1
            exceptional &= r == s == 1
            exceptional &= z * 2**length == -y * 3**weight
            exceptional &= defect == -y * 3**weight * (2 ** (a + b) - 3 ** (k + n))
    checks.check('large-coordinate two- and three-adic separation', valuations)
    checks.check('nine excluded pairs obey the proof bounds', excluded)
    checks.check('exceptional pair occurs and has the stated reduction',
                 exceptional_count > 0 and exceptional)

    u, h, v = (1, 1, 0), (0,), (1, 1, 0, 1, 0)
    values = orbit(19, 9)
    checks.check('seed 19 keeps the even separator and signed defect 71',
                 tuple(x % 2 for x in values[:-1]) == u + h + v
                 and values[3:5] == [22, 11] and values[-1] == 10
                 and bridge(u, h, v) == 71
                 and (-19 - 5) // 8 == -3 and (5 * 11 - 23) // 32 == 1)
    checks.check('small-coordinate zero defect is an actual positive segment',
                 orbit(17, 4) == [17, 26, 13, 20, 10]
                 and bridge((1, 0), (), (1, 0)) == 0)

    cycle = True
    for k, ell in product(range(1, 17), repeat=2):
        u, v = (1, 0) * k + (1,), (0,) + (1, 0) * ell
        a, ku, _, _ = affine(u)
        b, kv, _, _ = affine(v)
        values = orbit(1, a + b)
        cycle &= tuple(x % 2 for x in values[:-1]) == u + v
        cycle &= values[a] == 2 and values[-1] == 1
        cycle &= bridge(u, (), v) == 2 ** (a + b) - 3 ** (ku + kv)
        _, m2, m3, _, _ = terms(a, ku, b, kv, 1, 1, 0, 0, -1, 1)
        cycle &= m2 + m3 == 0
    checks.check('actual cycle realizes the exceptional pair with unbounded word lengths',
                 cycle)

    rational = True
    for k in range(2, 21):
        delta = 2**k - 3**k
        y, z = Fraction(1, 3**k), Fraction(delta + 1, delta * 2**k)
        rational &= 0 < y <= 1 and 0 < z <= 1
        rational &= delta * 2**k * z - delta * 3**k * y == 1
    checks.check('mutation: bounded rational lifts do not give the theorem', rational)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
