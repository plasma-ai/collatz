"""Check finite arithmetic for prescribed parities before unrestricted contact.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/evidence/main.py
Allow a few seconds. Use --quick for suffix lengths 1 to 2 instead of
1 to 5 and skip the ternary enumeration. Both modes check six cuts per
suffix, the constants and the two block words at order four. Arithmetic
is integral or rational, with no data files. These checks do not certify
the absence of all other visitors or the count of starts.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser, syr_step, t_step, word_affine


def check_constants(checker: Checker) -> None:
    """Check the inverse bounds and the losses at the least possible k."""
    checker.check(
        'Contraction, split after 5D and upper bound on the residual',
        4 * F(2, 3) ** 4 == F(64, 81) < 1
        and F(8, 9) * F(2, 3) ** 8 < F(1, 16)
        and 2 * F(2, 3) ** 15 < F(1, 10)
        and (2 - F(2, 3) * F(17, 16)) * 2 - F(1, 3) > 2,
    )
    cuts = 2 * F(21, 10) ** 2 / 20 + 5 * F(3, 2) ** 12 * F(3, 4) ** 52
    checker.check(
        'Squared inverse slopes and stopped classes',
        cuts < F(9, 20) and F(4, 3) ** 2 * cuts < F(4, 5),
    )
    # The comparison theta^4 < 7/8 reduces to 4 sqrt(3) < 7.
    checker.check(
        'Square-root moment and the forward additive term',
        4**2 * 3 < 7**2 and F(7, 8) ** 16 < F(1, 8) and F(3, 2) ** 192 < 2 ** (513 - 6),
    )
    checker.check(
        'Slope gap at the duration cutoff and rounding on extra trits',
        6**192 < 2**497
        and 3 * 2**498 < 2**512
        and 3**32 < 2**51
        and 3**192 < 2**308,
    )
    k = 20
    rounding = F(2) ** (52 - 203 * k)
    late = F(12 * 192 * k * 3**32, 2 ** (4 * k))
    checker.check(
        'Both relative losses at k=20 and the ratio for late targets',
        max(rounding, late) < F(1, 2**13)
        and rounding + late < F(71, 10**6)
        and F(k + 1, 16 * k) < 1,
    )


def gap_list(x: int, count: int) -> tuple[int, list[int]]:
    """Follow count odd returns and retain their shortcut durations."""
    gaps = []
    for _ in range(count):
        x, gap = syr_step(x)
        gaps.append(gap)
    return x, gaps


def check_suffix(w: tuple[int, ...]) -> bool:
    """Realize the prefix and replay six lifted paths through the two cuts."""
    zeros = 1 + w.count(0)
    h = 7 * zeros + 8
    a = 1 + 2 * zeros + sum(w)
    word = (1,) * (h + 1) + (0,) + (1,) * (2 * zeros) + w
    k = len(word)
    binary = 2 ** (k + 1)
    ternary = 3**32
    # Solve for the class with one more odd bit and n = 1 mod 3^32.
    ones, offset = word_affine(word + (1,))
    residue = -offset * pow(3**ones, -1, binary) % binary
    z = (residue - 1) * pow(ternary, -1, binary) % binary
    lower = 2 ** (512 * k)
    n = lower + (1 + ternary * z - lower) % (binary * ternary)
    states = [n]
    for _ in range(k):
        states.append(t_step(states[-1]))
    y = states[-1]
    if not (
        k == len(w) + 9 * zeros + 10
        and lower <= n < 2 * lower
        and n % ternary == 1
        and tuple(x % 2 for x in states) == word + (1,)
        and len(set(states)) == k + 1
        and t_step((4 * n - 1) // 3) == 2 * n
    ):
        return False

    slope = F(3**a, 2 ** (a + zeros))
    residual = y + 1 - slope * F(3, 2) ** h * (n + 1)
    if not (0 < residual < 2 * slope and residual.denominator == 2 ** (a + zeros - 1)):
        return False

    # The first five residuals give A=1. The last gives A=5 and delta=2.
    for j in (1, 3, 5, 7, 9, 91):
        target, gaps = gap_list(j, 32)
        duration = sum(gaps)
        if j < 11:
            delta = 0
            if target != 1 or gaps[6:] != [2] * 26 or gap_list(j, 6)[0] != 1:
                return False
        else:
            delta = 2
            if (target, duration) != (5, 55):
                return False
        source = 2 ** (delta + duration) * ((n - 1) // ternary) + j
        cut, actual = gap_list(source, 32)
        if actual != gaps or cut != 2**delta * (n - 1) + target:
            return False
        end, rest = gap_list(cut, h + a)
        if end != y or sum(rest) != k + delta:
            return False
        if j * 10 * ternary >= 21 * 2 ** (delta + duration):
            return False
    return True


def check_stop(checker: Checker) -> None:
    """Test every extra trit class for the first all-odd stop at j=91."""
    gamma = F(2**57, 3**32)
    checker.check(
        'First crossing at eleven inverse odd steps',
        gamma * F(2, 3) ** 11 <= F(4, 3) < gamma * F(2, 3) ** 10
        and F(1, 3**11) <= F(4, 3) ** 2 / gamma**2 * F(3, 4) ** 11,
    )
    accepted = []
    for z in range(3**11):
        value = 2**57 * z + 91
        for _ in range(11):
            value, rem = divmod(2 * value - 1, 3)
            if rem:
                break
        else:
            accepted.append(z)
    expected = -92 * pow(2**57, -1, 3**11) % 3**11
    checker.check(
        'Exactly the predicted class among all 3^11 residues', accepted == [expected]
    )


def check_blocks(checker: Checker) -> None:
    """Verify the phase test and both examples at q=4."""
    positions = ({2, 5}, {2, 6})
    blocks = [tuple(int(i not in zeros) for i in range(20)) for zeros in positions]
    allowed = {(i - 2) % 20 for i in positions[0] | positions[1]}
    cycle = '0000100110101111'
    cyclic = cycle + cycle[:3]
    periodic = blocks[0] * 16
    varied = sum((blocks[int(bit)] for bit in cycle), ())
    checker.check(
        'Block phases and distinct windows of length 100 at order four',
        {d for d in allowed if -d % 20 in allowed} == {0}
        and len({cyclic[i : i + 4] for i in range(16)}) == 16
        and len(periodic) == len(varied) == 320
        and sum(periodic) == sum(varied) == 288
        and periodic[:-20] == periodic[20:]
        and len({varied[i : i + 100] for i in range(221)}) == 221,
    )


def main() -> int:
    """Run the exact checks and report the suffix range tested."""
    args = evidence_parser('Check the cuts before unrestricted contact.').parse_args()
    checker = Checker()
    check_constants(checker)
    limit = 2 if args.quick else 5
    count = 0
    for length in range(1, limit + 1):
        for w in product((0, 1), repeat=length):
            if not check_suffix(w):
                checker.check(f'Prefix or cut for suffix {w}', False)
                return checker.finish()
            count += 1
    checker.check(
        f'Six lifted cuts on all {count} suffixes of lengths 1 to {limit}',
        count == (6 if args.quick else 62),
    )
    if not args.quick:
        check_stop(checker)
    check_blocks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
