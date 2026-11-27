"""Check L1451's finite affine-carry certificates and exact zero controls.

Run from the repository root with uv run --no-sync python followed by this
file's path. Runtime: a few seconds. All acceptance checks use integers or
Fractions; the retained vectors are independently verified, not searched.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser


def step(x: int, q: int = 3, c: int = 1) -> int:
    """Take one shortcut step of the indicated control map."""
    return (q * x + c) // 2 if x % 2 else x // 2


def prefix_data(word: list[int]) -> tuple[list[int], list[int]]:
    """Compute the exact affine prefix multipliers and carries."""
    powers, carries = [1], [0]
    for t, bit in enumerate(word):
        powers.append(powers[-1] * (3 if bit else 1))
        carries.append(3**bit * carries[-1] + bit * 2**t)
    return powers, carries


def anchors(word: list[int]) -> list[tuple[int, int, int]]:
    """Include the terminal anchor when its odd run ends before the word."""
    rows = []
    t = 0
    while t < len(word):
        if not word[t]:
            t += 1
            continue
        start = t
        while t < len(word) and word[t]:
            t += 1
        depth, end = t - start, t
        while t < len(word) and not word[t]:
            t += 1
        if t > end:
            rows.append((start, depth, t - end))
    return rows


def composed(
    rows: list[tuple[int, int, int]], start: int, end: int
) -> tuple[int, int, int]:
    """Compose the resets between two listed anchors."""
    ones = precision = carry = 0
    for j in range(start, end):
        _, d, g = rows[j]
        e = rows[j + 1][1]
        carry = 3**d * carry + (2**g - 1) * 2**precision
        ones += d
        precision += e + g
    return ones, precision, carry


def affine_bank(powers: list[int], carries: list[int], t: int, d: int) -> tuple[F, F]:
    """Return the bank's slope and intercept in the initial integer."""
    return F(powers[t], 2 ** (t + d)), F(carries[t] + 2**t, 2 ** (t + d))


def affine_image(
    vector: list[int], scales: list[int], banks: list[tuple[F, F]]
) -> tuple[F, F]:
    """Substitute all affine banks into one carry annihilator."""
    values = tuple(
        sum((u * s * bank[col] for u, s, bank in zip(vector, scales, banks)), F())
        for col in range(2)
    )
    return values[0], values[1]


