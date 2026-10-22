"""Exact finite controls for normalized cluster irrationality.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick both check 128 blocks for four choice sequences.
Runtime is a few seconds. No files or cached results are used.

Integer logarithm brackets certify the gap floor. Compressed carries check
the symbolic height bounds and suffix-score algebra. Finite compatible
rational seeds check normalized signed telescopes and exact error valuations.
These checks prove no infinite irrationality or membership assertion.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

Row = tuple[int, int, int, int, int]


def schedule(kind: str, count: int) -> list[Row]:
    """Return (run start, preceding ones, carry, depth, gap) rows."""
    position = ones = carry = 0
    rows = []
    for index in range(count):
        if kind == 'ones':
            epsilon = 1
        elif kind == 'twos':
            epsilon = 2
        elif kind == 'thue_morse':
            epsilon = 1 + index.bit_count() % 2
        elif kind == 'square_spikes':
            epsilon = 1 + int(any(index == k * k for k in range(12)))
        else:
            raise ValueError('unknown exact choice sequence')
        depth = index + 6
        power3 = 3**depth
        gap = power3.bit_length() - 1 - depth - epsilon
        rows.append((position, ones, carry, depth, gap))
        carry = power3 * carry + (1 << position) * (power3 - (1 << depth))
        ones += depth
        position += depth + gap
    return rows


def geometry(checks: Checker, kind: str, rows: list[Row]) -> None:
    """Check exact brackets, symbolic growth and two-run geometry."""
    floor_checks = []
    growth_checks = []
    score_checks = []
    cluster_checks = []
    for index, (position, ones, carry, depth, gap) in enumerate(rows):
        power3 = 3**depth
        exponent = power3.bit_length() - 1
        floor_checks.append(
            (1 << exponent) < power3 < (1 << (exponent + 1))
            and exponent - depth - gap in (1, 2)
            and gap >= 1
        )
        denominator = 3**ones
        growth_checks.append(
            carry <= 2 * denominator
            and denominator >= (1 << (position + index))
            and (index == 0 or denominator < (1 << (position + 3 * index)))
            and 4 * denominator**5 >= (1 << (5 * position + 6 * index))
        )
        if index + 1 < len(rows):
            next_position, _, _, next_depth, _ = rows[index + 1]
            clearance = 3 * next_depth - 2 * gap
            descent = 5 * depth - clearance
            score_checks.append(
                clearance > 0
                and descent > 0
                and (3 * next_depth - 2 * next_position) - (3 * depth - 2 * position)
                == -descent
                and (3 * next_depth - 2 * next_position) + 2 * (position + depth)
                == clearance
            )
        if index + 2 < len(rows):
            next2_position, _, _, next2_depth, _ = rows[index + 2]
            error = next2_position - position + next2_depth
            cluster_checks.append(error > 4 * index + 21)
    checks.check(kind + ': exact gap floors and positivity', all(floor_checks))
    checks.check(
        kind + ': carry, drift and paired fractional-part bounds', all(growth_checks)
    )
    checks.check(kind + ': suffix-score identities and signs', all(score_checks))
    checks.check(kind + ': two-run error-distance lower bound', all(cluster_checks))


def valuation2(value: Fraction) -> int:
    """Exact 2-adic valuation of a nonzero rational."""
    if value == 0:
        raise ValueError('zero has no finite valuation')
    numerator = abs(value.numerator)
    denominator = value.denominator
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def normalized_telescope(checks: Checker, kind: str) -> None:
    """Use a finite cylinder realizer and a compatible denominator-five seed."""
    rows = schedule(kind, 10)
    end, ones_end, carry_end, _, _ = rows[-1]
    modulus = 1 << end
    integer_seed = -carry_end * pow(3**ones_end, -1, modulus) % modulus
    for denominator in (1, 5):
        seed = Fraction(integer_seed) + Fraction(modulus, denominator)
        identities = []
        denominators = []
        valuations = []
        mutations = []
        for index in range(6):
            start, ones, carry, _, _ = rows[index]
            normalized = (3**ones * seed + carry + (1 << start)) / (1 << start)
            denominators.append(denominator % normalized.denominator == 0)
            signed = normalized
            for j in (index, index + 1):
                pos, _, _, depth, _ = rows[j]
                next_pos, next_ones, _, _, _ = rows[j + 1]
                signed += Fraction(1 << (next_pos - start), 3 ** (next_ones - ones))
                signed -= Fraction(1 << (pos + depth - start), 3 ** (next_ones - ones))
            pos2, ones2, carry2, depth2, _ = rows[index + 2]
            target = (3**ones2 * seed + carry2 + (1 << pos2)) / (
                (1 << start) * 3 ** (ones2 - ones)
            )
            identities.append(signed == target)
            valuations.append(valuation2(signed) == pos2 - start + depth2)
            mutations.append(signed - 1 != target)
        label = f'{kind}, denominator {denominator}'
        checks.check(label + ': normalized finite identities', all(identities))
        checks.check(
            label + ': fixed denominators after cancellation', all(denominators)
        )
        checks.check(label + ': exact error valuations', all(valuations))
        checks.check(label + ': missing +1 boundary mutations detected', all(mutations))


def main() -> int:
    """Run the complete finite domain and return the Checker status."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    for kind in ('ones', 'twos', 'thue_morse', 'square_spikes'):
        geometry(checks, kind, schedule(kind, 128))
        normalized_telescope(checks, kind)
    checks.check('exact lower logarithm bound', 3**2 > 2**3)
    checks.check('exact upper logarithm bound', 3**5 < 2**8)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
