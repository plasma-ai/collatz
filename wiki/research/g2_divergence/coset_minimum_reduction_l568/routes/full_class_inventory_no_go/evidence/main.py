#!/usr/bin/env python3
"""PR-2 filing-readiness driver for R-7/R-8/R-9 (Tier-0 evidence).

Exact Python integers, standard library only.  This reruns six budget rows,
the two licensed rows at t* +/- 3, the stated defect/non-defect checks, a
synthetic planted harness control, and a predeclared 12/1206-cell slice of
the R-7 search at the full lambda <= 2^17 cap.  It deliberately does not
claim to rerun the archived 1206-cell exhaustion.
"""

from __future__ import annotations

import argparse
import json
import sys
from itertools import combinations_with_replacement
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from probe_budget_rows import ROWS, conductor


def is_power_of_two(n: int) -> bool:
    """Return whether ``n`` is a positive power of two."""
    return n > 0 and n & (n - 1) == 0


def is_prime_trial(n: int) -> bool:
    """Return whether ``n`` is prime by trial division."""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def odd_part(n: int) -> int:
    """Return the odd part of ``|n|``, or 0 when ``n == 0``."""
    n = abs(n)
    if n == 0:
        return 0
    return n // (n & -n)


def make_alphabet() -> tuple[set[int], list[int]]:
    """Build the 46,530-element odd-part search alphabet and base letter list."""
    q = [
        1,
        5,
        13,
        139,
        7153,
        5077565,
        conductor(46, 29),
        conductor(65, 41),
        conductor(84, 53),
    ]
    alphabet: set[int] = set()
    for length in (1, 2, 3):
        for letters in combinations_with_replacement(q, length):
            word = 1
            for value in letters:
                word *= value
            for gamma in range(94 * length):
                alphabet.add(word * 3**gamma)
    if len(alphabet) != 46530:
        raise AssertionError(f'expected alphabet size 46530, got {len(alphabet)}')
    return alphabet, q


def search_cell(
    base: int, D: int, alphabet: set[int], cap: int
) -> list[dict[str, Any]]:
    """Search ``base +/- lam * D`` for ``1 <= lam <= cap`` with odd part in ``alphabet``."""
    hits = []
    for lam in range(1, cap + 1):
        ld = lam * D
        for sign in (-1, 1):
            op = odd_part(base + sign * ld)
            if op in alphabet:
                hits.append({'lambda': lam, 'sign': sign, 'odd_part': str(op)})
    return hits


