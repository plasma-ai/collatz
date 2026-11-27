"""Check L1450's finite arithmetic, interfaces, and cyclic controls.

Run from the repository root with:
uv run --no-sync python wiki/theory/g1_tower/L1450_unequal_toll_pair_exclusion/evidence/main.py

Runtime: a few seconds. Exact integers and Fractions only. Universal claims
rest on _proof.md, not on these finite ranges. No external data are read.
"""

from fractions import Fraction
from itertools import product
from math import gcd
import sys

from tools import Checker, evidence_parser


def ceiling(a, b):
    return (a + b - 1) // b


def residue(d, g, e, q=3, c=1):
    return (-c * (2**g - 1) * pow(q, -d, 2 ** (g + e))) % 2 ** (g + e)


def valuation3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def step(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2


def pair_checks(check):
    total = equalities = 0
    for d, e, f, g, h in product(
        range(1, 9), range(1, 9), range(1, 9), range(1, 6), range(1, 6)
    ):
        if e < d:
            continue
        for q, c in ((3, 1), (3, -1), (5, 1)):
            r, u = residue(d, g, e, q, c), residue(e, h, f, q, c)
            a, b, s = 2**g - 1, 2**h - 1, e - d
            mod = 2 ** min(g + e, h + f)
            label = f'{d},{e},{f},{g},{h},{q},{c}'
            check.check(f'pair congruence {label}', (b * r - a * q**s * u) % mod == 0)
            if b * r < mod and a * q**s * u < mod:
                floor = a * q**s // gcd(b, a * q**s)
                check.check(f'no wrap {label}', b * r == a * q**s * u)
                check.check(f'divisibility {label}', r % floor == 0 and r >= floor)
                equalities += 1
            total += 1
    check.check('pair domain covered', total == 21600)
    check.check('equality branch exercised', equalities == 162)
    print(f'Pair checks: {total} rows, {equalities} no-wrap equalities.')


def schedule_checks(check):
    check.check('logarithm certificates', 3**2 > 2**3 and 3**5 < 2**8 and 3**29 < 2**46)
    for d in range(500, 5001):
        e = ceiling(6 * d, 5)
        f = ceiling(6 * e, 5)
        g, h = ceiling(3 * d, 10), ceiling(3 * e, 10)
        j, jj, s = ceiling(d, 2), ceiling(e, 2), e - d
        a, b = 2**g - 1, 2**h - 1
        mod = 2 ** (g + e)
        check.check(f'modulus order {d}', h > g and h + f > g + e)
        check.check(f'Mersenne gcd {d}', gcd(a, b) == 2 ** gcd(g, h) - 1)
        check.check(f'3-primary bound {d}', 3 ** valuation3(b) <= 3 * h)
        check.check(f'subexponential bound {d}', 3 * h <= 2 ** (d // 50))
        check.check(f'first no-wrap bound {d}', b * (2**j - 1) < mod)
        check.check(f'second no-wrap bound {d}', a * 3**s * (2**jj - 1) < mod)
        check.check(f'forced floor {d}', a * 3**s // gcd(b, a * 3**s) >= 2**j)
    d, previous = 500, None
    for i in range(17):
        e, g = ceiling(6 * d, 5), ceiling(3 * d, 10)
        hit = residue(d, g, e) >= 2 ** ceiling(d, 2)
        if previous is not None:
            check.check(f'actual adjacent saturation {i}', previous or hit)
        previous, d = hit, e
    print('Schedule checks: every d=500..5000 and 17 successive residues.')


def prefix_checks(check):
    depths, gaps = [24], []
    for _ in range(5):
        gaps.append(ceiling(3 * depths[-1], 10))
        depths.append(ceiling(6 * depths[-1], 5))
    word = []
    for d, g in zip(depths, gaps):
        word.extend([1] * d + [0] * g)
    word.extend([1] * depths[-1] + [0])
    # Build the least representative by the parity-lift definition.
    n = ones = carry = 0
    for t, bit in enumerate(word):
        state = (3**ones * n + carry) // 2**t
        if state % 2 != bit:
            n += 2**t
        if bit:
            carry = 3 * carry + 2**t
            ones += 1
    # Check by direct iteration, independently of the residue construction.
    x = n
    for t, bit in enumerate(word):
        check.check(f'prefix letter {t}', x % 2 == bit)
        x = step(x)
    x, t, ones, carry = n, 0, 0, 0
    for i, (d, g) in enumerate(zip(depths, gaps)):
        e = depths[i + 1]
        r = residue(d, g, e)
        check.check(f'anchor division {i}', (x + 1) % 2**d == 0)
        m = (x + 1) // 2**d
        check.check(f'positive residue floor {i}', m % 2 == 1 and m >= r)
        lower = Fraction(2**t * (2**d * r - 1) - carry, 3**ones)
        check.check(f'exact seed transfer {i}', n >= lower)
        end = t + d + g
        while t < end:
            if word[t]:
                carry = 3 * carry + 2**t
                ones += 1
            x = step(x)
            t += 1
    print(f'Prefix checks: {len(word)} letters, seed bit length {n.bit_length()}.')


def controls(check):
    check.check('3x-1 fixed point at y=0', step(1, 3, -1) == 1)
    for q, c, seed in ((3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        x, seen, anchors = seed, set(), []
        for _ in range(100):
            if x in seen:
                break
            seen.add(x)
            y = (q - 2) * x + c
            d = (y & -y).bit_length() - 1
            m = y // 2**d
            for _ in range(d):
                x = step(x, q, c)
            g = 0
            while x % 2 == 0:
                x //= 2
                g += 1
            anchors.append((d, g, m))
        check.check(f'cycle closure {q},{c},{seed}', x == seed and bool(anchors))
        for i, (d, g, m) in enumerate(anchors):
            e, _, mm = anchors[(i + 1) % len(anchors)]
            check.check(f'cycle reset {q},{c},{seed},{i}', mm * 2 ** (e + g) == q**d * m + c * (2**g - 1))
    print('Controls: six positive-depth cycles and the separate y=0 fixed point.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    pair_checks(check)
    schedule_checks(check)
    prefix_checks(check)
    controls(check)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
