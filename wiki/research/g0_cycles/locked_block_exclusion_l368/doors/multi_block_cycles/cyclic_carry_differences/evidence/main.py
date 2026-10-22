#!/usr/bin/env python3
"""Exact controls for cyclic carry differences and their failed induction.

Run from the repository root with:
  uv run --no-sync python <this path>

The default and --quick both check the full stated domain: all positive-cell
words with 2<=K<=6, letters 1..4, A<=2K+2, and all proper window shifts.
Additional exact fixtures check first-return domains, carry-order ranks,
unbounded-family representatives, gcd enlargement and recovery, signed
mass, and zero-carry compression. Expected runtime: a few seconds.

Arithmetic is integral or Fraction arithmetic. Dependencies are Checker and
evidence_parser from the repository; otherwise only the standard library.
No files are written. The universal statements have separate written proofs.
These are author checks, not an integer-cycle census or a source verification.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

from tools import Checker, evidence_parser


def rotate(values, i):
    return values[i:] + values[:i]


def carry(word, coefficients=None):
    if coefficients is None:
        coefficients = (1,) * len(word)
    value, scale = 0, 1
    for exponent, coefficient in zip(word, coefficients):
        value = 3 * value + scale * coefficient
        scale <<= exponent
    return value


def conductor(word):
    return (1 << sum(word)) - 3 ** len(word)


def readings(word, coefficients=None):
    if coefficients is None:
        coefficients = (1,) * len(word)
    return tuple(carry(rotate(word, i), rotate(coefficients, i))
                 for i in range(len(word)))


def difference(word, coefficients, shift):
    length = len(word)
    sums = tuple(sum(word[(i + h) % length] for h in range(shift))
                 for i in range(length))
    level = max(sums)
    depths = tuple(level - value for value in sums)
    result = tuple((coefficients[i] << depths[i])
                   - coefficients[(i + shift) % length]
                   for i in range(length))
    return rotate(word, shift), result, depths, level


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def syr(x):
    numerator = 3 * x + 1
    exponent = (numerator & -numerator).bit_length() - 1
    return numerator >> exponent, exponent


def normalized(x, base):
    if x < base:
        raise ValueError('normalization point is below the base')
    height = 0
    while x >= (base << (height + 1)):
        height += 1
    return Fraction(x, 1 << height), height


def ranks(values):
    if len(set(values)) != len(values):
        raise ValueError('ranking requires distinct values')
    lookup = {value: i for i, value in enumerate(sorted(values))}
    return tuple(lookup[value] for value in values)


def proper_corridor(word):
    prefix = 0
    for i, exponent in enumerate(word):
        if (1 << prefix) > 3**i:
            return False
        prefix += exponent
    return True


def circuits(word):
    endpoints = [i for i, e in enumerate(word) if e >= 2]
    if not endpoints:
        return ()
    length = len(word)
    return tuple(((endpoints[i] - endpoints[i - 1]) % length or length,
                  word[endpoints[i]] - 1) for i in range(len(endpoints)))


def prime_to_six(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def compress_zeros(word, coefficients):
    """Begin at a positive carry and compose through the following zeros."""
    starts = [i for i, c in enumerate(coefficients) if c > 0]
    result = []
    length = len(word)
    for i in starts:
        count, total = 1, word[i]
        while coefficients[(i + count) % length] == 0:
            total += word[(i + count) % length]
            count += 1
        result.append((count, total, 3 ** (count - 1) * coefficients[i]))
    return tuple(result)


def composed_carry(labels):
    value, total, length = 0, 0, 0
    for k, a, r in labels:
        value = 3**k * value + (1 << total) * r
        total += a
        length += k
    return length, total, value


def check_small_words(checker):
    flags = dict.fromkeys(('difference', 'positive', 'recurrence', 'decrease',
                           'gcd', 'prefix', 'support'), True)
    counts = [0, 0, 0, 0]
    for length in range(2, 7):
        for word in product(range(1, 5), repeat=length):
            if sum(word) > 2 * length + 2 or conductor(word) <= 0:
                continue
            counts[0] += 1
            delta = conductor(word)
            original = readings(word)
            for shift in range(1, length):
                f, c, d, level = difference(word, (1,) * length, shift)
                if not any(c):
                    continue
                counts[1] += 1
                result = readings(f, c)
                divisor = (1 << level) - 3**shift
                for i in range(length):
                    flags['difference'] &= (
                        result[i] == (original[i] << d[i])
                        - original[(i + shift) % length])
                    flags['positive'] &= result[i] > 0 and divisor > 0
                    flags['recurrence'] &= (
                        (result[(i + 1) % length] << f[i])
                        == 3 * result[i] + delta * c[i])
                    prefix = rotate(word, i)[:shift]
                    flags['prefix'] &= (
                        (result[i] << sum(prefix))
                        == divisor * original[i] - delta * carry(prefix))
                    g = gcd(delta, original[i])
                    flags['gcd'] &= (
                        gcd(delta, result[i])
                        == g * gcd(delta // g, divisor))
                    if d[i] == 0:
                        counts[2] += 1
                        flags['decrease'] &= 0 < result[i] < original[i]
                if prime(length):
                    counts[3] += 1
                    for h in range(1, length):
                        flags['support'] &= any(
                            c[i] == 0 and c[(i + h) % length] > 0
                            for i in range(length))
    checker.check('small-word domain and window counts',
                  counts == [2350, 10776, 17996, 2046], str(counts))
    for label, passed in flags.items():
        checker.check(f'all small-word {label} obligations', passed)


def check_named_arithmetic(checker):
    word = (1, 1, 3)
    checker.check('gcd fixture original cell and readings',
                  conductor(word) == 5 and readings(word) == (19, 31, 49))
    f, c, d, level = difference(word, (1, 1, 1), 1)
    rr = readings(f, c)
    checker.check('first difference complete fixture',
                  (f, c, d, level, rr)
                  == ((1, 3, 1), (3, 3, 0), (2, 2, 0), 3, (45, 75, 30)))
    checker.check('gcd enlargement and integer transformed cycle',
                  gcd(5, 19) == 1 and gcd(5, rr[0]) == 5
                  and tuple(Fraction(r, 5) for r in rr) == (9, 15, 6))
    checker.check('inverse recovery rejects original noninteger',
                  (8 * 6 + 1) % 5 != 0
                  and Fraction(8 * 6 + 1, 5) == Fraction(49, 5))
    ff, cc, dd, _ = difference(f, c, 1)
    rrr = readings(ff, cc)
    mass = carry(rotate(ff, 1), tuple(abs(v) for v in rotate(cc, 1)))
    checker.check('signed second difference and mass failure',
                  ff == (3, 1, 1) and cc == (9, 3, -3) and dd[1] == 0
                  and rrr == (105, 45, 75)
                  and 0 < rrr[1] < rr[1] < mass and mass == 81)
    checker.check('nontrivial second shifts lose nonnegative carries',
                  all(any(c[i] == 0 and c[(i + h) % 3] > 0
                          for i in range(3)) for h in (1, 2)))
    labels = compress_zeros(f, c)
    checker.check('zero compression preserves full affine data',
                  labels == ((1, 1, 3), (2, 4, 9))
                  and composed_carry(labels) == (3, 5, 45))


def check_return_data(checker):
    fixtures = (
        ((23, 35, 53, 5), (1, 1, 5), (3, 7, 19), 23),
        ((25, 19), (2,), (1, 2, 1), 1),
        ((27, 41, 31), (1, 2), (2, 3, 5), 11),
    )
    paths_ok = cylinders_ok = True
    outputs = []
    for path, word, label, residue in fixtures:
        paths_ok &= all(syr(path[i]) == (path[i + 1], word[i])
                        for i in range(len(word)))
        paths_ok &= all(not 4 <= x < 32 for x in path[1:-1])
        paths_ok &= 4 <= path[0] < 32 and 4 <= path[-1] < 32
        k, a, r = label
        paths_ok &= (len(word), sum(word), carry(word)) == label
        modulus = 1 << (a + 1)
        cylinders_ok &= (((1 << a) - r) * pow(3**k, -1, modulus)) % modulus == residue
        for multiple in range(4):
            x = residue + multiple * modulus
            for exponent in word:
                x, actual = syr(x)
                cylinders_ok &= actual == exponent
        outputs.append(normalized(path[-1], 4)[0])
    checker.check('literal paths, labels and first returns', paths_ok)
    checker.check('exact exponent cylinders and representatives', cylinders_ok)
    checker.check('nonrotation rank sequence has two cyclic descents',
                  ranks(outputs) == (1, 0, 2)
                  and sum(outputs[i] > outputs[(i + 1) % 3] for i in range(3)) == 2)
    checker.check('same cylinder does not specify first return',
                  syr(11) == (17, 1) and syr(17) == (13, 2)
                  and 11 % 16 == 27 % 16 and 4 <= 17 < 32)

    sources = (11, 89)
    targets = tuple(syr(x)[0] for x in sources)
    src = tuple(normalized(x, 8) for x in sources)
    dst = tuple(normalized(y, 8) for y in targets)
    hs = tuple(3 * z + Fraction(1, 1 << b) for z, b in src)
    cs = tuple(syr(x)[1] + dst[i][1] - src[i][1] for i, x in enumerate(sources))
    tau, pi = ranks(hs), ranks(tuple(z for z, _ in dst))
    checker.check('rank factorization without false cycle closure',
                  targets == (17, 67) and set(sources) != set(targets)
                  and cs == (2, 2) and tau == pi == (1, 0)
                  and pi == tuple((r + cs.count(2)) % 2 for r in tau))
    growth_ok = True
    for n in (4, 8, 16, 32, 64):
        x = ((1 << n) * 31 - 1) // 3
        y = 8 * x + 1
        xp, ex = syr(x)
        yp, ey = syr(y)
        zx, bx = normalized(x, 16)
        zy, by = normalized(y, 16)
        zp, bp = normalized(xp, 16)
        zq, bq = normalized(yp, 16)
        growth_ok &= (
            ex == n and ey == 2 and xp == 31 and yp == (31 << (n + 1)) - 1
            and (bx, by, bp, bq) == (n - 1, n + 2, 0, n + 1)
            and zx < zy and zq < zp
            and 3 * zx + Fraction(1, 1 << bx) > 3 * zy + Fraction(1, 1 << by))
    checker.check('fixed-carry height-transfer family controls', growth_ok)


def check_long_controls(checker):
    for p, total in ((307, 487), (1009, 1600)):
        checker.check(f'prime and positive corridor cell at {p}',
                      prime(p) and total == (3**p).bit_length() and p < total < 2 * p)
        a, b = 2 * p - total + 3, 2 * total - 3 * p - 7
        word = (1, 2) * a + (2,) * b + (5,)
        f, c, _, _ = difference(word, (1,) * p, 1)
        counts = Counter(circuits(word))
        checker.check(f'prime support family at {p}',
                      len(word) == p and sum(word) == total and proper_corridor(word)
                      and counts == Counter({(2, 1): a, (1, 1): b, (1, 4): 1})
                      and a > b >= 1 and c.count(0) == 1)

        u, v = p // 4, p // 12
        t, high = p - 2 * u - v - 1, total - p - u - v + 1
        word = (1, 2) * u + (2,) * v + (1,) * t + (high,)
        f, c, _, _ = difference(word, (1,) * p, 1)
        old, new = readings(word), readings(f, c)
        counts = Counter(circuits(word))
        checker.check(f'height family parameters and circuit counts at {p}',
                      len(word) == p and sum(word) == total and high >= 3 and t >= 2
                      and proper_corridor(word)
                      and counts == Counter({(2, 1): u, (1, 1): v,
                                             (t + 1, high - 1): 1}))
        checker.check(f'height growth and first numerator reduction at {p}',
                      max(old) > conductor(word)
                      and 3 * max(new) > ((1 << (high - 1)) - 3) * max(old)
                      and 0 < new[-1] < old[-1] and max(new) > max(old))

    primes = (5, 7, 11, 13, 17, 19, 23)
    high = primes[-1] + 2
    final = tuple(high - p for p in primes) + (high,)
    excess = sum(e - 1 for e in final)
    length = excess
    while (1 << (length + 1 + excess)) > 3 ** (length + 1):
        length += 1
    word = (1,) * (length - len(final)) + final
    f, c, _, _ = difference(word, (1,) * length, 1)
    chosen = tuple(c[length - len(final) + i] for i in range(len(primes)))
    checker.check('nonsmooth family cell, corridor and distinct circuits',
                  conductor(word) > 0 and length < sum(word) < 2 * length
                  and proper_corridor(word) and len(set(circuits(word))) == len(final))
    checker.check('distinct pairwise coprime prime-to-six coefficients',
                  all(prime(p) for p in primes)
                  and chosen == tuple((1 << p) - 1 for p in primes)
                  and all(prime_to_six(n) == n and n > 1 for n in chosen)
                  and all(gcd(chosen[i], chosen[j]) == 1
                          for i in range(len(chosen)) for j in range(i)))
    labels = compress_zeros(f, c)
    checker.check('induced labels keep the whole numerator and rough parts',
                  composed_carry(labels) == (length, sum(f), carry(f, c))
                  and all(n in {prime_to_six(label[2]) for label in labels}
                          for n in chosen))


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_small_words(checker)
    check_named_arithmetic(checker)
    check_return_data(checker)
    check_long_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