def budget_rows() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Verify recorded budget rows and licensed ``t* +/- 3`` mutations."""
    rows = []
    mutations = []
    for current, previous, expected_floor, expected_ceil, role in ROWS:
        A, K = current
        Ap, Kp = previous
        D, Dp = conductor(A, K), conductor(Ap, Kp)
        t = A + Ap - 2
        denominator = D * Dp
        q, rem = divmod(1 << t, denominator)
        ceil = q + (rem != 0)
        if (q, ceil) != (expected_floor, expected_ceil):
            raise AssertionError(
                f'budget row {(A, K)} expected {(expected_floor, expected_ceil)}, '
                f'got {(q, ceil)}'
            )
        if not (0 < rem < denominator):
            raise AssertionError(
                f'expected strict remainder in (0, {denominator}), got {rem}'
            )
        row = {
            'current': [A, K],
            'previous': [Ap, Kp],
            't_star': t,
            'floor': q,
            'ceil': ceil,
            'remainder': str(rem),
            'role': role,
        }
        rows.append(row)
        if role.startswith('licensed'):
            controls = []
            for dt in (-3, 0, 3):
                fq, fr = divmod(1 << (t + dt), denominator)
                controls.append(
                    {
                        'delta_t': dt,
                        'floor': fq,
                        'ceil': fq + (fr != 0),
                        'remainder': str(fr),
                    }
                )
            if not (controls[0]['ceil'] < ceil < controls[2]['ceil']):
                raise AssertionError(
                    f'licensed t* +/- 3 monotonicity failed at {(A, K)}: {controls}'
                )
            mutations.append({'current': [A, K], 'controls': controls})
    return rows, mutations


def species_checks() -> dict[str, Any]:
    """Verify defect witnesses and non-defect exclusions for 463, 17787, and 4571."""
    witnesses = {
        7: {'a': 3, 'b': 0, 'decorator': 1},
        11: {'a': 4, 'b': 3, 'decorator': 1},
        25: {'a': 1, 'b': 3, 'decorator': 1},
        47: {'a': 7, 'b': 4, 'decorator': 1},
        73: {'a': 3, 'b': 4, 'decorator': 1},
        75: {'a': 1, 'b': 3, 'decorator': 3},
    }
    for n, w in witnesses.items():
        if n != w['decorator'] * abs(2 ** w['a'] - 3 ** w['b']):
            raise AssertionError(f'defect witness failed for n={n}: {w}')

    # 463, side 2^a-3^b: b=0 gives 2^a=464, impossible.  For b>=1,
    # mod 3 makes a even; the small case a=2 fails directly, and mod 8
    # makes b even for a>=4.  Difference-of-squares primality would force
    # 2^(a/2+1)=464, also impossible.
    if not is_prime_trial(463):
        raise AssertionError('expected 463 to be prime')
    if is_power_of_two(464):
        raise AssertionError('464 must not be a power of two')
    if 2**2 - 463 in {3**b for b in range(20)}:
        raise AssertionError('unexpected 3^b match for 2^2 - 463')
    if 463 % 3 != 1 or 463 % 8 != 7:
        raise AssertionError('unexpected residue of 463 mod 3 or mod 8')
    if (1 << ((464).bit_length() - 1)) == 464:
        raise AssertionError('464 unexpectedly matched power-of-two bit length')
    # Side 3^b-2^a: mod 3 makes a odd; for a>=3, mod 8 would require a
    # power of 3 congruent to 7.  The only small odd a is a=1, requiring
    # 3^b=465.
    if {pow(3, b, 8) for b in range(1, 5)} != {1, 3}:
        raise AssertionError('unexpected powers of 3 mod 8')
    if not (3**5 < 465 < 3**6):
        raise AssertionError('expected 3^5 < 465 < 3^6')

    # 3 | 17787 forces b=0 in either signed defect equation, since 2^a
    # is nonzero mod 3.  The only positive remaining candidate is 17788.
    if 17787 % 3 != 0 or is_power_of_two(17788):
        raise AssertionError('17787 non-defect check failed')

    # Only the stated side of 4571 is closed: for a>=3,
    # 2^a-3^b=4571 would require 3^b == 5 mod 8.  Check a<3 directly.
    if 4571 % 8 != 3:
        raise AssertionError('expected 4571 == 3 mod 8')
    if 5 in {pow(3, b, 8) for b in range(1, 5)}:
        raise AssertionError('5 unexpectedly appeared among powers of 3 mod 8')
    if not all((1 << a) - 4571 not in {3**b for b in range(20)} for a in range(3)):
        raise AssertionError('small-a check for 4571 failed')

    return {
        'base_members': {str(n): w for n, w in witnesses.items()},
        '463_nondefect_both_sides': True,
        '17787_nondefect_both_sides': True,
        '4571_2power_minus_3power_side_excluded_mod8': True,
        '4571_3power_minus_2power_side': 'OPEN -- deliberately not claimed',
    }


def no_go_slice() -> dict[str, Any]:
    """Run the 12-cell R-7 spot slice and planted control."""
    alphabet, q = make_alphabet()
    D8 = conductor(149, 94)
    D7, D6, D5, D4, D3 = (
        conductor(84, 53),
        conductor(65, 41),
        conductor(46, 29),
        conductor(27, 17),
        conductor(19, 12),
    )
    legs = [1, D7, D6, D5, D4, D3, 139, 13, 5]
    cells = [
        (0, legs[0]),
        (1, legs[1]),
        (2, legs[2]),
        (3, legs[3]),
        (10, legs[4]),
        (20, legs[5]),
        (40, legs[6]),
        (60, legs[7]),
        (80, legs[8]),
        (100, legs[0]),
        (120, legs[1]),
        (133, legs[2]),
    ]
    cap = 1 << 17
    rows = []
    for s, leg in cells:
        hits = search_cell(463 * (1 << s) * leg, D8, alphabet, cap)
        if hits:
            raise AssertionError(f'unexpected hits at offset={s}, leg={leg}: {hits}')
        rows.append({'offset': s, 'leg': str(leg), 'lambda_cap': cap, 'hits': hits})

    # Harness plant: same membership/search code, with a known alphabet
    # odd part at lambda=2 on the minus leg.
    planted_u = 5 * 3**2
    planted_base = 2 * D8 + planted_u
    planted_hits = search_cell(planted_base, D8, alphabet, 8)
    expected = {'lambda': 2, 'sign': -1, 'odd_part': str(planted_u)}
    if expected not in planted_hits:
        raise AssertionError(
            f'planted control {expected} not recovered in {planted_hits}'
        )
    return {
        'D8': str(D8),
        'Q8': [str(x) for x in q],
        'alphabet_size': len(alphabet),
        'full_grid_cells_recorded_elsewhere': 134 * 9,
        'slice_cells_checked': len(rows),
        'slice': rows,
        'all_slice_hits_zero': True,
        'planted_control': {
            'expected': expected,
            'all_hits': planted_hits,
            'recovered': True,
        },
        'scope_warning': '12-cell slice only; not a rerun of the recorded 1206-cell exhaustion',
    }


def main() -> None:
    """Run all PR-2 filing-readiness checks and optionally write JSON output."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', default=None)
    args = ap.parse_args()
    rows, mutations = budget_rows()
    payload = {
        'probe': 'PR-2 filing-readiness evidence',
        'budget_rows': rows,
        'licensed_t_star_mutations': mutations,
        'extension_rung_N5_licensing': 'NOT ESTABLISHED',
        'species': species_checks(),
        'r7_slice': no_go_slice(),
        'all_executed_checks_pass': True,
    }
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as fh:
            json.dump(payload, fh, indent=2, sort_keys=True)
            fh.write('\n')
    print(
        'PASS: budget pair/mutations, species riders, planted control, and 12/1206 full-cap spot cells'
    )


if __name__ == '__main__':
    main()
