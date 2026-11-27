"""Exact finite certificate for L9251's ternary capacity bound.

From the repository root:
  uv run --no-sync python wiki/theory/models_computation/L9251_ternary_capture_capacity/evidence/main.py

Checks four cyclic rational transfer systems, all negative-shadow first paths
for 2<=v<=6650, the low-cost heads, and the exact geometric-tail bound.
Python integers and Fraction only; no external inputs. Normally under one second.
Unresolved finite paths fail, including under python -O. This checks the finite
arithmetic, not the infinite proof or Collatz.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def transfer_values(checker):
    previous = [Fraction(1)]
    p = Fraction(1, 16)
    for depth in range(1, 5):
        modulus = 3**depth
        oldmod = modulus // 3
        costs = []
        for x in range(modulus):
            if x % 3 == 0:
                value = Fraction(9, 16) * previous[(4 * x // 3) % oldmod]
            elif x % 3 == 2:
                value = Fraction(9, 4) * previous[((2 * x - 1) // 3) % oldmod]
            else:
                value = Fraction(0)
            costs.append(value)
        orbit = []
        x = 0
        for _ in range(modulus):
            orbit.append(x)
            x = (4 * x + 2) % modulus
        checker.check(
            f'P cycle modulo {modulus}', x == 0 and len(set(orbit)) == modulus
        )
        value = sum(
            (p**i * costs[x] for i, x in enumerate(orbit)), Fraction(0)
        ) / (1 - p**modulus)
        current = [Fraction(0)] * modulus
        for x in orbit:
            current[x] = value
            value = (value - costs[x]) / p
        checker.check(
            f'complete transfer equation at depth {depth}',
            value == current[0]
            and all(
                current[x] == costs[x] + p * current[(4 * x + 2) % modulus]
                for x in range(modulus)
            ),
        )
        checker.check(
            f'positive normalized transfer weights at depth {depth}',
            min(current) > 0 and sum(current, Fraction(0)) == modulus,
        )
        previous = current
    return previous


def first_path(v):
    x = -v - 1
    seen = set()
    a = b = 0
    while x != -3 and x not in seen:
        if len(seen) >= 10000 or x.bit_length() > 4096:
            raise RuntimeError(f'unresolved finite shadow v={v}')
        seen.add(x)
        if x % 2:
            x = (3 * x + 1) // 2
            a += 1
            b += 1
        elif x % 4:
            x = (x - 2) // 4
            b += 2
        else:
            x = 3 * x // 4
            a += 1
            b += 2
    return (a, b) if x == -3 else None


def forward(x):
    if x % 2:
        return (3 * x + 1) // 2
    if x % 4:
        return (x - 2) // 4
    return 3 * x // 4


def research_examples(checker):
    slope, offset = Fraction(1), Fraction(0)
    for letter in 'PVPVVUVVVVV':
        if letter == 'P':
            slope, offset = 4 * slope, 4 * offset + 2
        elif letter == 'U':
            slope, offset = 4 * slope / 3, 4 * offset / 3
        else:
            slope, offset = 2 * slope / 3, (2 * offset - 1) / 3
    checker.check(
        'paying inverse affine formula',
        slope == Fraction(16384, 19683)
        and offset == Fraction(-9795, 19683)
        and (16384 * 10110 - 9795) % 19683 == 0,
    )
    checker.check(
        'normalized h=70 cylinder congruences',
        (pow(2, 70, 1458) - 1) % 1458 == 249
        and pow(2, 3 * 249, 6561) == 2483
        and (12 * 2483 - 3) % 19683 == 10110,
    )
    for initial, steps in ((6141, 25), (4093, 52)):
        x = initial
        for _ in range(steps):
            x = forward(x)
        checker.check(f'ordinary later-tail witness from {initial}', x == 8)
    for multiplier, sign, cycle in (
        (3, -1, (1,)),
        (3, -1, (5, 7)),
        (5, 1, (1, 3)),
        (5, 1, (13, 33, 83)),
    ):
        actual = []
        for x in cycle:
            y = multiplier * x + sign
            while y % 2 == 0:
                y //= 2
            actual.append(y)
        checker.check(
            f'native control {multiplier}x{sign:+}: {cycle}',
            tuple(actual) == cycle[1:] + cycle[:1],
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    values = transfer_values(checker)
    checker.check('direct bound B4(-15)<1/20', values[-15 % 81] < Fraction(1, 20))
    checker.check('maximum B4 below 26', max(values) < 26)
    vmax = (2 * 3**20) // 2**20
    checker.check('complete finite shadow domain ends at 6650', vmax == 6650)
    heads = []
    try:
        for v in range(2, vmax + 1):
            counts = first_path(v)
            if counts is None:
                continue
            a, b = counts
            d = 2 * b - 3 * a
            if a % 2 == 0 and d <= 20:
                if d < 0:
                    raise RuntimeError(f'negative shadow cost at v={v}')
                heads.append((v, a, b, d))
    except RuntimeError as exc:
        checker.check('all finite first-hit paths resolved', False, str(exc))
        return checker.finish()
    checker.check('all finite first-hit paths resolved', True)
    checker.check('complete finite head count', len(heads) == 258)
    checker.check(
        'only three heads below d=6',
        [(v, d) for v, _, _, d in heads if d < 6] == [(2, 0), (4, 2), (9, 4)],
    )
    total = Fraction(0)
    for v, _, _, d in heads:
        k = 2 ** (d // 2)
        total += values[(-12 * k - v - 1) % 81] / (k * k)
    checker.check('finite head sum below 7/80', total < Fraction(7, 80))
    tail = Fraction(832, 7) * Fraction(3, 4) ** 22
    checker.check(
        'infinite tail gives bound below 3/10',
        Fraction(7, 80) + tail < Fraction(3, 10),
    )
    research_examples(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
