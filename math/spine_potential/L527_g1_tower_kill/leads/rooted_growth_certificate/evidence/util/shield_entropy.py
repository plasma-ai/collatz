"""CONVERGE new work: exact count of the SHIELDED pre-history language.

The weld construction needs a seed whose orbit reaches, at some clock h >= its own
bitlength, a designed chain (1^D 0)^m.  Everything before that clock is the
pre-history, and the compliant-prefix requirement is that EVERY pd anchor there
have clearance > V -- equivalently (calculus) that every anchor there be
*harmless*: Q > min(5*delta, V).

The V=27 witness shows the mechanism: a single deep run (depth 39, gap 1 before
the root) injects N = 3*39 = 117 of clearance, which decays backward by 2 per
clock and keeps all 54 earlier clocks' anchors non-pd.  This script counts,
exactly, how many pre-history words a shielding run of depth Delta can carry:

    N(r, Delta, V, o) = #{ w in {0,1}^r : w_{r-1} = '0', every anchor of w
                            harmless at threshold V, given D3 = 3*Delta at
                            clock r, and w has exactly o odd letters }

log2 of the total is the SUPPLY in bits.  The construction's 2-adic DEMAND is the
number of bits of x_h that the designed chain plus its descent tail pin.  Supply
must beat demand for a witness to exist at all -- that is the criterion this
script measures.

Backward recursion used (the tracked calculus, read live):
    D3_j = max(3 d_j, D3_{j+1} - 2),  d_j = 0 at even clocks
    an anchor of depth delta with exit clearance Q is harmless iff
        Q > min(5*delta, V)
"""

import math
import sys
from collections import defaultdict


def count_words(r, Delta, V, cap=None):
    """Exact counts of harmless pre-history words, keyed by odd-letter count."""
    if cap is None:
        cap = 3 * Delta + 6
    # state: (d3_next, in_run) where in_run is None or (Q_run, delta)
    # process clocks j = r-1 .. 0, right to left
    states = {(min(3 * Delta, cap), None): {0: 1}}
    for j in range(r - 1, -1, -1):
        nxt = defaultdict(lambda: defaultdict(int))
        for (d3_next, in_run), byodd in states.items():
            for letter in ("0", "1"):
                if j == r - 1 and letter == "1":
                    continue                    # force a gap before the shield
                if letter == "0":
                    if in_run is not None:
                        Q_run, delta = in_run
                        if not (Q_run > min(5 * delta, V)):
                            continue            # anchor not harmless: prune
                    key = (max(0, d3_next - 2), None)
                    add = 0
                else:
                    if in_run is None:
                        delta, Q_run = 1, d3_next
                    else:
                        Q_run, delta0 = in_run
                        delta = delta0 + 1
                    d3_j = min(cap, max(3 * delta, d3_next - 2))
                    key = (d3_j, (Q_run, delta))
                    add = 1
                for o, cnt in byodd.items():
                    nxt[key][o + add] += cnt
        states = {k: dict(v) for k, v in nxt.items()}
    total = defaultdict(int)
    for (d3_next, in_run), byodd in states.items():
        if in_run is not None:
            Q_run, delta = in_run
            if not (Q_run > min(5 * delta, V)):
                continue                        # anchor at clock 0 must be harmless
        for o, cnt in byodd.items():
            total[o] += cnt
    return dict(total)


def report(Delta, V, rs):
    print(f"  Delta={Delta:3d} V={V:3d}   shielding clearance 3*Delta={3 * Delta}")
    best = None
    for r in rs:
        tot = count_words(r, Delta, V)
        if not tot:
            print(f"    r={r:3d}: NO harmless word")
            continue
        n = sum(tot.values())
        omax = max(tot)
        supply = math.log2(n)
        # a = Delta + o  (the shielding run's own odd steps plus the word's)
        print(f"    r={r:3d}: words={n:<22d} log2={supply:8.3f}"
              f"  max odd letters o={omax:3d}  a=Delta+o={Delta + omax:3d}"
              f"  supply/clock={supply / r:.3f}")
        if best is None or supply > best[1]:
            best = (r, supply, omax)
    return best


def main():
    V = 27
    D = 10                      # designed depth for V=27: 3D-2 = 28 > 27
    m = 3
    print("=== supply: harmless pre-history words behind a shielding run ===")
    print(f"(threshold V={V}, designed depth D={D}, m={m})")
    for Delta in (10, 20, 30, 39, 50):
        report(Delta, V, [10, 20, 30, 40, 54, 60, 80])
        print()

    print("=== demand: 2-adic bits of x_h the construction pins ===")
    W = m * (D + 1)
    for L in (0, 10, 20, 36, 50):
        print(f"  designed chain W={W} + descent tail L={L}  ->  demand={W + L} bits")
    print()
    print("=== the V=27 witness's own numbers, for calibration ===")
    print("  Delta=39, r=54, V=27: ", end="")
    tot = count_words(54, 39, 27)
    n = sum(tot.values())
    print(f"words={n} log2={math.log2(n):.3f} supply/clock={math.log2(n) / 54:.3f}")
    print(f"  demand for W=33, L=0: 33 bits   -> supply beats demand: "
          f"{math.log2(n) >= 33}")
    print(f"  odd-letter counts present: min={min(tot)} max={max(tot)};"
          f" witness pre-history has 26 odd letters, count at o=26: "
          f"{tot.get(26, 0)}")


if __name__ == "__main__":
    main()
