#!/usr/bin/env python3
"""Check exact phase blocks and three positive marked-pair expectations.

Recompute 16,040 binary identities, two counterexamples, 60 independent word
sums and 18 sets of integer enclosures. Quick mode keeps all small checks
and the four level-40 samples. No asymptotic or uniform mixing claim is
checked. Standard-library exact integer/rational arithmetic; expected full
runtime under one minute, memory below 100 MiB. Inputs resolve beside this
file. Run from the repository root with uv run --no-sync python and this path.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def white(n: int, xi: int, j: int, y: int, eps_den: int = 256) -> bool:
    """Decide the exact white condition at a paired column and height."""
    modulus = 3 ** (n - 2 * j + 2)
    residue = xi * pow(2, 1 - y, modulus) % modulus
    return min(residue, modulus - residue) * eps_den > modulus


def enclosure(
    n: int, xi: int, height: int, mode: str = 'full', start: int = 0, eps_den: int = 256
) -> tuple[int, int, int]:
    """Enclose the selected marked weight by integer dyadic numerators."""
    pairs = n // 2
    horizon = (3**n - 1).bit_length() + (eps_den - 1).bit_length()

    def active(j: int, y: int) -> bool:
        return (
            mode == 'full'
            or (mode == 'suffix' and j > start)
            or (mode == 'determined' and y - 1 >= horizon)
        )

    old = [0] * (height + 1)
    old[0] = 1
    modulus = 3**n
    for j in range(1, pairs + 1):
        new = [0] * (height + 1)
        prefix = second_prefix = 0
        residue = 2 * xi % modulus
        for y in range(height + 1):
            if y >= 2:
                prefix += old[y - 2]
                second_prefix += prefix
                new[y] = 2 * second_prefix
                if (
                    y >= 3
                    and active(j, y)
                    and (min(residue, modulus - residue) * eps_den > modulus)
                ):
                    new[y] -= 2 * old[y - 3]
                if not new[y] >= 0:
                    raise ArithmeticError('Failed exact obligation: new[y] >= 0')
            residue = (residue + (modulus if residue & 1 else 0)) // 2
        old = new
        modulus //= 9
    lower = sum((v << height - y for y, v in enumerate(old)))
    tail = sum(math.comb(height, k) for k in range(2 * pairs))
    exponent = height + pairs
    upper = lower + (tail << pairs)
    if not 0 <= lower <= upper <= 1 << exponent:
        raise ArithmeticError(
            'Failed exact obligation: 0 <= lower <= upper <= 1 << exponent'
        )
    return (lower, upper, exponent)


def enumerate_words(
    n: int, xi: int, height: int, mode: str, start: int = 0, eps_den: int = 256
) -> int:
    """Compute the retained mass by an independent exhaustive word sum."""
    pairs = n // 2
    horizon = (3**n - 1).bit_length() + (eps_den - 1).bit_length()

    def visit(j: int, y: int, marked: int, coefficient: int) -> int:
        if j == pairs:
            return coefficient << height + pairs - y - marked
        total = 0
        for b in range(2, height - y - 2 * (pairs - j - 1) + 1):
            newheight = y + b
            active = (
                mode == 'full'
                or (mode == 'suffix' and j + 1 > start)
                or (mode == 'determined' and newheight - 1 >= horizon)
            )
            is_white = active and b == 3 and white(n, xi, j + 1, newheight, eps_den)
            total += visit(j + 1, newheight, marked + is_white, coefficient * (b - 1))
        return total

    return visit(0, 0, 0, 1)


def intervals(result: tuple[int, int, int]) -> tuple[Fraction, Fraction]:
    """Convert exact numerators and denominator exponent into fractions."""
    low, high, exponent = result
    return (Fraction(low, 1 << exponent), Fraction(high, 1 << exponent))


def bit_checks() -> int:
    """Verify the declared binary blocks and the two exact counterexamples."""
    tested = 0
    for n in range(1, 7):
        K = (3**n - 1).bit_length()
        for xi in range(1, 3**n):
            if xi % 3 == 0:
                continue
            for j in range(1, n + 1):
                Q = 3 ** (n - j + 1)
                for L in (2, 8):
                    for A in (K + L, K + L + 2):
                        z = -xi * pow(Q, -1, 1 << A) % (1 << A)
                        c = xi * pow(2, -A, Q) % Q
                        if not Q * z + xi == c * (1 << A):
                            raise ArithmeticError(
                                'Failed exact obligation: Q * z + xi == c * (1 << A)'
                            )
                        if not z >> A - L == (1 << L) * c // Q:
                            raise ArithmeticError(
                                'Failed exact obligation: z >> A - L == (1 << L) * c // Q'
                            )
                        tested += 1
    n, j, xi, L, A = (6, 2, 347, 8, 11)
    Q = 3 ** (n - j + 1)
    p = (3 ** (j - 1) - 1).bit_length()
    if not p + L + 1 == A:
        raise ArithmeticError('Failed exact obligation: A == p + L + 1')
    q, r = divmod(xi, Q)
    z = -xi * pow(Q, -1, 1 << A) % (1 << A)
    zn = -r * pow(Q, -1, 1 << A) % (1 << A)
    c = r * pow(2, -A, Q) % Q
    if not (q, r, z, zn, c, Q) == (1, 104, 7, 8, 1, 243):
        raise ArithmeticError(
            'Failed exact obligation: (q, r, z, zn, c, Q) == (1, 104, 7, 8, 1, 243)'
        )
    if not (z >> A - L == 0 and zn >> A - L == 1):
        raise ArithmeticError(
            'Failed exact obligation: z >> A - L == 0 and zn >> A - L == 1'
        )
    if not min(c, Q - c) * 256 > Q:
        raise ArithmeticError('Failed exact obligation: min(c, Q - c) * 256 > Q')
    n, xi = (10, 896)
    if white(n, xi, 1, 3):
        raise ArithmeticError('Failed exact obligation: not white(n, xi, 1, 3)')
    if not white(n, xi, 2, 6):
        raise ArithmeticError('Failed exact obligation: white(n, xi, 2, 6)')
    r = xi * pow(2, -2, 3**n) % 3**n
    if not (r == 224 and (r & -r).bit_length() - 1 == 5):
        raise ArithmeticError(
            'Failed exact obligation: r == 224 and (r & -r).bit_length() - 1 == 5'
        )
    if not 6 < 3 + 5:
        raise ArithmeticError('Failed exact obligation: 6 < 3 + 5')
    return tested


def main() -> int:
    """Run the declared finite obligations and return their combined status."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check(
        '16,040 exact global-cutoff identities and both counterexamples',
        bit_checks() == 16040,
    )
    count = 0
    for n in (4, 5, 6, 7, 8):
        for xi in (1, 2, 5, 31):
            for mode in ('full', 'suffix', 'determined'):
                parameters = (n, xi, 16, mode, n // 4, 16)
                checker.check(
                    f'n={n}, xi={xi}, {mode}: independent word sum',
                    enclosure(*parameters)[0] == enumerate_words(*parameters),
                )
                count += 1
    checker.check('all 60 small word sums checked', count == 60)
    rows = json.loads(
        (Path(__file__).parent / 'assets/phase_weight_samples.json').read_text()
    )
    expected = {
        (n, label)
        for n in (40, 80, 160, 200)
        for label in ('one', 'cold_power', 'rho13', 'late_lift')
    }
    expected |= {(53, 'L1155'), (306, 'L1155')}
    checker.check(
        'complete retained sample domain without duplicates',
        len(rows) == len(expected)
        and {(row['n'], row['label']) for row in rows} == expected,
    )
    for row in rows:
        n, xi, label = (row['n'], int(row['xi']), row['label'])
        if args.quick and n != 40:
            continue
        q = 3**n
        t = 17 * (n // 2) // 20
        m = n - 2 * t
        k = q.bit_length() - 1 - 8
        kc = max(0, (3**m).bit_length() - 1 - 8)
        if label == 'one':
            expected_xi = 1
        elif label == 'cold_power':
            expected_xi = pow(2, k, q)
        elif label == 'rho13':
            expected_xi = 13 * pow(2, max(0, k - 4), q) % q
        elif label == 'late_lift':
            expected_xi = pow(2, 4 * t + kc, q)
        elif label == 'L1155':
            D = {53: 84, 306: 485}[n]
            residue = (1 << D) - q
            d1 = (q // (256 * abs(residue))).bit_length() - 1
            expected_xi = residue * pow(2, 2 + d1, q) % q
        else:
            raise ValueError('unrecognized frequency family')
        checker.check(
            f'n={n}, {label}: exact frequency and cutoff',
            xi == expected_xi
            and xi % 3 != 0
            and (row['height'] == 4 * n + 32)
            and (row['eps_den'] == 256)
            and (row['prefix_pairs'] == t)
            and (row['tail_level'] == m),
        )
        got = {}
        for mode in ('full', 'suffix', 'determined'):
            got[mode] = enclosure(n, xi, row['height'], mode, t, row['eps_den'])
            wanted = row[mode]
            checker.check(
                f'n={n}, {label}, {mode}: exact dyadic enclosure',
                got[mode]
                == (
                    int(wanted['lower']),
                    int(wanted['upper']),
                    wanted['denominator_power_two'],
                ),
            )
        if label == 'late_lift':
            atom = Fraction(math.comb(4 * t - 1, 2 * t - 1), 1 << 4 * t)
            eta = pow(2, kc, 3**m)
            core = enclosure(m, eta, 4 * m + 32)
            checker.check(
                f'n={n}: positive central prefix atom',
                intervals(got['suffix'])[0] >= atom * intervals(core)[0],
            )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
