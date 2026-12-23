"""Check the finite comparisons for first contact after one adjacent exchange.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/main.py
Allow tens of seconds. Integer and rational arithmetic uses the repository
tools and no data files. Check the 50 shifted words, the constants, four
translated pairs and the maximum of twice the odd count minus time over
all prefixes of each odd start below 14 million. With --quick the last
test stops below 20,480. The limiting proportions require the proof.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser, t_step, word_affine


def representative(word: str) -> int:
    """Find the positive binary representative of a word starting odd."""
    count, offset = word_affine(tuple(map(int, word)))
    modulus = 2 ** len(word)
    return -offset * pow(3**count, -1, modulus) % modulus


def check_shifts(checker: Checker) -> None:
    """Compare each suffix with the path from four higher until a deficit."""
    hits = {}
    for j in (7, 8):
        for k in range(25):
            word = '110' * k + '101' * j + '110' * (12 - j)
            x = representative(word)
            y = x + 4
            lead = 0
            first = None
            for t, bit in enumerate(word, 1):
                if x % 2 != int(bit):
                    checker.check(f'Incorrect representative at {(j, k, t)}', False)
                    return
                if first is None and lead >= 0:
                    lead += y % 2 - x % 2
                    y = t_step(y)
                    if lead == 0 and y == t_step(x):
                        first = t
                x = t_step(x)
            hits[j, k] = first

    expected = {
        (j, k): 3 * k + 35 if j == 8 and 7 <= k <= 10 else None
        for j in (7, 8)
        for k in range(25)
    }
    checker.check('First ties in value and odd count on 50 words', hits == expected)


def check_constants(checker: Checker) -> None:
    """Check the finite deficits and the lower bound for a projected cut."""
    r = F(8, 9)
    p = 8 * r**7 + 19 * r**12 - 8
    q = 8 * r**8 + 18 * r**11 - 8
    checker.check(
        'Both deficits dominate the last term of the finite sum',
        min(p, q) > F(1, 100) > 3 * F(2, 3) ** 34 and F(2, 3) ** 3 < r,
    )
    base = F(2**440, 3**265)
    bound = 2_000_000
    checker.check(
        'A small cut requires surplus 92 below its first occurrence',
        10**6 < base < 2**20
        and base * F(4, 3) ** 3 > bound
        and F(13, 3) * F(4, 3) ** 2 * 2**20 < 8_400_511,
    )
    checker.check(
        'One sum over cuts plus both omitted tails',
        F(5, bound) + F(2, 3 * bound**2) + F(1, 10**13) < F(2_500_001, 10**12),
    )


def follow(x: int, steps: int) -> tuple[int, str]:
    """Return the endpoint and the departure word."""
    bits = []
    for _ in range(steps):
        bits.append(str(x % 2))
        x = t_step(x)
    return x, ''.join(bits)


def check_pair(m: int, power: int, extra: int) -> bool:
    """Construct one pair in the progression with contact at date one."""
    n = 3 * m + 57
    p = '110' * (m + 7) + '101' * 7 + '110' * 5 + '1' * extra
    q = '110' * (m + 7) + '101' * 8 + '110' * 4 + '1' * extra
    g, h = power + 4, 2 * power + 2
    ternary = 3**power
    binary = 2 ** len(p)
    u = -2 * pow(2**h, -1, 3**g) % 3**g
    lift = (representative(p) - ternary * u) * pow(ternary * 3**g, -1, binary)
    u += 3**g * (lift % binary)
    x = ternary * u
    modulus = 2 ** (14 + extra)
    d = 3**g * (-pow(3 ** (power + 2 * m + 30 + g), -1, modulus) % modulus)
    other = x + 2 ** (3 * m + 43) * ternary * d

    # Check both detours, including the count of initial odd steps.
    for start, word in ((x, p), (other, q)):
        if follow(start, len(word))[1] != word:
            return False
        v = 2**h * (start // ternary) + 1
        z, rem = divmod(2**g * (v + 1), 3**g)
        if rem or not 0 < z - 1 < start:
            return False
        bits = '1' * g + '10' * (h // 2) + '0'
        if follow(z - 1, g + h + 1) != (t_step(start), bits):
            return False

    # Check the faster visitor to the second start at n-1.
    z = (other + 5) // 2**m - 1
    end, bits = follow(z, n - 1 - m)
    return (
        0 < z < other
        and end == follow(other, n - 1)[0]
        and bits.count('1') == 2 * m + 38
    )


def check_surplus(checker: Checker, quick: bool) -> None:
    """Stop at the first smaller odd site and use its exact prefix maximum."""
    bound = 20_480 if quick else 14_000_000
    peaks = bytearray(bound // 2)
    peaks[0] = 1
    for start in range(3, bound, 2):
        x, score, peak = start, 0, 0
        while x >= start or x % 2 == 0:
            if x % 2:
                score += 1
                if score > peak:
                    peak = score
                x = (3 * x + 1) // 2
            else:
                score -= 1
                x //= 2
        peaks[start // 2] = max(peak, score + peaks[x // 2])

    largest = max(peaks)
    first = 2 * peaks.index(largest) + 1
    expected = (37, 13_255) if quick else (92, 8_400_511)
    checker.check(
        f'All {bound // 2} odd starts below {bound}, first peak {largest} at {first}',
        min(peaks) >= 1 and (largest, first) == expected,
    )


def main() -> int:
    """Run the shifted comparisons, constants, examples and surplus check."""
    args = evidence_parser('Check first contact after an adjacent exchange.').parse_args()
    checker = Checker()
    check_shifts(checker)
    check_constants(checker)
    for m, power in ((1, 265), (25, 300)):
        for extra in (0, 1):
            checker.check(
                f'Translated pair and visitors at m={m}, M={power}, extra={extra}',
                check_pair(m, power, extra),
            )
    check_surplus(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
