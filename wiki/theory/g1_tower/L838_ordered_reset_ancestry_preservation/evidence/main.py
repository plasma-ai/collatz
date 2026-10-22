"""Finite evidence for complete reset ancestry and conservative colored mass.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence/main.py

Domain: all 512 pairs of odd cores 1<=m<128 and depths 1<=d<=8,
plus exact colored-flow controls and forty resets of the trivial cycle.
Every row includes its full finite upper flush. Exact integers and
rationals; stdlib and tools only. Default and --quick have equal scope.
Expected runtime: a few seconds. No files are written. The infinite
preservation statements rest on the written proof, not this enumeration.
"""

from __future__ import annotations

from dataclasses import replace
from fractions import Fraction

from tools import Checker, evidence_parser
from util.grid import Row, depth, initial_tags, reset, step, union


def valid_row(cell: Row) -> bool:
    if cell.width != max(cell.input.bit_length(), cell.addend.bit_length()) + 1:
        return False
    if cell.carries & 1 or cell.carries >> cell.width:
        return False
    if cell.output != cell.input + cell.addend:
        return False
    return all(
        ((cell.input >> j) & 1)
        + ((cell.addend >> j) & 1)
        + ((cell.carries >> j) & 1)
        == ((cell.output >> j) & 1)
        + 2 * ((cell.carries >> (j + 1)) & 1)
        for j in range(cell.width)
    )


def colored_row(
    value: int,
    color: list[Fraction],
    addend: int | None = None,
) -> tuple[int, list[Fraction]]:
    """Track one color; the other colors fill each wire's numerical mass."""
    shifted = addend is None
    right = 2 * value if shifted else addend
    if right is None:
        raise ValueError('missing addend')
    width = max(value.bit_length(), right.bit_length()) + 1
    carry = 0
    carry_mass = Fraction(0)
    result = 0
    out = []
    for j in range(width):
        a, b = (value >> j) & 1, (right >> j) & 1
        colored = (color[j] if a else 0) + carry_mass
        if shifted and b:
            colored += 2 * color[j - 1]
        total = a + b + carry
        bit, carry = total % 2, total // 2
        result |= bit << j
        out_mass = colored / total if bit else Fraction(0)
        out.append(out_mass)
        carry_mass = colored - out_mass
    if carry or carry_mass or result != value + right:
        raise ValueError('colored row did not flush exactly')
    return result, out[:result.bit_length()]


def colored_reset(
    value: int, color: list[Fraction],
) -> tuple[int, list[Fraction]]:
    d = depth(value)
    product = (value + 1) >> d
    for _ in range(d):
        product, color = colored_row(product, color)
    gap = ((product - 1) & -(product - 1)).bit_length() - 1
    successor = (product - 1) >> gap
    cut = gap + depth(successor)
    total, color = colored_row(product, color, (1 << gap) - 1)
    if total % (1 << cut) or any(color[:cut]):
        raise ValueError('a zero quotient digit retained positive mass')
    return successor, [mass / (1 << cut) for mass in color[cut:]]


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    count = 0
    rows_ok = tags_ok = unit_ok = actual_ok = flow_ok = True
    last_cell = None
    for core in range(1, 128, 2):
        for d in range(1, 9):
            value = (core << d) - 1
            tags = initial_tags(core)
            successor, next_tags, _, event = reset(value, tags, core.bit_length())
            count += 1
            rows_ok &= all(valid_row(cell) for cell in event.rows)
            last_cell = event.rows[-1]
            tags_ok &= event.outgoing_tags == event.incoming_tags | event.carrier_tags
            unit_ok &= (
                (event.forced_tags | event.product_unit_tags | event.carrier_tags)
                & ~event.quotient_unit_tags
            ) == 0
            unit_ok &= tags[0] & ~next_tags[0] == 0
            literal = value
            for _ in range(event.d + event.g):
                literal = step(literal)
            actual_ok &= literal == successor
            color = [Fraction(int(j == 0)) for j in range(core.bit_length())]
            next_value, next_color = colored_reset(value, color)
            flow_ok &= next_value == successor and sum(next_color) == Fraction(
                3**d, 1 << (event.g + event.D)
            )

    checks.check('exact 512-pair domain', count == 512)
    checks.check('every complete row and upper flush', rows_ok)
    checks.check('all old and new labels survive exactly', tags_ok)
    checks.check('forced block and old unit ancestry reach the new unit', unit_ok)
    checks.check('run grids agree with literal shortcut branches', actual_ok)
    checks.check('originwise conservative mass transport', flow_ok)
    checks.check(
        'a changed output digit fails the cell arithmetic check',
        last_cell is not None and not valid_row(
            replace(last_cell, output=last_cell.output ^ 1)
        ),
    )

    value = 1
    tags = initial_tags(1)
    label = 1
    color = [Fraction(1)]
    all_cycle = True
    for k in range(1, 41):
        next_value, tags, label, event = reset(value, tags, label)
        colored_value, color = colored_reset(value, color)
        all_cycle &= (
            next_value == colored_value == value == 1
            and event.d == event.g == event.D == 1
            and union(tags) == (1 << (k + 1)) - 1
            and sum(color) == Fraction(3, 4)**k
        )
    checks.check('forty integer resets recycle every label and dilute old mass', all_cycle)
    checks.check(
        'the rational model first reset fails the exact integer cut',
        (3**2 + 1) % 2**3 == 2,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
