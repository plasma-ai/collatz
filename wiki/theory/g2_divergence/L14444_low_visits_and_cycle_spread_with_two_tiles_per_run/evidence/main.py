"""Check the filtered renewal bounds for L14444.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/evidence/main.py

Both modes use integer and rational arithmetic and the shared checker.
Allow a few seconds. Check the modular filters, all three upper mass
pairs, the weighted sums through bit length 1000 and their tail bounds.
Word energies, occupation and the cycle application are proved on paper.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

BASE = 10**6
SCALE = 10**24
CUTOFF = 1000
SIGMA = Fraction(8991, 50000)


def check_filter(checks: Checker) -> None:
    """Check each shift allowed by the two relative prefix weights."""
    # A child residue is 0 or 1 modulo 8, hence 0, 8 or 1 modulo 32.
    for weight, modulus in ((2, 256), (3, 32)):
        inputs = (0, 8, 1)
        short = {8 * pow(9, -1, modulus) * x % modulus for x in inputs}
        long = {
            (1 + 32 * pow(3**weight, -1, modulus) * (x - 1)) % modulus
            for x in inputs
        }
        support = {(x - y) % modulus for x in long for y in short}
        power = 10 - 3 * weight
        checks.check(
            f'Long weight {weight}, period divides 16',
            pow(3, 16 * power, modulus) == 1,
        )
        for k in range(16):
            unit = pow(3, power * k, modulus)
            shifts = {x: x * unit % modulus for x in support}
            domain = {x for x in support if shifts[x] in support}
            image = {shifts[x] for x in domain}
            checks.check(
                f'Long weight {weight}, shift {k}, orientations separate',
                set(shifts.values()).isdisjoint({-x % modulus for x in support}),
            )
            if k % 2:
                checks.check(f'Long weight {weight}, odd shift {k}', not domain)
            if k in (2, 14):
                checks.check(
                    f'Long weight {weight}, half bound at shift {k}',
                    domain.isdisjoint(image),
                )


def kernel_sum(a: int, b: int) -> Fraction:
    """Round up the prefix mass indexed by the long tile count modulo 16."""
    rows = [[SCALE] + [0] * 15]
    total = 0
    for i in range(1, CUTOFF + 1):
        # Left and right begin with a short and a long tile respectively.
        left = [a * x for x in rows[i - 3]] if i >= 3 else [0] * 16
        right = [b * rows[i - 5][h - 1] for h in range(16)] if i >= 5 else [0] * 16
        rows.append([(x + y + BASE - 1) // BASE for x, y in zip(left, right)])
        # The long tile count difference equals -3k. Include both orientations.
        total += sum(
            x * y * (1 if (h - j) % 16 in (6, 10) else 2)
            for h, x in enumerate(left)
            for j, y in enumerate(right)
            if (h - j) % 2 == 0
        )
    return Fraction(total, (BASE * SCALE) ** 2)


def main(argv: list[str] | None = None) -> int:
    """Check the finite bounds and the geometric tails in both modes."""
    evidence_parser('Check the weighted renewal sums in L14444.').parse_args(argv)
    checks = Checker()
    check_filter(checks)
    rho = Fraction(993, 1000)
    tail = 2 * rho ** (2 * CUTOFF + 2) / (1 - rho**2)
    checks.check('Tail after 1000', tail < Fraction(114, BASE))
    # Zero denotes the first mass choice, which ignores the long tile weight.
    for weight, a, b, cap in (
        (0, 570703, 392660, 999036),
        (3, 576778, 386707, 998220),
        (2, 576778, 350336, 495168),
    ):
        label = f'II weight {weight}' if weight else 'I'
        for length, ones, numerator in ((3, 2, a), (5, weight, b)):
            den = 2 ** ((4 if weight else 3) * length)
            num = 3**ones if weight else 1
            checks.check(
                f'{label}, upper mass at length {length}',
                numerator ** (2 * SIGMA.denominator) * den**SIGMA.numerator
                > BASE ** (2 * SIGMA.denominator) * num**SIGMA.numerator,
            )
        checks.check(f'{label}, squared masses', a * a + b * b < BASE * BASE)
        checks.check(f'{label}, geometric decay', a / rho**3 + b / rho**5 < BASE)
        upper = kernel_sum(a, b)
        checks.check(f'{label}, truncated kernel', upper < Fraction(cap, BASE))
        checks.check(f'{label}, total kernel', upper + tail < 1)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
