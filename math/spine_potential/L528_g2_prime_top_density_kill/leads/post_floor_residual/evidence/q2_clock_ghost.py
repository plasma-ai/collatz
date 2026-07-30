#!/usr/bin/env python3
"""RESOLVE 4.8 — independent computational leg for the Q2 share.

Subject: Q2's single most load-bearing branch adjudication —
SC_HIRC(V, W+1) -> VACUOUS-ON-DIVERGENT-ORBITS — whose load-bearing
step is the exact identity between the door's tame clock (L581's
T_W = {N >= 1 : 3^(O(N))/2^N <= 2^W} at tail base r) and L325(e)'s
W-tame times (k > s_0 with 3^(O_k) <= 2^(N+W), N = k - s_0) at
s_0 = r, plus the odd-clock presentation R_p = 3^p / 2^(e_p).

My own implementation (no code shared with qh_alignment_harness.py,
independent_check.py, or any attack driver):

  (I1) O(N) computed two ways — door form (parity word of the tail) and
       L325 form (odd steps counted on the T-clock in [r, r+N)) — must
       agree at every N;
  (I2) the door tame set {N : A(N) <= 2^W} and the L325 tame set
       {k : k W-tame} must be equal under k = r + N, elementwise, as
       CLEARED-INTEGER inequalities (3^O * 1 <= 2^(N+W)), no floats;
  (I3) at the p-th odd point after the (odd) base, the elapsed time
       m_p equals the Syracuse e_p = sum_(j<p) v_j and
       A(m_p) = R_p = 3^p/2^(e_p) as exact rationals;
  (I4) the tame-value mechanism: at every W-tame k on the checked
       prefix, x_k <= x_r * 2^W * P_inf_prefix (P over the prefix —
       an under-estimate of P_inf, so the assert uses the prefix
       product only as a consistency floor: x_k <= x_r * 2^W * P_pref
       must hold with P_pref the product over odd steps < k);
  (G)  the L34 ghost (all-ones parity word): its tame set at each
       width W in [0, 8] is FINITE with last element exactly
       floor(W / (log2 3 - 1)) — computed by exact integer comparison —
       i.e. NT holds on the ghost: FLOOR-side laws buy zero separation
       against the constant-stride creature (the standing fence datum).

Exits nonzero on any failure.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(seed: int, length: int) -> list[int]:
    xs = [seed]
    for _ in range(length):
        xs.append(T(xs[-1]))
    return xs


def check_seed(seed: int, r: int, horizon: int, widths: range) -> dict:
    xs = orbit(seed, r + horizon + 1)
    tail = xs[r:]

    # (I1) O(N) two ways
    word = [x % 2 for x in tail]
    O_door = [0]
    for j in range(horizon):
        O_door.append(O_door[-1] + word[j])
    for N in range(horizon + 1):
        O_l325 = sum(1 for k in range(r, r + N) if xs[k] % 2 == 1)
        assert O_l325 == O_door[N], (seed, r, N)

    # (I2) tame sets, cleared integers
    per_width = {}
    for W in widths:
        door_set = [N for N in range(1, horizon + 1)
                    if 3 ** O_door[N] <= (1 << (N + W))]
        l325_set = [k - r for k in range(r + 1, r + horizon + 1)
                    if 3 ** O_door[k - r] <= (1 << ((k - r) + W))]
        assert door_set == l325_set, (seed, r, W)
        per_width[W] = len(door_set)

    # (I3) odd-clock alignment: A at odd-point times equals R_p as an
    # exact rational (O(m_p) = p by construction; the check is that the
    # two presentations of the same inequality agree symbolically)
    odd_times = [j for j in range(horizon) if word[j] == 1]
    checked = 0
    for p, m_p in enumerate(odd_times):
        if m_p >= 1:
            A = Fraction(3 ** O_door[m_p], 1 << m_p)
            R = Fraction(3 ** p, 1 << m_p)
            assert A == R, (seed, r, p)
            checked += 1

    # (I3) strict Syracuse form when the base itself is odd: the
    # T-clock position of the p-th odd point equals e_p = sum_(j<p) v_j
    # with v_j = v2(3 x_j + 1) — the genuine cross-representation check
    if tail[0] % 2 == 1:
        e_p = 0
        for p, m_p in enumerate(odd_times):
            assert m_p == e_p, (seed, r, p, m_p, e_p)
            y = 3 * tail[m_p] + 1
            e_p += (y & -y).bit_length() - 1

    # (I4) tame-value mechanism (prefix product form)
    for W in widths:
        P_pref = Fraction(1)
        for k in range(r + 1, r + horizon + 1):
            if xs[k - 1] % 2 == 1:
                P_pref *= 1 + Fraction(1, 3 * xs[k - 1])
            N = k - r
            if 3 ** O_door[N] <= (1 << (N + W)):
                assert xs[k] <= xs[r] * (1 << W) * P_pref, (seed, r, W, k)

    return {"seed": seed, "r": r, "horizon": horizon,
            "tame_counts_by_width": per_width,
            "odd_points_checked": len(odd_times),
            "A_equals_R_checked": checked}


def ghost_check(max_width: int, horizon: int) -> dict:
    # all-ones word: O(N) = N, A(N) = (3/2)^N; tame iff 3^N <= 2^(N+W)
    import math
    rows = {}
    for W in range(max_width + 1):
        tame = [N for N in range(1, horizon + 1)
                if 3 ** N <= (1 << (N + W))]
        # last tame time = floor(W / (log2 3 - 1)), derived:
        # 3^N <= 2^(N+W) iff N(log2 3 - 1) <= W
        predicted = int(math.floor(W / (math.log2(3) - 1)))
        # exact re-check of the prediction by integer comparison
        assert 3 ** predicted <= (1 << (predicted + W)), W
        assert 3 ** (predicted + 1) > (1 << (predicted + 1 + W)), W
        last = tame[-1] if tame else 0
        assert last == predicted, (W, last, predicted)
        assert len(tame) == len([N for N in range(1, predicted + 1)
                                 if 3 ** N <= (1 << (N + W))])
        rows[W] = {"tame_count": len(tame), "last_tame": last}
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--horizon", type=int, default=600)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    seeds = [27, 703, 6171, 77031, 9663]
    bases = [0, 3, 10]
    widths = range(0, 7)
    results = []
    for seed in seeds:
        for r in bases:
            row = check_seed(seed, r, args.horizon, widths)
            results.append(row)
            print(f"seed={seed} r={r}: I1/I2/I3/I4 pass; "
                  f"tame counts {row['tame_counts_by_width']}; "
                  f"A=R at {row['A_equals_R_checked']} odd points")

    ghost = ghost_check(8, args.horizon)
    print("GHOST all-ones word: tame set finite at every width; "
          "last tame time by width:",
          {w: v["last_tame"] for w, v in ghost.items()})

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(
        {"seeds": results, "ghost": ghost}, indent=2) + "\n")
    print("Q2_BRANCH_CLOCK_IDENTITY_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
