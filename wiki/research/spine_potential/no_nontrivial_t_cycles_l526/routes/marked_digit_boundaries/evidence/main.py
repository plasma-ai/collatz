"""Exact controls for the marked binary-boundary construction.

Run from the repository root:
    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/evidence/main.py

The full deterministic check takes a few seconds and uses exact arithmetic.
It validates the retained 50-row cost circulation, its symbolic padding
data, all bit-position/length/marked-word balances, and elementary tile,
polynomial, fixed-word and comparison controls. No optimizer is required.
The all-height conclusion uses the padding proof on local_cost_certificate.md;
the finite extra heights are controls, not an exhaustive infinite check.
No positive cycle exclusion or bound at unrestricted pattern length is checked.
"""

from __future__ import annotations

import csv
from collections import Counter
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def syr(n: int, sign: int = 1) -> tuple[int, int]:
    numerator = 3 * n + sign
    exponent = (numerator & -numerator).bit_length() - 1
    return numerator >> exponent, exponent


def feature_vector(n: int, q: int) -> Counter:
    """Length, absolute bit positions, and q-letter marked occurrences."""
    bits = bin(n)[2:]
    result = Counter({("length", len(bits)): 1})
    result.update(("bit", j) for j in range(len(bits)) if (n >> j) & 1)
    marked = "^" * (q - 1) + bits + "$" * (q - 1)
    result.update(
        ("word", marked[j : j + q]) for j in range(len(marked) - q + 1)
    )
    return result


def balance(rows: list[tuple[int, int, int, int]], h: int, q: int) -> Counter:
    result = Counter()
    for p, s, _, weight in rows:
        x = (p << h) + s
        y, _ = syr(x)
        change = feature_vector(y, q)
        change.subtract(feature_vector(x, q))
        for key, value in change.items():
            result[key] += weight * value
    return Counter({key: value for key, value in result.items() if value})


def split_word(p: int, s: int, width: int) -> tuple[str, str, str]:
    if s > 0:
        return bin(p)[2:], "0", format(s, f"0{width}b")
    return bin(p - 1)[2:], "1", format((1 << width) + s, f"0{width}b")


def tile_row(n: int) -> list[tuple[int, int, int, int]]:
    carry = 1
    result = []
    for j in range(n.bit_length() + 2):
        bit = (n >> j) & 1
        value = 3 * bit + carry
        output, next_carry = value % 2, value // 2
        result.append((bit, carry, output, next_carry))
        carry = next_carry
    return result


