"""Exact binary failure, integer intervals, larger rotation repair and controls.

Run from the repository root with uv run --no-sync python -O <this path>.
Rebuilds the retained primitive word and checks every literal row. Enumerates
all 131072 binary choices by exact integer Gray traversal, independently uses
cyclic residue reachability, and filters integer prefix intervals. The latter
checks both the empty binary dictionary and its one-rotation repair. Runtime
is seconds with modest memory. No discovery search or cached output is read.
The ordinary unit-forcing selector remains open.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

Word = tuple[int, ...]


def data(word: Word, multiplier: int = 3, forcing: int = 1) -> tuple[int, int, int]:
    """Compose the literal affine word at the stated native parameters."""
    rho = total = 0
    for e in word:
        rho = multiplier * rho + forcing * 2**total
        total += e
    return rho, 2**total - multiplier ** len(word), total


def phases(
    check: Checker, word: Word, multiplier: int = 3, forcing: int = 1
) -> list[Fraction]:
    """Reconstruct and check every phase and its valuation."""
    rho, delta, _ = data(word, multiplier, forcing)
    x = Fraction(rho, delta)
    result = []
    for e in word:
        result.append(x)
        y = multiplier * x + forcing
        n = abs(y.numerator)
        check.check('literal valuation', n != 0 and n & -n == 2**e)
        x = y / 2**e
    check.check('exact closure', x == result[0])
    return result


def primitive(word: Word) -> bool:
    """Test whether the presented word is a proper repetition."""
    return not any(
        len(word) % d == 0 and word == word[:d] * (len(word) // d)
        for d in range(1, len(word))
    )


def ceil_fraction(x: Fraction) -> int:
    """Take an exact rational ceiling."""
    return -((-x.numerator) // x.denominator)


def floor_fraction(x: Fraction) -> int:
    """Take an exact rational floor."""
    return x.numerator // x.denominator


def prefix_filter(
    runs: list[int],
    source_v: list[int],
    forcing: int,
    extra: bool,
) -> tuple[list[int], list[int], list[tuple[int, int, tuple[int, ...]]]]:
    """Keep every integer start compatible with the exact prefix and tube."""
    lower = Fraction(2, 7)
    upper = Fraction(9, 14) if extra else Fraction(3, 7)
    cells = [0] * (len(runs) + 1)
    starts = [0] * (len(runs) + 1)
    terminals: list[tuple[int, int, tuple[int, ...]]] = []

    def visit(
        i: int,
        total: int,
        length: int,
        carry: int,
        lo: int,
        hi: int,
        path: tuple[int, ...],
    ) -> None:
        mod, power = 2**total, 3**length
        residue = (-forcing * carry * pow(power, -1, mod)) % mod if total else 0
        first = lo + (residue - lo) % mod
        number = (hi - first) // mod + 1 if first <= hi else 0
        if not number:
            return
        cells[i] += 1
        starts[i] += number
        if i == len(runs):
            for initial in range(first, hi + 1, mod):
                finish = (power * initial + forcing * carry) // mod
                terminals.append((initial, finish, path))
            return
        s = runs[i]
        positions = [s + 1, s]
        if extra and i == 16:
            positions.append(0)
        for j in positions:
            b = 3 ** (s + 1 - j) * 2**j
            next_carry = 3 ** (s + 2) * carry + b * 2**total
            next_total, next_length = total + s + 4, length + s + 2
            next_lo = max(
                lo,
                ceil_fraction(
                    (2**next_total * lower * source_v[i + 1] - forcing * next_carry)
                    / 3**next_length
                ),
            )
            next_hi = min(
                hi,
                floor_fraction(
                    (2**next_total * upper * source_v[i + 1] - forcing * next_carry)
                    / 3**next_length
                ),
            )
            if next_lo <= next_hi:
                visit(
                    i + 1,
                    next_total,
                    next_length,
                    next_carry,
                    next_lo,
                    next_hi,
                    (*path, j),
                )

    visit(
        0,
        0,
        0,
        0,
        ceil_fraction(lower * source_v[0]),
        floor_fraction(upper * source_v[0]),
        (),
    )
    return cells, starts, terminals


def main() -> int:
    """Run the complete finite refutation and the constructive controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    fixture = json.loads((Path(__file__).parent / 'assets' / 'guard.json').read_text())
    runs = fixture['source_s']
    chosen = fixture['repair_j']
    nearest = fixture['nearest_binary']
    check.check('fixture dimensions', len(runs) == len(chosen) == len(nearest) == 17)
    check.check('source macro domain', all(s in (0, 1, 2) for s in runs))
    word = sum(((1,) * s + (2, 2) for s in runs), ())
    rho, delta, total = data(word)
    g = gcd(rho, delta)
    q = delta // g
    check.check('source totals', (len(word), total) == (58, 92))
    check.check('primitive source', primitive(word))
    check.check(
        'source exact data',
        (rho, delta, g, q)
        == (
            138009640053363185133664851703,
            241631459895276264674893207,
            2435041,
            99230961571191723127,
        ),
    )
    values = phases(check, word)
    check.check('source height', 153 < min(values) < 154)
    check.check('all source denominators', all(x.denominator == q for x in values))
    ap, kp = 0, len(word)
    weights = []
    for s in runs:
        kp -= s + 2
        weights.append(2 ** (ap + s + 1) * 3**kp)
        ap += s + 4
    weight_sum = sum(weights)
    check.check('full source weight identity', 7 * weight_sum == rho + delta)
    value = -weight_sum
    nearest_distance = g
    hits = 0
    for i in range(2 ** len(runs)):
        if i:
            bit = i & -i
            position = bit.bit_length() - 1
            gray = i ^ (i >> 1)
            value += 3 * weights[position] * (1 if gray & bit else -1)
        remainder = value % g
        hits += remainder == 0
        nearest_distance = min(nearest_distance, remainder, g - remainder)
    check.check('complete binary integer-lift failure', hits == 0)
    check.check('sharp integer-lift separation', nearest_distance == 6)
    exact_near = (
        3 * sum(w * b for w, b in zip(weights, nearest, strict=True)) - weight_sum
    )
    check.check('retained nearest lift', exact_near == 3028463121118177700728 * g + 6)
    mask = (1 << g) - 1
    reachable = 1
    for w in weights:
        shift = 3 * w % g
        reachable |= ((reachable << shift) | (reachable >> (g - shift))) & mask
    check.check('independent binary residue count', reachable.bit_count() == 125660)
    check.check('independent missing residue', not (reachable >> (weight_sum % g)) & 1)
    check.check(
        'repair adds only the final rotation',
        all(j in (s + 1, s) for s, j in zip(runs[:-1], chosen[:-1], strict=True))
        and runs[-1] == 1
        and chosen[-1] == 0,
    )
    target = sum(
        (
            (1,) * j + (3,) + (1,) * (s + 1 - j)
            for s, j in zip(runs, chosen, strict=True)
        ),
        (),
    )
    rt, dt, at = data(target)
    target_values = phases(check, target)
    check.check(
        'repair full counts and cancellation',
        (len(target), at, dt, gcd(rt, dt)) == (58, 92, delta, g),
    )
    check.check('repair primitive', primitive(target))
    check.check(
        'strict block loss',
        (sum(e > 1 for e in word), sum(e > 1 for e in target)) == (34, 17),
    )
    check.check(
        'repair minimum and denominator',
        min(target_values) == Fraction(11313470243492235412649, q)
        and all(z.denominator == q for z in target_values),
    )
    source_v = []
    cursor = 0
    for s in runs:
        x = q * values[cursor]
        check.check(
            'ordinary cleared source', x.denominator == 1 and (x.numerator + q) % 2 == 0
        )
        source_v.append((x.numerator + q) // 2)
        cursor += s + 2
    source_v.append(source_v[0])
    for i, s in enumerate(runs):
        check.check(
            'integer source row',
            2 ** (s + 4) * source_v[i + 1] == 3 ** (s + 2) * source_v[i] + 7 * q * 2**s,
        )
    binary_cells, binary_starts, binary_end = prefix_filter(runs, source_v, q, False)
    extra_cells, extra_starts, extra_end = prefix_filter(runs, source_v, q, True)
    check.check(
        'binary interval failure',
        binary_cells[-2:] == [6, 0] and binary_starts[-2:] == [6, 0] and not binary_end,
    )
    expected = 10556393010002487179298
    check.check(
        'one-rotation interval repair',
        extra_cells[-2:] == [9, 1]
        and extra_starts[-2:] == [9, 1]
        and extra_end == [(expected, expected, tuple(chosen))],
    )
    check.check('repair coordinate', 6 * expected - q == q * target_values[0])
    controls = [
        ((1,), 3, 1, -1),
        ((1, 2), 3, 1, -5),
        ((1, 1, 1, 2, 1, 1, 4), 3, 1, -17),
        ((1, 2), 3, -1, 5),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 17),
        ((1, 1, 5), 5, 1, 13),
        ((1, 3, 3), 5, 1, 17),
    ]
    for control, multiplier, forcing, initial in controls:
        ys = phases(check, control, multiplier, forcing)
        check.check(
            'native integer control',
            ys[0] == initial and all(y.denominator == 1 for y in ys),
        )
    print(
        json.dumps(
            {
                'binary_choices': 2 ** len(runs),
                'binary_residues': reachable.bit_count(),
                'binary_terminal_starts': len(binary_end),
                'repaired_terminal_starts': len(extra_end),
            }
        )
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
