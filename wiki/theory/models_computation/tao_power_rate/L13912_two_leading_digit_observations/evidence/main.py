"""Check the low part of the product divided by the terminal mantissa.

From the claim directory run uv run --no-sync python evidence/main.py.
Full mode checks every odd start in [3, 2^24) with exact integers and
the repository tools. Allow one minute and about 100 MB. Quick mode
checks only the scalar bounds assuming the reported maximum. Neither
mode rechecks the high range of L13889 or the distributional inputs.
"""

from __future__ import annotations

from array import array

from tools import Checker, evidence_parser

SCALE = 2**32
PEAK = 4_639_348_174
LIMIT = 2**24


def low_products(chk: Checker) -> None:
    """Bound all prefixes before reaching one, rounding upwards."""
    upper = array('Q', [0])
    for x in range(3, LIMIT, 2):
        z = x
        steps = 0
        den = x
        best = 0
        while z >= x:
            num = SCALE << (steps + z.bit_length() - 1)
            best = max(best, (num + den - 1) // den)
            z = 3 * z + 1
            gap = (z & -z).bit_length() - 1
            steps += gap
            if steps > 4096:
                chk.check(f'Descent from {x} within 4096 shortcuts', False)
                return
            z >>= gap
            den *= 3
        tail = (upper[z // 2] * z) << steps
        upper.append(max(best, (tail + den - 1) // den))

    peak = max(upper)
    site = 2 * upper.index(peak) + 1
    print('Entries including one, maximum numerator, first site:', len(upper), peak, site)
    chk.check('Odd starts below the cutoff', (len(upper), peak, site) == (LIMIT // 2, PEAK, 27))


def main() -> int:
    """Check the finite maximum and the inequalities used with it."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    if args.quick:
        print('Partial check only. Assuming the low product maximum.')
    else:
        low_products(chk)
    chk.check('Low ratio', 10 * PEAK < 11 * SCALE)
    chk.check('Order of the two gaps', 3**41 < 2**65 and 2**84 < 3**53)
    chk.check('Largest gap', 2**19 < 3**12 and 64 * 3**12 < 65 * 2**19)
    chk.check('Input cell', 29 * 65**2 < 30 * 64**2)
    chk.check('No wrap on a simple path', 77 * 45 < 58 * 60)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
