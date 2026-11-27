"""Exact finite checks of L3310's prescribed-bank construction.

Run from the repository root with uv run --no-sync python followed by this
path. The full domain is three support families, prefix lengths 0,1,4,8,16,
twelve further coefficients, and the M=5 adjustment control. All arithmetic
is integral or rational; no cached inputs are read. Runtime is a few seconds.
The infinite assertions require the accompanying proof.
"""

from fractions import Fraction
from math import isqrt

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def support(kind, count):
    positions = [0]
    for j in range(1, count + 1):
        if kind == 'thue':
            gap = 1 + j + j.bit_count() % 2
        elif kind == 'square':
            gap = (j + 1) ** 2 + j.bit_count() % 2
        elif kind == 'plateau':
            gap = 1 + isqrt(j)
        else:
            raise ValueError(kind)
        positions.append(positions[-1] + gap)
    return positions


def case(kind, prefix, prescribed=1):
    positions = support(kind, prefix + 12)
    if prefix:
        value_order = positions[prefix] + prefix
        modulus = 2 ** (value_order + 1)
        partial = sum(
            2 ** (j + positions[j]) * pow(3, -positions[j], modulus)
            for j in range(prefix)
        ) % modulus
        bank = (-(partial + 2**value_order) * pow(3, -1, modulus)) % modulus
    else:
        bank = prescribed
    require(bank > 0 and bank % 2, 'positive odd bank')
    tail = -3 * bank
    residual = Fraction(tail)
    odd_parts = []
    adjusted = False
    for j, (position, following) in enumerate(zip(positions, positions[1:])):
        gap = following - position
        modulus = 2 ** (gap + 1)
        if j < prefix:
            odd_part = 1
        else:
            odd_part = tail % modulus
            if ((tail - odd_part) // modulus) % 2 == 0:
                odd_part += modulus
            if j == prefix and odd_part == 1:
                odd_part += 2 * modulus
                adjusted = True
        require(0 < odd_part < 2 ** (gap + 3) and odd_part % 2, 'odd-part bound')
        require((tail - odd_part) % modulus == 0, 'integral tail division')
        next_tail = ((tail - odd_part) // modulus) * 3**gap
        require(next_tail < 0 and next_tail % 2, 'negative odd next tail')
        coefficient = 2**j * odd_part
        require(coefficient % 2 ** (j + 1) == 2**j, 'exact coefficient valuation')
        residual -= Fraction(coefficient * 2**position, 3**position)
        require(
            residual == Fraction(2 ** (j + 1 + following) * next_tail, 3**following),
            'one-bank rational telescoping identity',
        )
        odd_parts.append(odd_part)
        tail = next_tail
    require(odd_parts[:prefix] == [1] * prefix, 'literal finite prefix')
    require(odd_parts[prefix] > 1, 'explicit violation of the literal reset rule')
    if kind == 'thue' and prefix == 4:
        require((2 * bank, odd_parts[4]) == (1020042, 43), 'four-term witness')
    if kind == 'thue' and prefix == 8:
        require((2 * bank, odd_parts[8]) == (411012623644987530, 4057), 'eight-term witness')
    if kind == 'thue' and prefix == 0 and prescribed == 1:
        require(odd_parts[:3] == [13, 5, 15], 'small fixed-bank witness')
    if prescribed == 5 and prefix == 0:
        require(adjusted and odd_parts[0] == 33, 'required nonliteral adjustment')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for kind in ('thue', 'square', 'plateau'):
        for prefix in (0, 1, 4, 8, 16):
            case(kind, prefix)
    case('thue', 0, prescribed=5)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
