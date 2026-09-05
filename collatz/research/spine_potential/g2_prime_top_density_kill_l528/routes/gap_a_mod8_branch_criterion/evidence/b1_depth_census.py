#!/usr/bin/env python3
"""Exhaustive B=1 event-chain depth census by complete anchor scan.

The quantity measured is the one GAP A's rate question needs and the corpus
does not yet carry at the event clock.

Setup.  A finite B=1 event word of length n pins one class modulo 2^{K_n},
K_n = 7 + sum(3h_i+2) >= 5n+7, and its cylinder MINIMUM is
m_n = 107 + sum_j c_j 2^{K_j} < 2^{K_n}  ((DIGIT)/(MIN-FLOOR), verified in
event_clock_readout.py).  The cheapest word of length n is all-h=1 with
K_n = 5n+7, so anchors below 2^B always reach depth at least floor((B-7)/5):

    baseline(B) := floor((B-7)/5).

An anchor reaches DEEPER than the baseline only when its word's late
coefficients c_j vanish -- exactly the jump-free runs GAP A must exclude in
the tail.  So

    excess(B) := L(B) - baseline(B),   L(B) := max chain length below 2^B

measures, exhaustively and pointwise, how much late jump-freeness the B=1
face actually buys.  This is computational evidence about a finite range; it
is NOT a theorem about tails, and C4 cylinder fullness means no value of
excess(B) closes anything.

Mutation teeth: `off_face` (drop the a==5 mod 8 demand -> the census must
change), `no_exactness` (accept v2(t) >= 3 instead of == 3h -> must change).
"""

from __future__ import annotations

import json
import sys
from collections import Counter


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def chain_length(X: int, mutation: str | None = None) -> int:
    """Number of consecutive B=1 reset events the literal chain sustains."""
    n = 0
    while True:
        if (X + 5) & 15:                       # v2(X+5) must be exactly 4
            return n
        w = (X + 5) >> 4
        if w & 1 == 0 or (3 * w - 1) & 7 != 4:  # v2(3w-1) == 2  <->  r == 1
            return n
        t = 1 + 3 * ((3 * w - 1) >> 2)
        e = v2(t)
        if mutation == "no_exactness":
            if e < 3:
                return n
            h = e // 3
        else:
            if e % 3 or e == 0:
                return n
            h = e // 3
        a = t >> (3 * h)
        if mutation != "off_face" and a & 7 != 5:
            return n
        X = 16 * pow(3, 2 * h - 1) * a - 5
        n += 1


def census(bits: int, mutation: str | None = None):
    best, arg, hist = 0, 0, Counter()
    for X in range(107, 1 << bits, 128):
        n = chain_length(X, mutation)
        hist[n] += 1
        if n > best:
            best, arg = n, X
    return best, arg, hist


def main() -> int:
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 28
    mutation = sys.argv[2] if len(sys.argv) > 2 else None
    best, arg, hist = census(bits, mutation)
    baseline = (bits - 7) // 5
    report = {
        "bits": bits,
        "anchors_scanned": len(range(107, 1 << bits, 128)),
        "max_chain_length": best,
        "argmax_anchor": arg,
        "baseline_floor_B_minus_7_over_5": baseline,
        "excess": best - baseline,
        "length_histogram": {str(k): hist[k] for k in sorted(hist)},
        "mutation": mutation,
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    print()
    print(f"B1 DEPTH CENSUS: bits={bits} anchors={report['anchors_scanned']} "
          f"L={best} at X={arg}; baseline={baseline}; excess={best - baseline}"
          + (f"  [mutation {mutation}]" if mutation else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
