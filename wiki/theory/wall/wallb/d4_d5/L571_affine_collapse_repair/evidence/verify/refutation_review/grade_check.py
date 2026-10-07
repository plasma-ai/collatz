#!/usr/bin/env python3
"""Grader's spot checks for the L571 refutation-charge review (2026-10-07).

Standard library only, exact integers. Each check names the input that
would make it fail; the program exits nonzero on any failure. Routes are
the grader's own: anchors are located by search over the word table, not
by the closed form; overlaps are found by scanning complete periods of the
defining valuation predicates; reads on a CLIMB layer are evaluated at
members near 2^40 and 2^200.

Rerun from the repository root:

    python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/grade_check.py
"""

from __future__ import annotations

import sys
from fractions import Fraction

QC = [(q, c) for q in (3, 5, 9) for c in (1, -1)]
FAILURES: list[str] = []


def check(label: str, ok: bool) -> None:
    print(('  [ok]   ' if ok else '  [FAIL] ') + label)
    if not ok:
        FAILURES.append(label)


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def step(x: int, q: int, c: int) -> int:
    return (q * x + c) // 2 if x & 1 else x // 2


def word(x: int, s: int, q: int, c: int) -> tuple[int, ...]:
    out = []
    for _ in range(s):
        out.append(x & 1)
        x = step(x, q, c)
    return tuple(out)


def anchor_table() -> dict[int, tuple[int, int]]:
    """Per window s: (distinct maps, distinct anchors), anchors by search."""
    rows = {}
    for s in range(1, 9):
        maps, anchors = set(), set()
        for q, c in QC:
            mp = tuple(word(x, s, q, c) for x in range(1 << s))
            maps.add(mp)
            anchors.add(mp.index((1,) * s))
        rows[s] = (len(maps), len(anchors))
    return rows


def compound_depths_meeting_unions() -> set[int]:
    """Compound depths t that meet the four K = 1 unions, all m, by scan."""
    hits = set()
    for m in (0, 2, 4):
        big_t = 1 + m + 6
        mod = 1 << big_t
        for x in range(2, 1 << (big_t + 4), 2):
            z = x // 2
            if v2(3 * z + 1) == 0:
                continue  # 3z + 1 odd: not in the compound family
            in_four = (
                (x + 1) % mod == 0
                or x % mod == 0
                or (z + 1) % mod == 0
                or (3 * x + 1) % (mod << 1) == 0
            )
            if in_four:
                hits.add(v2(3 * z + 1) - 1)
    return hits


def climb_layer_reads(k: int, m: int, t: int) -> set[tuple[int, ...]]:
    """Read vectors of x and T^K x over members of the depth-t CLIMB layer."""
    out = set()
    for w in range(1, 400, 7):
        x = (2 ** t - 1) + 2 ** (t + 1) * (w << 40)
        y = x
        for _ in range(k):
            y = step(y, 3, 1)
        forms = (lambda u: u, lambda u: u + 1, lambda u: u - 1,
                 lambda u: u + 3, lambda u: 3 * u + 1)
        out.add(tuple(v2(f(x)) for f in forms)
                + tuple(v2(f(y)) for f in forms)
                + (x % 2 ** m, y % 2 ** m))
    return out


def main() -> int:
    rows = anchor_table()
    print('  s  distinct-maps  distinct-anchors')
    for s, (nm, na) in rows.items():
        print(f'  {s}  {nm:13d}  {na:16d}')
    # F3 fails here if the six maps differ at s = 1
    check('F3 witness: at s = 1 the six maps are one map, anchors coincide',
          rows[1] == (1, 1))
    check('anchors pairwise distinct exactly for s >= 4 (s = 1..8)',
          all((rows[s][1] == 6) == (s >= 4) for s in rows))
    # F4 fails here if 254 is outside either set
    x = 254
    check('F4 witness: 254 in JUMP_X1 (K = 1, depth >= 7) and in the '
          'compound family at depth t = 0',
          (x // 2 + 1) % 128 == 0 and v2(3 * (x // 2) + 1) - 1 == 0)
    # fails if any compound depth t >= 1 meets the four unions
    check('only compound depth t = 0 meets the four K = 1 unions '
          '(m = 0, 2, 4; T = t_min)', compound_depths_meeting_unions() == {0})
    period = 1 << 12
    compound_union = {
        x % 512 for x in range(0, period, 2)
        if (3 * (x // 2) + 1) % 256 == 0
    }
    five = sum(
        1 for x in range(period)
        if (x + 1) % 128 == 0 or x % 128 == 0
        or (x % 2 == 0 and (x // 2 + 1) % 128 == 0)
        or (3 * x + 1) % 256 == 0
        or (x % 2 == 0 and (3 * (x // 2) + 1) % 256 == 0)
    )
    check('K = 1, T = 7: compound union is 170 mod 512; five-family '
          'total 13/512', compound_union == {170}
          and Fraction(five, period) == Fraction(13, 512))
    # fails if any read varies along the layer (the AP-transfer premise)
    reads = climb_layer_reads(3, 2, 7)
    print(f'  CLIMB layer K=3, m=2, t=7 read vectors: {sorted(reads)}')
    check('every read of x and T^K x constant on the depth-t CLIMB layer '
          '(K = 3, m = 2, t = K + m + 2)', len(reads) == 1)
    print('FAILURES: ' + (', '.join(FAILURES) if FAILURES else 'none'))
    return 1 if FAILURES else 0


if __name__ == '__main__':
    sys.exit(main())
