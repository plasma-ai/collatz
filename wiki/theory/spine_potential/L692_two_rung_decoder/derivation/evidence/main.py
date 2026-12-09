#!/usr/bin/env python3
"""Exact evidence for the keyhole rendering of the tape integrality predicate.

Claim (the lead's Proposition): on a rung subsequence that is SPREAD --
(T) Q_j = floor(2^{A_j}/D_j) -> oo, and (S) Q_{j'} < 2^{A_j} for consecutive
j < j' -- a 2-adic seed v is a natural number exactly when its keyhole-visible
residue family vanishes at all sufficiently deep rungs of the subsequence.

Vocabulary is the keyhole_ladder_rigidity lead's:
    D_j = |2^{A_j} - 3^{K_j}|,  1 < D_j < 2^{A_j}
    R_j = v mod 2^{A_j},  Xh_j = (D_j R_j) mod 2^{A_j},  r_j = Xh_j mod D_j
    2^{A_j} = Q_j D_j + S_j,   l_j(0) = Q_j + [0 < S_j]

The universal statement is the displayed proof; this program is exact finite
corroboration of its two directions and of the ladder hypotheses.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

# the pinned transport spine, as named on the rigidity lead
SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (65, 41), (84, 53), (149, 94))
# tight rungs (Q = 1), for the disjoint-subsequence contrast
TIGHT = ((3, 1), (4, 3), (20, 1), (21, 1), (66, 1), (85, 1), (150, 1))


def conductor(a: int, k: int) -> int:
    """Compute conductor."""
    return abs(2**a - 3**k)


def admissible(a: int, k: int) -> bool:
    """Compute admissible."""
    return k >= 1 and 1 < conductor(a, k) < 2**a


def residue(v: int, a: int, d: int) -> int:
    """Compute residue."""
    return ((d * (v % 2**a)) % 2**a) % d


def lift_count_at_zero(a: int, d: int) -> int:
    """Compute lift count at zero."""
    q, s = divmod(2**a, d)
    return q + (1 if s > 0 else 0)


def parse_args() -> argparse.Namespace:
    """Compute parse args."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output',
        nargs='?',
        type=Path,
        default=Path(__file__).with_name('output') / 'result.json',
    )
    return parser.parse_args()


def main() -> int:
    """Run the evidence verification suite."""
    args = parse_args()
    result: dict = {}

    rows = [
        (a, k, conductor(a, k), lift_count_at_zero(a, conductor(a, k)))
        for a, k in SPINE
        if admissible(a, k)
    ]
    print('[1] admissible pinned-spine rungs (A, K, D, l(0)):')
    for a, k, d, e in rows:
        print(f'    ({a:3d},{k:3d})  D={d}  l(0)={e}')
    result['spine_rungs'] = rows

    # --- forward: r_j(n) = 0 for every natural n with D_j * n < 2^{A_j} -----
    forward = 0
    for a, _, d, e in rows:
        for n in range(e):  # n <= Q_j  <=>  n < l_j(0)
            if not (d * n < 2**a):
                raise AssertionError((a, d, n))
            if not (residue(n, a, d) == 0):
                raise AssertionError((a, d, n))
            forward += 1
        if not (residue(e, a, d) != 0):  # and it leaves 0 immediately after
            raise AssertionError((a, d, e))
    print(
        f'[2] forward direction: {forward} (rung, n) pairs with n <= Q_j all give '
        f'r_j(n) = 0, and r_j(Q_j + 1) != 0 at every rung'
    )
    result['forward_pairs_checked'] = forward

    # --- the tail-zero sets are the initial segments {0 .. min_j Q_j} ------
    tails = []
    for start in range(len(rows)):
        tail = rows[start:]
        cut = min(e for *_, e in tail)
        inside = all(
            all(residue(v, a, d) == 0 for a, _, d, _ in tail) for v in range(cut)
        )
        outside = any(residue(cut, a, d) != 0 for a, _, d, _ in tail)
        if not (inside and outside):
            raise AssertionError((start, cut))
        tails.append((rows[start][0], cut))
        print(
            f'[3] tail from A={rows[start][0]:3d}: min_j l_j(0) = {cut:4d}; '
            f'{{0..{cut - 1}}} all-zero = {inside}; {cut} leaves zero = {outside}'
        )
    result['tail_zero_cuts'] = tails

    # --- exhaustive converse at truncation ---------------------------------
    lad = [(a, k, conductor(a, k)) for a, k in ((5, 3), (8, 5), (19, 12))]
    fiber = [v for v in range(2**19) if all(residue(v, a, d) == 0 for a, _, d in lad)]
    cut = min(lift_count_at_zero(a, d) for a, _, d in lad)
    if not (fiber == list(range(cut))):
        raise AssertionError((fiber[:10], cut))
    print(
        f'[4] exhaustive converse mod 2^19 on {[(a, k) for a, k, _ in lad]}: '
        f'all-zero fiber = {fiber} = the naturals below min_j l_j(0) = {cut}; '
        f'no non-integral seed appears'
    )
    result['truncated_converse'] = {'fiber': fiber, 'cut': cut}

    # --- (S) along the spine ------------------------------------------------
    spread = [
        (
            rows[i][0],
            rows[i + 1][0],
            rows[i + 1][3],
            2 ** rows[i][0],
            rows[i + 1][3] < 2 ** rows[i][0],
        )
        for i in range(len(rows) - 1)
    ]
    if not (all(ok for *_, ok in spread)):
        raise AssertionError(spread)
    print(
        f"[5] (S) Q_{{j'}} < 2^{{A_j}} at every consecutive spine pair: "
        f'{[(a, a2, e2) for a, a2, e2, _, _ in spread]} -- all hold'
    )
    result['spread_condition'] = spread

    # --- the two subsequences read different things ------------------------
    contrast = []
    for label, rungs in (('spine', SPINE), ('tight', TIGHT)):
        for a, k in rungs:
            if not admissible(a, k):
                continue
            d = conductor(a, k)
            first = next((n for n in range(26) if residue(n, a, d) != 0), None)
            contrast.append((label, a, k, lift_count_at_zero(a, d), first))
    # every tight rung leaves zero already at n = 2; deep spine rungs never do
    if not (all(first == 2 for lab, *_, first in contrast if lab == 'tight')):
        raise AssertionError(
            'check failed: all(first == 2 for lab, *_, first in contrast if lab == "tight")'
        )
    if not (any(first is None for lab, *_, first in contrast if lab == 'spine')):
        raise AssertionError(
            'check failed: any(first is None for lab, *_, first in contrast if lab == "spine")'
        )
    print(
        '[6] the two subsequences read different things (first n<=25 with r_j(n) != 0):'
    )
    for lab, a, k, e, first in contrast:
        print(
            f'    {lab:5s} ({a:3d},{k:3d}) l(0)={e:4d}: '
            f'{"never in 0..25" if first is None else f"n={first}"}'
        )
    result['subsequence_contrast'] = contrast

    result['scope'] = (
        'Finite exact corroboration only. (T) is a hypothesis about the '
        "infinite ladder that no finite table establishes -- the spine's "
        'l_j(0) are 7, 20, 74, 88, 479, 108 and are NOT monotone. The '
        'universal statement is the displayed proof.'
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(
        'PASS keyhole rendering: integrality is exactly tail-vanishing of the '
        'residue family on a spread subsequence'
    )
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
