"""Exact conditional-composition counts after the L1179 overlap event.

Finite diagnostics only: integer colors/counts, logarithms for reporting.
Full domain: M=8,16,32,64,128 and 1,736 directly enumerated small words.
The --quick mode retains M=8,16 and all small-word checks. Integer colors
and counts use Python arithmetic; output ratios and logs are diagnostics.
No asymptotic claim is inferred. Dependencies: standard library and tools.
"""

from __future__ import annotations

import itertools
import json
import math
from collections.abc import Iterator
from pathlib import Path

from tools import Checker, evidence_parser

EPS_DEN = 128


def compositions(n: int, h: int) -> Iterator[tuple[int, ...]]:
    """Enumerate all positive compositions by their cut locations."""
    for cuts in itertools.combinations(range(1, h), n - 1):
        yield tuple(b - a for a, b in zip((0, *cuts), (*cuts, h)))


def center(r: int, q: int) -> int:
    """Return the centered representative for an odd modulus."""
    return (r + q // 2) % q - q // 2


def white(n: int, xi: int, j: int, height: int, eps_den: int = EPS_DEN) -> bool:
    """Evaluate the exact paired color at one conductor and height."""
    q = 3 ** (n - 2 * j + 2)
    return eps_den * abs(center(xi * pow(2, 1 - height, q), q)) > q


def fiber_white_tail(n: int, h: int, xi: int, cutoff: int) -> tuple[list[int], int]:
    """Count compositions with <=cutoff marked whites; even n only."""
    if not (n % 2 == 0 and h >= n):
        raise ArithmeticError('Finite obligation failed: n % 2 == 0 and h >= n')
    # Entry r is exact number of positive compositions, not a probability.
    prev = [[0] * (cutoff + 1) for _ in range(h + 1)]
    prev[0][0] = 1
    for j in range(1, n // 2 + 1):
        cur = [[0] * (cutoff + 1) for _ in range(h + 1)]
        prefix = [0] * (cutoff + 1)
        weighted = [0] * (cutoff + 1)
        q = 3 ** (n - 2 * j + 2)
        residue = xi * 2 % q  # height zero; multiply by inverse two each row
        inv2 = pow(2, -1, q)
        for y in range(h + 1):
            is_white = EPS_DEN * abs(center(residue, q)) > q
            if y >= 2:
                for w in range(cutoff + 1):
                    prefix[w] += prev[y - 2][w]
                    weighted[w] += prefix[w]
                    cur[y][w] = weighted[w]
                if is_white and y >= 3:
                    for w in range(cutoff + 1):
                        cur[y][w] -= 2 * prev[y - 3][w]
                        if w:
                            cur[y][w] += 2 * prev[y - 3][w - 1]
            residue = residue * inv2 % q
        prev = cur
    counts = prev[h]
    if not (all(a >= 0 for a in counts)):
        raise ArithmeticError('Finite obligation failed: all(a >= 0 for a in counts)')
    total = math.comb(h - 1, n - 1)
    if not (sum(counts) <= total):
        raise ArithmeticError('Finite obligation failed: sum(counts) <= total')
    return counts, total


HERE = Path(__file__).resolve().parent


def block_counts(
    n: int,
    xi: int,
    pair_offset: int,
    height_offset: int,
    letters: int,
    height: int,
    cutoff: int,
    charge_above: int = -1,
) -> tuple[list[int], int]:
    """Count a shifted block, optionally charging only above a given height."""
    if letters % 2 or height < letters:
        raise ValueError('An even positive-composition block is required')
    prev = [[0] * (cutoff + 1) for _ in range(height + 1)]
    prev[0][0] = 1
    for j in range(1, letters // 2 + 1):
        cur = [[0] * (cutoff + 1) for _ in range(height + 1)]
        prefix = [0] * (cutoff + 1)
        weighted = [0] * (cutoff + 1)
        q = 3 ** (n - 2 * (pair_offset + j) + 2)
        residue = xi * pow(2, 1 - height_offset, q) % q
        inv2 = pow(2, -1, q)
        for y in range(height + 1):
            is_white = 128 * abs(center(residue, q)) > q
            charge = y > charge_above and is_white
            if y >= 2:
                for w in range(cutoff + 1):
                    prefix[w] += prev[y - 2][w]
                    weighted[w] += prefix[w]
                    cur[y][w] = weighted[w]
                if charge and y >= 3:
                    for w in range(cutoff + 1):
                        cur[y][w] -= 2 * prev[y - 3][w]
                        if w:
                            cur[y][w] += 2 * prev[y - 3][w - 1]
            residue = residue * inv2 % q
        prev = cur
    counts = prev[height]
    total = math.comb(height - 1, letters - 1)
    if any(c < 0 for c in counts) or sum(counts) > total:
        raise ArithmeticError('Invalid exact block count')
    return counts, total


def checks() -> int:
    """Compare exact block recurrences against direct word enumeration."""
    checked = 0
    for n, offj, offh, letters, height in [
        (6, 0, 0, 6, 9),
        (8, 1, 3, 4, 8),
        (10, 2, 7, 6, 10),
    ]:
        for xi in [1, 2, 7, 32]:
            for above in [-1, height // 2]:
                counts, total = block_counts(
                    n, xi, offj, offh, letters, height, letters // 2, above
                )
                direct = [0] * (letters // 2 + 1)
                for word in compositions(letters, height):
                    w = 0
                    for j in range(1, letters // 2 + 1):
                        y = sum(word[: 2 * j])
                        w += (
                            word[2 * j - 2] + word[2 * j - 1] == 3
                            and y > above
                            and white(n, xi, offj + j, offh + y)
                        )
                    direct[w] += 1
                    checked += 1
                if direct != counts or sum(counts) != total:
                    raise ArithmeticError('Block recurrence disagrees with enumeration')
    return checked


def data(m: int) -> dict[str, object]:
    """Check one quotient-core continuation and return its exact counts."""
    n, g, d1 = 8 * m, 10, 4 * m
    q, n2 = 3**n, 6 * m - 2
    q2 = 3**n2
    rise = q.bit_length() - 1 - d1 - 12
    d2 = rise - g
    r2 = (q2 + 2**rise - 1) // 2**rise
    if r2 % 2 == 0:
        r2 += 1
    if r2 % 3 == 0:
        r2 += 2
    r1 = 2**rise * r2 - q2
    xi = r1 * pow(2, d1 + 2, q) % q
    j2, e2 = m + 2, d1 + g + 3
    ell, height = 6 * m - 4, 12 * m - g - 3
    eta_integer = 2 ** (d2 - 1) * r2
    eta = eta_integer % (3**ell)
    if (xi * pow(2, -e2, 3**ell) - eta) % (3**ell):
        raise ArithmeticError('Incorrect inherited tail frequency')
    if 2 ** (g + 1) * eta_integer != q2 + r1:
        raise ArithmeticError('Incorrect restart numerator identity')
    if not (0 < 2**rise * r2 - q2 < 4 * 2**rise):
        raise ArithmeticError('Incorrect quotient-core interval')
    if white(n, xi, 1, 3) or white(n, xi, j2, e2):
        raise ArithmeticError('The prescribed marked endpoints must be black')
    for j in range(1, ell // 2 + 1):
        qq = 3 ** (ell - 2 * j + 2)
        for y in [3, min(height, d2 + 1), height]:
            lhs = xi * pow(2, 1 - e2 - y, qq) % qq
            rhs = eta * pow(2, 1 - y, qq) % qq
            if lhs != rhs:
                raise ArithmeticError('Pair colors not transported exactly')
    cutoff = max(1, n // 100)
    middle, middle_total = block_counts(n, xi, 1, 3, 2 * m - 2, 4 * m - 3, cutoff)
    tail, tail_total = block_counts(ell, eta, 0, 0, ell, height, cutoff)
    late, late_total = block_counts(ell, eta, 0, 0, ell, height, cutoff, d2)
    if tail_total != late_total:
        raise ArithmeticError('Inconsistent tail normalization')
    conditioned = [
        sum(middle[i] * tail[w - i] for i in range(w + 1)) for w in range(cutoff + 1)
    ]
    denom = middle_total * tail_total
    if not (
        sum(conditioned) * tail_total <= sum(tail) * denom and sum(tail) <= sum(late)
    ):
        raise ArithmeticError('Conditional count bounds fail')
    if m <= 16:
        original, orig_total = block_counts(n, xi, j2, e2, ell, height, cutoff)
        if original != tail or orig_total != tail_total:
            raise ArithmeticError('Global and restarted counts disagree')
        alt, alt_total = fiber_white_tail(ell, height, eta, cutoff)
        if alt != tail or alt_total != tail_total:
            raise ArithmeticError('Independent inherited DP disagrees')
    probability = 4 * (g - 1) * denom / math.comb(16 * m - 1, 8 * m - 1)

    def report(count: int, total: int) -> dict[str, float | None]:
        return {
            'probability': count / total,
            'minus_log_per_n': (math.log(total) - math.log(count)) / n
            if count
            else None,
        }

    return {
        'm': m,
        'n': n,
        'tail_letters': ell,
        'tail_height': height,
        'tail_dyadic_depth': d2 - 1,
        'core_bits': r2.bit_length(),
        'late_height_budget': height - d2,
        'cutoff': cutoff,
        'overlap_event_probability': probability,
        'conditional_all_zero': report(conditioned[0], denom),
        'conditional_all_low': report(sum(conditioned), denom),
        'conditional_tail_low': report(sum(tail), tail_total),
        'conditional_after_second_top_low': report(sum(late), tail_total),
        'exact_counts': {
            'conditional': list(map(str, conditioned)),
            'denominator': str(denom),
            'tail': list(map(str, tail)),
            'late': list(map(str, late)),
            'tail_denominator': str(tail_total),
        },
    }


def main() -> int:
    """Check the full declared domain unless --quick explicitly reduces it."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checked = checks()
    checker.check(
        'shifted block counts against 1,736 enumerated words', checked == 1736
    )
    levels = [8, 16] if args.quick else [8, 16, 32, 64, 128]
    rows = []
    for m in levels:
        row = data(m)
        rows.append(row)
        print(
            json.dumps({k: v for k, v in row.items() if k != 'exact_counts'}),
            flush=True,
        )
    checker.check(
        'complete prescribed continuation domain', [r['m'] for r in rows] == levels
    )
    checker.check(
        'all conditional exact-count records retained',
        all('denominator' in r['exact_counts'] for r in rows),
    )
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'diagnostics.json').write_text(
        json.dumps({'enumerated_words': checked, 'rows': rows}, indent=2) + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
