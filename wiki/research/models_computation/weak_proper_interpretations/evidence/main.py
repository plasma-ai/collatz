"""Exact finite paths, controls and three-carry matrix-boundary tests.

Checks positive integer paths used by the format obstructions, the bounded
3x-1 and 5x+1 control cycles, multiplication by three plus two through 10000,
its noncommuting matrix boundary convention through 128, and full carry-system
ranks for 32 fixed three-state pairs. Integer, rational and finite-field
arithmetic only; full run takes a few seconds. No invariant cone or
universal weak interpretation is asserted by these finite tests.
"""

from collections import Counter

from tools import Checker, evidence_parser
from util.carry_samples import check_carry_samples


def shortcut(n, multiplier=3, offset=1):
    return n // 2 if n % 2 == 0 else (multiplier * n + offset) // 2


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def matvec(a, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in a)


def run(checker):
    path41 = [
        41,
        62,
        31,
        47,
        71,
        107,
        161,
        242,
        121,
        182,
        91,
        137,
        206,
        103,
        155,
        233,
        350,
        175,
        263,
        395,
        593,
        890,
        445,
        668,
        334,
        167,
    ]
    path27 = [27] + path41[: path41.index(445) + 1]
    for name, path in (
        ('three to four', [3, 5, 8, 4]),
        ('nine to seventeen', [9, 14, 7, 11, 17]),
        ('twenty-seven to four-forty-five', path27),
        ('forty-one to one-sixty-seven', path41),
    ):
        checker.check(name, all(b == shortcut(a) for a, b in zip(path, path[1:])))
    checker.check('ttft binary extension', bin(445)[3:] == bin(27)[3:] + '1101')
    checker.check('tt binary extension', bin(167)[3:] == bin(41)[3:] + '11')
    for name, path, multiplier, offset in (
        ('bounded minus control', [5, 7, 10, 5], 3, -1),
        ('bounded five control', [13, 33, 83, 208, 104, 52, 26, 13], 5, 1),
    ):
        checker.check(
            name,
            path[0] == path[-1]
            and all(
                b == shortcut(a, multiplier, offset) for a, b in zip(path, path[1:])
            ),
        )
    cycle = [('f1', '0t'), ('t0', '1t'), ('t1', '2f'), ('f2', '1f')]
    checker.check(
        'four-carry multiset cycle',
        all(
            Counter(right) == Counter(cycle[(i + 1) % 4][0])
            for i, (_, right) in enumerate(cycle)
        ),
    )

    transitions = {
        (c, bit): ((3 * bit + c) % 2, (3 * bit + c) // 2)
        for c in range(3)
        for bit in range(2)
    }
    checker.check(
        'three-carry closure',
        all(next_carry in range(3) for _, next_carry in transitions.values()),
    )
    matrices = (((1, 2), (0, 1)), ((1, 0), (3, 1)))
    initial = (2, 1)
    checker.check(
        'matrix test is noncommuting', matmul(*matrices) != matmul(*reversed(matrices))
    )

    def from_lsb(bits):
        if not bits or bits[-1] != 1:
            raise ValueError('missing actual leading digit')
        product = ((1, 0), (0, 1))
        for bit in bits[:-1]:
            product = matmul(product, matrices[bit])
        return matvec(product, initial)

    def direct(n):
        state = initial
        for bit in bin(n)[3:]:
            state = matvec(matrices[int(bit)], state)
        return state

    arithmetic_ok = invariant_ok = boundaries_ok = True
    for m in range(1, 10001):
        bits = [int(x) for x in bin(m)[2:][::-1]]
        carry, emitted = 2, []
        for r, bit in enumerate(bits, 1):
            digit, carry = transitions[carry, bit]
            emitted.append(digit)
            low = sum(d * 2**i for i, d in enumerate(emitted))
            invariant_ok &= 3 * (m % 2**r) + 2 == low + 2**r * carry
        while carry:
            emitted.append(carry % 2)
            carry //= 2
        arithmetic_ok &= sum(d * 2**i for i, d in enumerate(emitted)) == 3 * m + 2
        if m <= 128:
            boundaries_ok &= from_lsb(bits) == direct(m)
            boundaries_ok &= from_lsb(emitted) == direct(3 * m + 2)
    checker.check('arithmetic relation through ten thousand', arithmetic_ok)
    checker.check('carry invariant at every tested prefix', invariant_ok)
    checker.check(
        'both matrix boundaries through one hundred twenty-eight', boundaries_ok
    )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        run(checker)
        check_carry_samples(checker)
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('exact finite obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