def main() -> int:
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    check = Checker()
    asset = Path(__file__).parent / "assets" / "cost_circulation.tsv"
    with asset.open(newline="") as stream:
        rows = [
            (int(row["p"]), int(row["s"]), int(row["e"]), int(row["weight"]))
            for row in csv.DictReader(stream, delimiter="\t")
        ]
    check.check("exact fifty-row domain", len(rows) == 50 and len(set(rows)) == 50)
    width, h0 = 11, 16
    parameters_ok = True
    decompositions_ok = True
    for p, s, e, weight in rows:
        d = 1 << e
        parameters_ok &= (
            p > 1
            and weight > 0
            and 1 <= e <= 4
            and 3 * p % d == 0
            and (3 * s + 1) % d == 0
        )
        p_next, s_next = 3 * p // d, (3 * s + 1) // d
        parameters_ok &= (
            p_next > 1
            and 0 < abs(s) < 1 << width
            and 0 < abs(s_next) < 1 << width
            and s % 2 == 1
            and s_next % 2 == 1
            and (s > 0) == (s_next > 0)
        )
        for h in (h0, h0 + 1, 31, 80):
            x, y = (p << h) + s, (p_next << h) + s_next
            parameters_ok &= syr(x) == (y, e) and x > 1 and y > 1
            for a, t, n in ((p, s, x), (p_next, s_next, y)):
                upper, symbol, lower = split_word(a, t, width)
                decompositions_ok &= (
                    len(lower) == width
                    and upper + symbol * (h - width) + lower == bin(n)[2:]
                )
    check.check("exact affine families and exponents", bool(parameters_ok))
    check.check("fixed upper/lower words and homogeneous middle", bool(decompositions_ok))
    for q in range(1, 6):
        check.check(f"height-{h0} complete feature balance, q={q}", not balance(rows, h0, q))
    check.check(
        "additional height controls",
        all(not balance(rows, h, q) for h in (17, 31, 80) for q in range(1, 6)),
    )
    mass = sum(weight for _, _, _, weight in rows)
    cost = sum(weight * (e - 2) for _, _, e, weight in rows)
    check.check(
        "negative cycle-cost sum",
        mass == 236165663599 and cost == -109836728514,
    )
    altered = rows.copy()
    p, s, e, weight = altered[0]
    altered[0] = (p, s, e, weight + 1)
    check.check("weight mutation breaks feature balance", bool(balance(altered, h0, 5)))
    p, s, e, _ = rows[0]
    wrong_tail = (3 * s + 1) // (1 << e) + 2
    check.check(
        "tail mutation breaks affine recovery",
        syr((p << h0) + s)[0] != ((3 * p // (1 << e)) << h0) + wrong_tail,
    )

    short_rows = [(40, -1, 1, 1), (216, 1, 2, 1), (300, -1, 1, 1), (464, 1, 2, 1)]
    check.check(
        "four-row illustration",
        all(not balance(short_rows, h, q) for h in (5, 8, 25) for q in (1, 2, 3))
        and sum(weight * (e - 2) for _, _, e, weight in short_rows) == -2,
    )

    allowed = {(b, c, (3 * b + c) % 2, (3 * b + c) // 2)
               for b in (0, 1) for c in (0, 1, 2)}
    tiles_ok = len(allowed) == 6
    polynomials_ok = True
    for n in range(1, 1024, 2):
        row = tile_row(n)
        y, e = syr(n)
        output = sum(d << j for j, (_, _, d, _) in enumerate(row))
        tiles_ok &= all(tile in allowed for tile in row) and output == 3 * n + 1
        tiles_ok &= row[0][1] == 1 and row[-1][3] == 0
        # Coefficient identity: t^e B_y - 3 B_n = 1 + (t-2) Q.
        left = Counter()
        right = Counter({0: 1})
        for j in range(max(n.bit_length(), e + y.bit_length()) + 2):
            left[j] = ((y >> (j - e)) & 1 if j >= e else 0) - 3 * ((n >> j) & 1)
        for j in range(1, len(row)):
            c = row[j][1]
            right[j - 1] -= 2 * c
            right[j] += c
        polynomials_ok &= all(left[j] == right[j] for j in set(left) | set(right))
    check.check("six tiles on 512 integer rows", bool(tiles_ok))
    check.check("finite polynomial boundary identity", bool(polynomials_ok))
    check.check("trivial cycle control", syr(1) == (1, 2))
    check.check("minus-sign control", syr(5, -1) == (7, 1) and syr(7, -1) == (5, 2))
    candidates = (Fraction(19, 5), Fraction(31, 5), Fraction(49, 5))
    exponents = (1, 1, 3)
    check.check(
        "nonintegral positive rational cycle control",
        all((3 * candidates[i] + 1) / (1 << exponents[i]) == candidates[(i + 1) % 3]
            for i in range(3))
        and all(x.denominator == 5 for x in candidates),
    )
    q_tail = 19
    tails = []
    for _ in range(11):
        tails.append(q_tail)
        q_tail = (q_tail - 5 * (q_tail % 2)) // 2
    check.check(
        "nonzero division tail control",
        tails == [19, 7, 1, -2, -1, -3, -4, -2, -1, -3, -4],
    )
    print(f"Rows={len(rows)}, weighted transitions={mass}, cycle-cost sum={cost}.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
