"""Check the first descent cone and conditional constants in L14472.

Run from the repository root with its installed tools package.
Full mode covers all stated slices. Quick mode samples smaller
rectangles and includes the least positive logarithm witness.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction

from tools import Checker, evidence_parser

MODULUS = 1 << 128
MASK = MODULUS - 1
PERIOD = 1 << 126
WITNESS = (4660377413715857819105918907948, 558481, 9)


def first_runs(limit: int, checker: Checker) -> None:
    """Skip intervals certified impossible by a retained high bit."""
    count = 0
    candidates = []
    cone = []
    mask = (1 << (5 * limit + 8)) - 1
    third = pow(3, -1, mask + 1)
    inv = third
    for a in range(1, limit + 1):
        inv = (inv * third) & mask
        for e in range(2, a + 2):
            offset = 6 * a + 15 * (e - 2)
            b = offset // 24 + 1
            last = (50 * (a - e + 2) - 1) // 11
            if last < b:
                break
            count += last - b + 1
            residue = (inv - (inv << (e - 1))) & ((1 << (last + e + 1)) - 1)
            while b <= last:
                r = residue & ((1 << (b + e)) - 1)
                bound = (35 * (r.bit_length() - 1) + offset) // 24
                if b <= bound:
                    b = bound + 1
                    continue
                if (residue >> (b + e)) & 1:
                    v, rem = divmod(3 ** (a + 1) * r + (1 << (e - 1)) - 1, 1 << (b + e))
                    checker.check('odd quotient', rem == 0 and v % 2 == 1)
                    candidates.append((a, r, b, e, v))
                    if r**35 < 1 << (24 * b - offset):
                        cone.append((a, r, b, e, v))
                        checker.check(
                            'cost',
                            (3 ** (b + 1) * v + 1) ** 3 << (3 * b)
                            <= r**10 << (6 * a + 6),
                        )
                b += 1
    checker.check(
        'cone positions',
        count == (10104670 if limit == 256 else 5116969988),
        str(count),
    )
    checker.check(
        'bit candidates',
        candidates == [(1, 7, 4, 2, 1), (4, 5, 4, 2, 19), (11, 1, 5, 5, 519)],
    )
    checker.check('unique cone row', cone == [(11, 1, 5, 5, 519)])


def logarithms(limit: int, checker: Checker) -> None:
    """Sort the signed logarithms and find the circular predecessors."""
    tables = []
    for shift in range(0, 125, 12):
        width = min(12, 125 - shift)
        size = 1 << width
        step = pow(9, 1 << shift, MODULUS)
        value = 1
        table = {}
        for digit in range(size):
            key = (value >> (shift + 3)) & (size - 1)
            table[key] = (digit << (shift + 1), pow(value, -1, MODULUS))
            value = (value * step) & MASK
        checker.check(f'digit bijection at {shift}', len(table) == size)
        tables.append((shift + 3, size - 1, table))

    def signed_log(value: int) -> tuple[int, int]:
        sign = 1 if value % 8 in (1, 3) else -1
        value = (value * sign) & MASK
        exponent = int(value % 8 == 3)
        if exponent:
            value = value * ((MODULUS * 2 + 1) // 3) & MASK
        for shift, mask, digit_table in tables:
            power, factor = digit_table[(value >> shift) & mask]
            exponent += power
            value = (value * factor) & MASK
        if value != 1:
            raise ArithmeticError('signed logarithm did not reduce to one')
        return sign, exponent

    groups: dict[int, list[tuple[int, int]]] = {1: [], -1: []}
    for r in range(1, limit, 2):
        if r % 3:
            sign, exponent = signed_log(r)
            groups[sign].append((exponent, r))
    for group in groups.values():
        group.sort()

    count = 0
    least = (PERIOD, 0, 0)
    for e in range(2, 130):
        sign, exponent = signed_log(1 - (1 << (e - 1)))
        group = groups[sign]
        count += len(group)
        index = bisect_left(group, (exponent, 0))
        prior, r = group[index - 1]
        least = min(least, ((exponent - prior) % PERIOD, r, e))
    checker.check(
        'signed roots', count == (87298 if limit == 4096 else 22369538), str(count)
    )
    checker.check('positive root gap', least[0] > 2**48, str(least))
    if limit == 2**20:
        checker.check('least positive root', least == WITNESS, str(least))
    power, r, e = WITNESS
    checker.check(
        'substitution', (pow(3, power, MODULUS) * r + (1 << (e - 1)) - 1) % MODULUS == 0
    )


def main() -> int:
    """Run exact finite checks and the scalar inequalities."""
    quick = evidence_parser('Check both first descent slices.').parse_args().quick
    checker = Checker()
    first_runs(256 if quick else 2048, checker)
    logarithms(4096 if quick else 2**20, checker)
    checker.check('lift exclusion', 3**35 > 64 * 512)
    checker.check('tail', 270400 * 20 * 52**4 < 2**48 and 53**4 < 2 * 52**4)
    checker.check('log bound', 3**200 < 2**317)
    alpha = Fraction(317, 200)
    for p, q, budget in ((7, 6, 90), (19, 16, 33), (119, 100, 26), (1197, 1000, 7)):
        delta = 1 - Fraction(q, p)
        first = 6 - 3 * alpha * (1 + alpha * delta)
        source = 7 - 3 * alpha * (1 + delta)
        cost = 3 * alpha * (alpha + 2 * delta + Fraction(budget * q, p))
        checker.check(
            f'conditional budget {p}/{q}',
            first > 0 and source > 0 and cost < 2049 * first + 20 * source,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