def least_realizer(
    word: list[int], powers: list[int], carries: list[int], check: Checker, label: str
) -> int:
    """Lift the least representative and verify it by direct iteration."""
    n = 0
    for t, bit in enumerate(word):
        num = powers[t] * n + carries[t]
        check.check(f'{label} lift divisibility {t}', num % 2**t == 0)
        if (num // 2**t) % 2 != bit:
            n += 2**t
    x = n
    for t, bit in enumerate(word):
        check.check(f'{label} direct orbit {t}', x % 2 == bit)
        x = step(x)
    return n


def certificate_checks(check: Checker) -> None:
    """Check the three retained pairs without repeating their search."""
    data = json.loads(Path(__file__).with_name('witnesses.json').read_text())
    expected = {
        'linear_ramp': (2993, 883),
        'shallow_bursts': (1520, 284),
        'guarded_corridor': (4793, 1326),
    }
    check.check(
        'three named certificates', {row['family'] for row in data} == set(expected)
    )
    for record in data:
        label = record['family']
        check.check(f'{label} Boolean input', set(record['word']) <= {'0', '1'})
        word = list(map(int, record['word']))
        check.check(
            f'{label} finite scope',
            (len(word), record['floor_log2']) == expected[label],
        )
        rows = anchors(word)
        windows = record['windows']
        check.check(f'{label} four windows', len(windows) == 4)
        for a, b in windows:
            check.check(f'{label} endpoints {a},{b}', 0 <= a < b < len(rows))
        window_data = [composed(rows, a, b) for a, b in windows]
        ds, ks, carries = zip(*window_data)
        check.check(f'{label} odd carries', all(a > 0 and a % 2 for a in carries))
        powers, prefix_carries = prefix_data(word)
        banks = [affine_bank(powers, prefix_carries, *rows[a][:2]) for a, _ in windows]
        scales = [3 ** (d - min(ds)) for d in ds]
        modulus = 2 ** min(ks)
        vectors = [
            [int(value, 16) for value in row] for row in record['annihilators_hex']
        ]
        check.check(
            f'{label} two vectors',
            len(vectors) == 2 and all(len(v) == 4 for v in vectors),
        )
        forms = []
        for j, vector in enumerate(vectors):
            check.check(
                f'{label} carry kernel {j}',
                sum(u * a for u, a in zip(vector, carries)) == 0,
            )
            forms.append(affine_image(vector, scales, banks))
        determinant = forms[0][0] * forms[1][1] - forms[0][1] * forms[1][0]
        check.check(f'{label} independent forms', determinant != 0)
        norm = max(abs(u) + abs(v) for u, v in forms)
        floor = 2 ** record['floor_log2']
        check.check(f'{label} exact norm bound', norm * floor <= modulus)
        n = least_realizer(word, powers, prefix_carries, check, label)
        check.check(f'{label} positive realizer', n >= floor and n > 0)
        for j, (u, v) in enumerate(forms):
            value = u * n + v
            check.check(f'{label} integer minor {j}', value.denominator == 1)
            check.check(
                f'{label} dyadic divisibility {j}', value.numerator % modulus == 0
            )
        for j, ((a, b), (d, k, carry)) in enumerate(zip(windows, window_data)):
            at = affine_bank(powers, prefix_carries, *rows[a][:2])
            bt = affine_bank(powers, prefix_carries, *rows[b][:2])
            m, mm = at[0] * n + at[1], bt[0] * n + bt[1]
            check.check(
                f'{label} actual banks {j}',
                m.denominator == mm.denominator == 1 and m > 0 and mm > 0,
            )
            check.check(f'{label} composed reset {j}', 2**k * mm == 3**d * m + carry)
        print(
            f'{label}: {len(word)} letters, every positive integer realizer M >= 2^{record["floor_log2"]}.'
        )


def endpoint_checks(check: Checker) -> None:
    """Test the common-endpoint identities across all control parameters."""
    count = 0
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for d, e, f, k, ell, last in product(range(1, 4), repeat=6):
            a, b, z = 1, 3, 7
            p = q**e * a + 2**k * b
            qq = q**f * b + 2**ell * z
            r = q**f * p + 2 ** (k + ell) * z
            label = f'{q},{c},{d},{e},{f},{k},{ell},{last}'
            check.check(
                f'carry determinant {label}', p * qq - b * r == 2**ell * q**e * a * z
            )
            m0 = F(11)
            m1 = (q**d * m0 + c * a) / 2**k
            m2 = (q**e * m1 + c * b) / 2**ell
            m3 = (q**f * m2 + c * z) / 2**last
            check.check(
                f'two-window endpoint {label}',
                b * q**d * m0 - p * m1 == -a * 2**ell * m2,
            )
            check.check(
                f'three-window endpoint {label}',
                qq * q**d * m0 - r * m1 == -a * 2 ** (ell + last) * m3,
            )
            count += 1
    check.check('endpoint finite domain', count == 2187)
    print(f'Endpoint identities: {count} exact rational rows across three maps.')


def zero_controls(check: Checker) -> None:
    """Preserve the real seed and cycle examples where one form vanishes."""
    word = list(map(int, '111010010001010'))
    powers, carries = prefix_data(word)
    rows = anchors(word)
    check.check(
        'seed-7 anchors', rows[:4] == [(0, 3, 1), (4, 1, 2), (7, 1, 3), (11, 1, 1)]
    )
    banks = [affine_bank(powers, carries, *row[:2]) for row in rows[:4]]
    vector = [629, -963, 295, 195]
    scales, tolls = [9, 1, 1, 1], [1, 3, 7, 1]
    check.check('seed-7 carry kernel', sum(u * a for u, a in zip(vector, tolls)) == 0)
    u, v = affine_image(vector, scales, banks)
    check.check('seed-7 exact affine form', (u, v) == (F(9, 4096), F(-63, 4096)))
    check.check('seed-7 actual zero', u * 7 + v == 0)
    check.check(
        'seed-7 false bound if zero omitted', (4 - abs(v)) / abs(u) == F(16321, 9) > 7
    )
    first = affine_image([3, -1, 0, 0], scales, banks)
    second = affine_image([7, 0, -1, 0], scales, banks)
    check.check(
        'seed-7 full rank', first[0] * second[1] - first[1] * second[0] == F(45, 64)
    )
    x = 7
    for t, bit in enumerate(word):
        check.check(f'seed-7 direct letter {t}', x % 2 == bit)
        x = step(x)
    for q, c, seed, d, g in ((3, 1, 1, 1, 1), (3, -1, 5, 2, 1), (5, 1, 1, 2, 3)):
        x = seed
        for _ in range(d + g):
            x = step(x, q, c)
        y = (q - 2) * seed + c
        check.check(f'cyclic map control {q},{c}', x == seed and y == 2**d)
        check.check(
            f'cyclic bank control {q},{c}', q**d + c * (2**g - 1) == 2 ** (d + g)
        )
        # Difference of successive period banks is zero at the actual bank 1.
        slope, intercept = 1 - F(q**d, 2 ** (d + g)), -F(c * (2**g - 1), 2 ** (d + g))
        check.check(f'cyclic zero retained {q},{c}', slope + intercept == 0)
    check.check(
        '3x-1 zero-chart fixed point', step(1, 3, -1) == 1 and (3 - 2) * 1 - 1 == 0
    )
    print(
        'Zero controls: a full-rank seed-7 exception, three cycles and the separate zero-chart fixed point.'
    )


def main() -> int:
    """Run all finite evidence checks."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    certificate_checks(check)
    endpoint_checks(check)
    zero_controls(check)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
