"""Check the inverse growth certificate for dyadic arc energy.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/main.py
Allow a few seconds. Use the repository tools and exact integer and
rational arithmetic with no input files. Both modes check the 22 floors,
the lift coverage and the exponent and depth comparisons. Quick mode
omits the 28 weight updates needed to establish the minimum ratio.
The time and Fourier arguments are on paper.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

MODULUS = 3**8
SCALE = 10**9
GAIN = Fraction(7474427107, 7382161348)


def coefficient(gap: int) -> int:
    """Compute floor(SCALE * (3 / 2**gap)**(4/5)) by fifth powers."""
    target = 3**4 * SCALE**5 // 2 ** (4 * gap)
    lo, hi = 0, 2 * SCALE
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**5 <= target:
            lo = mid
        else:
            hi = mid
    return lo


def check_weights(checker: Checker, quick: bool) -> None:
    """Build all lifts, then compare the 28th update with the 27th."""
    costs = {a: coefficient(a) for a in range(1, 23)}
    checker.check(
        'All 22 coefficients rounded down',
        len(costs) == 22
        and all(
            c**5 * 2 ** (4 * a) <= 3**4 * SCALE**5 < (c + 1) ** 5 * 2 ** (4 * a)
            for a, c in costs.items()
        ),
    )

    # Use the three representatives modulo 3m of each unit modulo m.
    units = [r for r in range(MODULUS) if r % 3]
    rows = {}
    for r in units:
        for z in (r, r + MODULUS, r + 2 * MODULUS):
            row = []
            for gap, cost in costs.items():
                x, rem = divmod((z << gap) - 1, 3)
                if rem == 0:
                    row.append((x % MODULUS, cost))
            rows[z] = row

    checker.check(
        '4374 units and 13122 lifts, each with 11 integral children',
        len(units) == 4374
        and set(rows) == {z for z in range(3 * MODULUS) if z % 3}
        and len(rows) == 13122
        and all(len(row) == 11 for row in rows.values()),
    )
    if quick:
        return

    weights = [SCALE if r % 3 else 0 for r in range(MODULUS)]
    for _ in range(28):
        # Every update uses only the preceding vector, including its zeros.
        updated = [0] * MODULUS
        for z, row in rows.items():
            r = z % MODULUS
            value = sum(weights[x] * cost for x, cost in row) // SCALE
            if z < MODULUS or value < updated[r]:
                updated[r] = value
        previous, weights = weights, updated

    if not checker.check(
        'Positive weights at step 27', min(previous[r] for r in units) > 0
    ):
        return
    gain, residue = min((Fraction(weights[r], previous[r]), r) for r in units)
    checker.check(
        f'Minimum ratio {gain} first attained at residue {residue}',
        (gain, residue) == (GAIN, 3077),
    )


def main() -> int:
    """Verify the finite inequalities for the inverse tree."""
    args = evidence_parser('Check the inverse growth certificate.').parse_args()
    checker = Checker()
    check_weights(checker, args.quick)
    # Raise both sides to power 3000 at the largest possible gap.
    checker.check(
        'Gain above 201/200 at exponent 2401/3000',
        3 * (200 * GAIN.numerator) ** 3000 > 2**22 * (201 * GAIN.denominator) ** 3000,
    )
    checker.check('Depth discount', 201**200 > 2 * 200**200)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
