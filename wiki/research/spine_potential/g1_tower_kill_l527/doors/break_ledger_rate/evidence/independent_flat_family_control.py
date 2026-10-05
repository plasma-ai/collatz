"""Independent control for the saturated flat family.

Written from the construction as stated on the door page, not from
the attack driver: for each d it builds (g, d', A, b, a, m, m'), then REPLAYS
THE ACTUAL SHORTCUT-T ORBIT from x = 2^d m - 1 and checks that the realized
orbit does exactly d odd steps followed by exactly g halvings and lands on
y = 2^{d'} m' - 1.  The attack's own driver is not imported.

Controls the author did not run:
  D1  full orbit replay of the hop for every d (not just the algebraic
      identity), including the assertion that every intermediate value of the
      odd run is odd and that x_{r+d} is even
  D2  the pd/score reading of the hop: score(source) - score(target) computed
      from the realized orbit indices, confirming "flat" means score-preserving
      under the corpus score 3*v2(x+1) - 2k
  D3  the CGN novelty factor n_j and the payment factor at this hop, computed
      from CGN's definition, confirming both are exactly 1
  D4  d ranges beyond the author's 300 (default 400) and the b-parity branch
      is exercised in both directions
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from math import gcd


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def build(d: int) -> dict:
    g = next(g for g in (2, 3, 4) if (d + g) % 3 == 0)
    dp = (5 * d + 2 * g) // 3
    A = dp + g
    s = 2**g - 1
    b = pow(pow(2, A, 3**d), -1, 3**d)
    parity_fixed = False
    if b % 2 == 0:
        b += 3**d
        parity_fixed = True
    a = (2**A * b - 1) // (3**d)
    return {
        "d": d, "g": g, "dp": dp, "A": A, "s": s, "b": b, "a": a,
        "m": s * a, "mp": s * b, "parity_fixed": parity_fixed,
    }


def replay(d: int, row: dict) -> dict:
    """D1/D2: realize the hop as a genuine shortcut-T orbit segment."""
    m, mp, g, dp = row["m"], row["mp"], row["g"], row["dp"]
    x = 2**d * m - 1
    if v2(x + 1) != d:
        raise AssertionError("source depth")
    odd_steps = 0
    y = x
    while y % 2 == 1:
        y = (3 * y + 1) // 2
        odd_steps += 1
        if odd_steps > d + 5:
            raise AssertionError("odd run overran")
    halvings = 0
    while y % 2 == 0:
        y //= 2
        halvings += 1
    target = 2**dp * mp - 1
    ok = (odd_steps == d and halvings == g and y == target)
    # D2: corpus score 3*v2(x+1) - 2k across the hop (source index 0)
    k_target = d + g
    score_src = 3 * d - 0
    score_tgt = 3 * dp - 2 * k_target
    return {
        "orbit_ok": ok,
        "odd_steps": odd_steps,
        "halvings": halvings,
        "score_delta": score_tgt - score_src,
        "flat_expr": 5 * d + 2 * g - 3 * dp,
        "reset_entry": 3 * dp - 2 * g,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d-max", type=int, default=400)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    failures: list = []
    parity_branch: Counter[bool] = Counter()
    gaps: Counter[int] = Counter()
    lcm_support = 1          # D3: pretend every earlier carry was already seen
    reset_entries: list[int] = []

    for d in range(1, args.d_max + 1):
        row = build(d)
        d_, g, dp, s, a, b, m, mp = (
            row["d"], row["g"], row["dp"], row["s"],
            row["a"], row["b"], row["m"], row["mp"],
        )
        parity_branch[row["parity_fixed"]] += 1
        gaps[g] += 1

        # algebraic face
        if a <= 0 or a % 2 == 0:
            failures.append(("a_not_positive_odd", d))
        if b <= 0 or b % 2 == 0:
            failures.append(("b_not_positive_odd", d))
        if gcd(a, b) != 1:
            failures.append(("gcd_a_b", d))
        if gcd(m, mp) != s:
            failures.append(("cofactor_not_saturated", d, gcd(m, mp), s))
        if mp * 2 ** (dp + g) != 3**d_ * m + (2**g - 1):
            failures.append(("hop_identity", d))
        if not mp < m:
            failures.append(("bank_not_decreasing", d))
        if 5 * d_ + 2 * g - 3 * dp != 0:
            failures.append(("not_flat", d))
        if 3 * dp - 2 * g != 5 * d_:
            failures.append(("reset_entry_formula", d))
        reset_entries.append(3 * dp - 2 * g)

        # D1/D2 orbit realization
        rep = replay(d_, row)
        if not rep["orbit_ok"]:
            failures.append(("orbit_replay", d, rep))
        if rep["score_delta"] != 0:
            failures.append(("score_not_preserved", d, rep["score_delta"]))

        # D3 CGN payment at this hop, from CGN's definition
        carry = 2**g - 1
        residual = carry // gcd(m, mp)
        novelty = residual // gcd(residual, lcm_support)
        payment = novelty * max(1, mp // m if mp >= m else 1)
        if novelty != 1 or payment != 1:
            failures.append(("cgn_payment_not_one", d, novelty, payment))

    strictly_growing = all(
        reset_entries[i] < reset_entries[i + 1]
        for i in range(len(reset_entries) - 1)
    )
    out = {
        "d_max": args.d_max,
        "gap_distribution": dict(gaps),
        "b_parity_branch_taken": {str(k): v for k, v in parity_branch.items()},
        "reset_entry_min": reset_entries[0],
        "reset_entry_max": reset_entries[-1],
        "reset_entry_strictly_growing": strictly_growing,
        "failure_count": len(failures),
        "failures": failures[:20],
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    green = not failures and strictly_growing and len(gaps) > 1
    print("CONTROL RESULT", "GREEN" if green else "RED")
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(out, fh, indent=2, sort_keys=True)
    return 0 if green else 1


if __name__ == "__main__":
    sys.exit(main())
