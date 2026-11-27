"""Exact finite checks of the sparse two-value construction in L3311.

Run from the repository root with uv run --no-sync python followed by this
path. Three support families, five prefix lengths and three multiplier/depth
pairs are checked through 24 coefficients, with three look-ahead terms.
The prescribed seed-seven bank is a separate case. Inputs are reconstructed;
there is no cached witness or quick mode. Runtime is a few seconds.
The infinite assertions use the written proof.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def val2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1 if x else None


def residue(x, modulus):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def support(kind, count):
    positions = [0]
    for j in range(1, count + 1):
        if kind == 'thue':
            gap = j + 1 + j.bit_count() % 2
        elif kind == 'square':
            gap = (j + 1) ** 2 + j.bit_count() % 2
        elif kind == 'slow':
            gap = 1 + (j + 1) // 3 + j.bit_count() % 2
        else:
            raise ValueError(kind)
        positions.append(positions[-1] + gap)
    return positions


def case(kind, prefix, a, depth, prescribed=None):
    count = 24
    positions = support(kind, count + 3)
    xi = F(2, a)
    partial = sum((2**j * xi ** positions[j] for j in range(prefix)), F(0))
    order = positions[prefix] + prefix
    modulus = 2 ** (order + 2)
    target = residue(partial + F(2**order, a ** positions[prefix]), modulus)
    bank = -target * pow(a**depth, -1, modulus) % modulus
    if prescribed is not None:
        require(prescribed > 0 and prescribed % 2, 'prescribed positive odd bank')
        require(prescribed % modulus == bank, 'prescribed compatible bank')
        bank = prescribed
    require(bank > 0 and bank % 2, 'positive odd bank')
    target = -(a**depth) * bank
    tail = target
    raw = []
    rational_tail = F(target)
    for j in range(count + 3):
        gap = positions[j + 1] - positions[j]
        q = 2 ** (gap + 1)
        require(tail < 0 and tail % 2, 'negative odd current tail')
        if j < prefix:
            odd_part = 1
        else:
            lower = (2 * a ** (positions[j] - positions[j - 1]) if j > prefix else 0) + 3
            odd_part = (tail - q) % (2 * q)
            if odd_part < lower:
                odd_part += 2 * q * ((lower - odd_part + 2 * q - 1) // (2 * q))
            require(lower <= odd_part < lower + 2 * q, 'positive margin and size bound')
        require(odd_part > 0 and odd_part % 2, 'raw positive odd coefficient')
        require((tail - odd_part) % q == 0, 'integral tail division')
        tail = a**gap * ((tail - odd_part) // q)
        require(tail < 0 and tail % 2, 'negative odd next tail')
        rational_tail -= 2**j * odd_part * xi ** positions[j]
        require(
            rational_tail == 2 ** (j + 1) * xi ** positions[j + 1] * tail,
            'exact one-bank rational telescope',
        )
        raw.append(odd_part)
    require(raw[prefix] % 4 == 1, 'initial boundary compatibility')
    bits = [0] * len(raw)
    raw_sum = sum(2**j * b for j, b in enumerate(raw))
    correction = 0
    require((-1 - raw_sum) % 2 ** (prefix + 2) == 0, 'boundary start precision')
    for j in range(prefix, count + 1):
        gap = positions[j + 1] - positions[j]
        at_one = 2 ** (j + 2) * (2**gap - a**gap)
        require(val2(at_one) == j + 2, 'boundary correction valuation')
        require(
            2**gap * xi ** positions[j] == a**gap * xi ** positions[j + 1],
            'exact vanishing at bank point',
        )
        error = -1 - raw_sum - correction
        require(error % 2 ** (j + 2) == 0, 'current correction precision')
        bits[j] = (error // 2 ** (j + 2)) % 2
        correction += bits[j] * at_one
        require((-1 - raw_sum - correction) % 2 ** (j + 3) == 0, 'next correction precision')
    final = []
    for j in range(count):
        gap = positions[j + 1] - positions[j]
        odd_part = raw[j] + 2 ** (gap + 2) * bits[j]
        if j > prefix:
            odd_part -= 2 * a ** (positions[j] - positions[j - 1]) * bits[j - 1]
        require(odd_part > 0 and odd_part % 2, 'corrected positive odd coefficient')
        require(odd_part == 1 if j < prefix else odd_part >= 3, 'prefix and forced defect')
        final.append(odd_part)
    at_xi = F(0)
    at_one = 0
    for k, odd_part in enumerate(final, 1):
        at_xi += 2 ** (k - 1) * odd_part * xi ** positions[k - 1]
        at_one += 2 ** (k - 1) * odd_part
        error = F(target) - at_xi
        require(
            val2(error.numerator) - val2(error.denominator) == positions[k] + k,
            'corrected bank residual order',
        )
        require(val2(at_one + 1) == k, 'corrected boundary residual order')
        carry = (at_one + 1) // 2**k
        require(carry > 0 and carry % 2, 'positive odd boundary carry')
        require(carry == 1 if k <= prefix else carry > 1, 'ordinary power identity fails')
    original_bank = 2**depth * bank
    require(xi**depth * target == -original_bank, 'one original integer bank')
    if prescribed == 1 and (a, depth) == (3, 3):
        require(original_bank == 8, 'seed-seven root retained')
        require(final[:3] == [21, 143, 105], 'seed-seven nonliteral witness')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for kind in ('thue', 'square', 'slow'):
        for a, depth in ((3, 1), (3, 3), (5, 1)):
            for prefix in (0, 1, 4, 8, 16):
                case(kind, prefix, a, depth)
    case('thue', 0, 3, 3, prescribed=1)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
