"""Complete ordered binary reset grids and live-wire origin labels.

Rows encode all digit and carry wires as exact integers. Inputs and
addends are retained, widths include the upper flush, and origin IDs are
initial bit positions followed by distinct literal-carrier positions.
Zero-valued wires have no live labels. This is not Boolean sensitivity.
"""

from __future__ import annotations

from dataclasses import dataclass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def valuation(value: int) -> int:
    require(value > 0, 'valuation requires a positive integer')
    return (value & -value).bit_length() - 1


def depth(value: int) -> int:
    return valuation(value + 1)


def step(value: int) -> int:
    return (3 * value + 1) // 2 if value % 2 else value // 2


def union(tags: list[int]) -> int:
    result = 0
    for tag in tags:
        result |= tag
    return result


def positions(mask: int) -> list[int]:
    return [j for j in range(mask.bit_length()) if mask >> j & 1]


def initial_tags(core: int) -> list[int]:
    return [
        1 << j if core >> j & 1 else 0
        for j in range(core.bit_length())
    ]


@dataclass
class Row:
    """The complete arithmetic graph of one fully flushed addition."""

    kind: str
    input: int
    addend: int
    carries: int
    output: int
    width: int

    def payload(self) -> dict[str, str | int]:
        return {
            'kind': self.kind,
            'input_hex': hex(self.input),
            'addend_hex': hex(self.addend),
            'carries_hex': hex(self.carries),
            'output_hex': hex(self.output),
            'width': self.width,
        }


def row(
    value: int,
    tags: list[int],
    addend: int | None = None,
    addtags: list[int] | None = None,
) -> tuple[int, list[int], Row]:
    """Add m+2m, or add an explicitly colored literal carrier."""
    require(len(tags) == value.bit_length(), 'complete input tags required')
    shifted = addend is None
    right = 2 * value if shifted else addend
    require(right is not None and right >= 0, 'nonnegative addend required')
    rtags = [0, *tags] if shifted else addtags
    require(rtags is not None, 'carrier boundary origins required')
    width = max(value.bit_length(), right.bit_length()) + 1
    output = carries = carry = carry_tags = 0
    output_tags = []
    for j in range(width):
        left_bit = value >> j & 1
        right_bit = right >> j & 1
        combined = (
            (tags[j] if left_bit else 0)
            | (rtags[j] if right_bit else 0)
            | carry_tags
        )
        total = left_bit + right_bit + carry
        bit, next_carry = total % 2, total // 2
        output |= bit << j
        carries |= carry << j
        output_tags.append(combined if bit else 0)
        carry = next_carry
        carry_tags = combined if next_carry else 0
    require(carry == 0, 'upper carry was not flushed')
    require(output == value + right, 'row arithmetic failed')
    return (
        output,
        output_tags[:output.bit_length()],
        Row('multiply' if shifted else 'carrier', value, right, carries, output, width),
    )


@dataclass
class Reset:
    d: int
    g: int
    D: int
    core: int
    next_core: int
    forced_tags: int
    product_unit_tags: int
    carrier_tags: int
    quotient_unit_tags: int
    incoming_tags: int
    outgoing_tags: int
    carrier_origin_start: int
    rows: list[Row]

    def payload(self) -> dict[str, object]:
        return {
            'd': self.d, 'g': self.g, 'D': self.D,
            'core_hex': hex(self.core),
            'next_core_hex': hex(self.next_core),
            'forced_tags_hex': hex(self.forced_tags),
            'product_unit_tags_hex': hex(self.product_unit_tags),
            'carrier_tags_hex': hex(self.carrier_tags),
            'quotient_unit_tags_hex': hex(self.quotient_unit_tags),
            'incoming_tags_hex': hex(self.incoming_tags),
            'outgoing_tags_hex': hex(self.outgoing_tags),
            'carrier_origin_start': self.carrier_origin_start,
            'rows': [cell.payload() for cell in self.rows],
        }


def reset(
    value: int, tags: list[int], next_label: int
) -> tuple[int, list[int], int, Reset]:
    require(value > 0 and value % 2 == 1, 'positive odd run start required')
    d = depth(value)
    core = (value + 1) >> d
    require(len(tags) == core.bit_length(), 'all core bits must be retained')
    incoming = union(tags)
    product = core
    rows = []
    for _ in range(d):
        product, tags, cell = row(product, tags)
        rows.append(cell)
    require(product == 3**d * core, 'multiplication composition failed')
    g = valuation(product - 1)
    successor = (product - 1) >> g
    D = depth(successor)
    cut = D + g
    require(
        product % (1 << cut) == 1 + (1 << g) * ((1 << D) - 1),
        'forced residue failed',
    )
    forced = union(tags[g:cut])
    product_unit = tags[0]
    carrier = (1 << g) - 1
    ctags = [1 << (next_label + j) for j in range(g)]
    total, total_tags, cell = row(product, tags, carrier, ctags)
    rows.append(cell)
    require(total % (1 << cut) == 0, 'nonintegral quotient cut')
    next_core = total >> cut
    outtags = total_tags[cut:]
    require(next_core == (successor + 1) >> D, 'incorrect quotient')
    require(next_core > 0 and next_core % 2 == 1, 'nonpositive or even core')
    event = Reset(
        d, g, D, core, next_core, forced, product_unit, union(ctags),
        outtags[0], incoming, union(outtags), next_label, rows,
    )
    return successor, outtags, next_label + g, event


def word_carry(word: str) -> int:
    result = 0
    for j, bit in enumerate(word):
        require(bit in '01', 'nonbinary word')
        if bit == '1':
            result = 3 * result + (1 << j)
    return result


def completion(word: str) -> int:
    require(word.startswith('1') and word.count('1') >= 3, 'L829 domain')
    ones = word.count('1')
    modulus = 1 << (len(word) + 3 * ones)
    return -word_carry(word) * pow(3**ones, -1, modulus) % modulus


def profile(word: str) -> tuple[list[int], list[int]]:
    depths = [0] * (len(word) + 1)
    for j in reversed(range(len(word))):
        depths[j] = depths[j + 1] + 1 if word[j] == '1' else 0
    scores = [3 * d - 2 * j for j, d in enumerate(depths)]
    peak = scores[-1]
    pd = []
    for j in reversed(range(len(scores))):
        if scores[j] >= peak:
            pd.append(j)
        peak = max(peak, scores[j])
    return depths, list(reversed(pd))
