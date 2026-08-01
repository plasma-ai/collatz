#!/usr/bin/env python3
"""CONVERGE 154.1 -- the missing third control for the 154.1 reopen condition.

The 154.1 adjudication's reopen condition (adjudication.md sec.5, item 2) asks a
repaired displacement transfer to survive two planted mutations: the
c = Delta = 13 saturation cell and the inhabited (7,11) c = -1 twin.  It names
the non-covariant input a repair must spend as

    "primitive c=1 arithmetic ... most plainly primitivity relative to Delta"

together with Delta > 0.

That naming conflates two different data:

    (P)  gcd(c, Delta) = 1          -- primitivity
    (U)  c = 1                      -- the literal unit normalisation

The c = Delta saturation control tests only the failure of (P).  If there is a
positive affine cell with Delta > 1 that is PRIMITIVE and still inhabited by an
actual positive cycle, then (P) + Delta > 0 + integral rungs is still not
enough, the planted battery is incomplete, and the reopen condition must name
(U), not (P).

This probe searches for exactly such a witness, and then asks whether the corner
window survives as a separating input.

Exact integers only; standard library only.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def step(y: int, c: int) -> int:
    return (3 * y + c) // 2 if y & 1 else y // 2


def cycle_of(x: int, c: int, bound: int):
    """The cycle x eventually enters, or None if it escapes the search box."""
    seen: dict[int, int] = {}
    y = x
    while y not in seen:
        if y <= 0 or y > bound:
            return None
        seen[y] = len(seen)
        y = step(y, c)
    cyc = [y]
    z = step(y, c)
    while z != y:
        cyc.append(z)
        z = step(z, c)
    return cyc


def cell_of(cyc: list[int], c: int):
    """(K, A, word-from-least-element) of a cycle of the two-branch 3n+c map."""
    a = len(cyc)
    x0 = min(cyc)
    i = cyc.index(x0)
    rot = cyc[i:] + cyc[:i]
    word = tuple(j for j, v in enumerate(rot) if v & 1)
    return len(word), a, word, x0


def carry(word) -> int:
    k = len(word)
    return sum(3 ** (k - 1 - i) * 2**q for i, q in enumerate(word))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-c", type=int, default=299)
    ap.add_argument("--bound", type=int, default=40000)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    witnesses = []
    seen_cycles: set[tuple[int, tuple[int, ...]]] = set()
    for c in range(1, args.max_c + 1, 2):        # c odd
        if c % 3 == 0:                            # keep a genuine 3n+c problem
            continue
        for x in range(1, 4000):
            cyc = cycle_of(x, c, args.bound)
            if cyc is None:
                continue
            key = (c, tuple(sorted(cyc)))
            if key in seen_cycles:
                continue
            seen_cycles.add(key)
            k, a, word, x0 = cell_of(cyc, c)
            if k == 0 or k == a:
                continue                          # degenerate all-even/all-odd
            delta = 2**a - 3**k
            if delta <= 1:
                continue                          # need Delta > 1
            if math.gcd(c, delta) != 1:
                continue                          # need PRIMITIVE c
            # verify the cycle equation exactly
            s = carry(word)
            assert x0 * delta == c * s, (c, cyc, x0, delta, s)
            # the corner-window analogue: is x0 at or above t0 = floor(3^K/Delta)?
            t0 = 3**k // delta
            witnesses.append(
                {
                    "c": c,
                    "K": k,
                    "A": a,
                    "Delta": delta,
                    "gcd_c_Delta": math.gcd(c, delta),
                    "least_element": x0,
                    "cycle": sorted(cyc),
                    "word": list(word),
                    "S_w": s,
                    "t0_floor_3K_over_Delta": t0,
                    "x0_at_or_above_t0": x0 >= t0,
                    "S_w_minus_m_K": s - (3**k - 2**k),
                }
            )

    witnesses.sort(key=lambda w: (w["Delta"], w["c"], w["least_element"]))
    print(f"search: odd c <= {args.max_c} with 3 nmid c; starts x < 4000; box {args.bound}")
    print(f"PRIMITIVE positive-Delta inhabited cells found: {len(witnesses)}")
    print()
    if witnesses:
        print("  c      K   A   Delta   gcd   x0      word                 x0>=t0")
        for w in witnesses[:40]:
            print(
                f"  {w['c']:<6} {w['K']:<3} {w['A']:<3} {w['Delta']:<7} "
                f"{w['gcd_c_Delta']:<5} {w['least_element']:<7} "
                f"{str(w['word']):<20} {w['x0_at_or_above_t0']}"
            )
        if len(witnesses) > 40:
            print(f"  ... and {len(witnesses) - 40} more")
        print()
        big = [w for w in witnesses if w["Delta"] > 1]
        in_window = [w for w in witnesses if w["x0_at_or_above_t0"]]
        print(f"  with Delta > 1                        : {len(big)}")
        print(f"  ALSO inside the corner-window analogue : {len(in_window)}")
        print(f"  distinct Delta values                  : "
              f"{sorted({w['Delta'] for w in witnesses})[:20]}")
        print(f"  largest Delta with a primitive witness : "
              f"{max(w['Delta'] for w in witnesses)}")

    verdict = (
        "PRIMITIVE_COUNTERMODEL_FOUND"
        if any(w["Delta"] > 1 and w["x0_at_or_above_t0"] for w in witnesses)
        else "NO_PRIMITIVE_COUNTERMODEL_IN_RANGE"
    )
    print()
    print(f"VERDICT: {verdict}")
    args.output.write_text(
        json.dumps(
            {
                "search": {
                    "max_c": args.max_c,
                    "start_bound": 4000,
                    "value_box": args.bound,
                    "c_odd_and_3_free": True,
                },
                "witness_count": len(witnesses),
                "witnesses": witnesses,
                "verdict": verdict,
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
