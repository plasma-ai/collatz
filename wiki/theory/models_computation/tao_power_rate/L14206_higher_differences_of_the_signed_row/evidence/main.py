"""Check the signed row identities and the walk multiplier.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/main.py
Allow a few seconds. Check every address for 1 <= N <= 8, six finite
cutoffs per row, and lengths 0 to 31 at difference orders 0 to 5.
Use --quick for N <= 5, lengths through 7 and orders through 2.
Only exact integers and fractions are used, with no input files.
These tests do not check the asymptotic estimates.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import comb

from tools import Checker, evidence_parser, parity_word, t_step


def walks(m: int, u: int) -> int:
    """Count walks of m fair signs ending at u."""
    if abs(u) > m or (m + u) % 2:
        return 0
    return comb(m, (m + u) // 2)


def weights(word: tuple[int, ...]) -> tuple[int, int]:
    """Return W+ and W- multiplied by 2^(n-2) from n-1 departures."""
    plus = minus = excess = 0
    for t, bit in enumerate(word, start=1):
        excess += 2 * bit - 1
        if t >= 2:
            sign = word[t - 2] + bit - 1
            m = len(word) - t
            plus += sign * walks(m, excess + 1) * 2 ** (t - 1)
            minus += sign * walks(m, excess - 1) * 2 ** (t - 1)
    return plus, minus


def check_row(checker: Checker, n: int) -> None:
    """Compare the direct last pair with the two branches and check period means."""
    size = 2**n
    scale = 2 ** (n - 2)
    q = walks(n - 2, 2)
    table = [weights(parity_word(x, n - 1)) for x in range(1, size + 1)]
    plus, minus = zip(*table, strict=True)
    checker.check(
        f'Both means at length {n}',
        sum(plus) == -size * q and sum(minus) == size * q,
    )

    addresses = 0
    for x in range(1, size + 1):
        word = parity_word(x, n)
        sign = word[-2] + word[-1] - 1 if 2 * sum(word) == n else 0
        branch = plus if x % 2 else minus
        child = branch[(t_step(x) - 1) % size]
        base = q * (word[0] + word[1] - 1)
        if 2 * (base + child) - plus[x - 1] - minus[x - 1] != 2 * scale * sign:
            checker.check(f'Pointwise identity at length {n}, start {x}', False)
            return
        addresses += 1
    checker.check(
        f'Pointwise identity at {addresses} starts, length {n}', addresses == size
    )

    # Sum with the actual harmonic weights before taking any limit.
    cutoffs = 0
    for cutoff in (1, 2, 7, 16, 31, 64):
        direct = base_sum = source = upper = lower = F(0)
        for x in range(1, cutoff + 1):
            word = parity_word(x, n)
            if 2 * sum(word) == n:
                direct += F(word[-2] + word[-1] - 1, x)
            base_sum += F(word[0] + word[1] - 1, x)
        for y in range(1, (3 * cutoff + 1) // 2 + 1):
            a, b = table[(y - 1) % size]
            source += (F(3 * (y % 3 == 2), 2 * y - 1) - F(1, 2 * y)) * a
            if y > cutoff:
                upper += F(a, 2 * y)
            if cutoff // 2 < y <= cutoff:
                lower += F(b, 2 * y)
        if scale * direct != q * base_sum + source + upper - lower:
            checker.check(f'Cutoff identity at length {n}, cutoff {cutoff}', False)
            return
        cutoffs += 1
    checker.check(f'Six source cutoffs at length {n}', cutoffs == 6)


def check_multiplier(checker: Checker, quick: bool) -> None:
    """Compare differences in length with the Laurent expansion of the multiplier."""
    count = 0
    for m in range(8 if quick else 32):
        for k in range(3 if quick else 6):
            limit = m + 2 * k + 2
            for u in range(-limit, limit + 1, 2):
                # Clear the common denominator 2^(m+2k).
                difference = sum(
                    comb(k, j) * (-4) ** (k - j) * walks(m + 2 * j, u)
                    for j in range(k + 1)
                )
                product = sum(
                    (-1) ** j * comb(2 * k, j) * walks(m, u - 2 * k + 2 * j)
                    for j in range(2 * k + 1)
                )
                if difference != product:
                    checker.check(f'Walk multiplier at {(m, k, u)}', False)
                    return
                count += 1
    checker.check(f'{count} walk coefficients', count == (204 if quick else 4512))


def main() -> int:
    """Run the finite tests at the requested sizes."""
    args = evidence_parser('Check the signed row and walk coefficients.').parse_args()
    checker = Checker()
    for half in range(1, 6 if args.quick else 9):
        check_row(checker, 2 * half)
    check_multiplier(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
