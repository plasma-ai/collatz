"""Exact finite controls for L4903, with all ten input lengths retained here.

From the repository root: uv run --no-sync python -O <this path>.
Check k=2**j, j=0,...,9, using exact integer arithmetic and tools.Checker.
No files are read or written. The infinite assertion uses the written proof.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

MACROS = ('1101110', '1110110')
HALF_LENGTHS = (1, 2, 4, 8, 16, 32, 64, 128, 256, 512)


def tau(i: int) -> int:
    """Return binary digit parity."""
    return i.bit_count() % 2


def affine(bits: str) -> tuple[int, int, int]:
    """Compute numerator coefficient, deposit and denominator from the bits."""
    a, e, q = 1, 0, 1
    for bit in bits:
        if bit == '1':
            a *= 3
            e *= 3
        else:
            e += q
        q *= 2
    return a, e, q


def main() -> int:
    """Rebuild the exact prefixes and their least positive integer realizers."""
    evidence_parser(__doc__, quick=False).parse_args()
    checks = Checker()
    checks.check('23 macro', affine(MACROS[0]) == (243, 172, 128))
    checks.check('32 macro', affine(MACROS[1]) == (243, 136, 128))
    for k in HALF_LENGTHS:
        bits = ''.join('1' * (2 + tau(i)) + '0' for i in range(4 * k))
        encoded = ''.join(MACROS[tau(i)] for i in range(2 * k))
        u = [tau(i) for i in range(k)]
        checks.check(f'k={k}: macro grouping', bits == encoded)
        checks.check(
            f'k={k}: complementary halves',
            [tau(i) for i in range(k, 2 * k)] == [1 - a for a in u],
        )
        upper, lower = 243**k, 128**k
        r = (upper - lower) // 115
        eu, q = 0, 1
        for a in u:
            eu = 243 * eu + q * (172 if a == 0 else 136)
            q *= 128
        aa = 115 * (upper + lower)
        bb = 115 * eu + 308 * lower
        a, e, q = affine(bits)
        checks.check(
            f'k={k}: complete period content',
            (a - q, e) == (r * aa, r * bb),
        )
        checks.check(
            f'k={k}: positive form and odd cancellation',
            aa > 0 and bb > 0 and aa % 2 == 1 and r % 2 == 1,
        )
        checks.check(f'k={k}: height bound', aa + bb < 2 ** (8 * k + 10))
        z = (-e * pow(a, -1, q)) % q
        if z < 2:
            z += q
        value, legal = z, True
        for bit in bits:
            odd_step = bit == '1'
            legal = legal and ((value % 2 == 0) == odd_step)
            value = 3 * value // 2 if odd_step else (value + 1) // 2
            legal = legal and value >= 2
        checks.check(f'k={k}: complete literal positive realization', legal)
        checks.check(
            f'k={k}: original-seed precision and endpoints',
            q == 2 ** (14 * k)
            and (aa * z + bb) % q == 0
            and r * (aa * z + bb) == q * (value - z),
        )
        exponent = 6 * k - 10
        checks.check(
            f'k={k}: source height consequence',
            z > 2**exponent if exponent >= 0 else z * 2 ** (-exponent) > 1,
        )
        print(
            f'k={k}, parity length={len(bits)}, source bits={z.bit_length()}, '
            f'height bits={(aa + bb).bit_length()}, surplus>{exponent}'
        )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
