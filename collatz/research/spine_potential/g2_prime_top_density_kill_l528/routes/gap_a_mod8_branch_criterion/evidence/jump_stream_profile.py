#!/usr/bin/env python3
"""Jump-stream profiles for named B=1 event words.

The frontier quantity GAP A needs is "how often does c_n vanish on a given
word".  Nobody has measured it.  This driver reads the exact stream c_0, c_1, …
off the verified carrier for named words and reports the zero pattern:
count, density, longest run of consecutive zeros, and the indices.

Named words measured (each stated so the reader can see its standing):

  * `all_h1`  h_i = 1 forever.  PERIODIC, hence already killed by Theorem B:
    it has NO positive realizer, so its jump stream MUST have infinitely many
    nonzero terms.  That makes it a consistency control, not residual ground.
  * `all_h2`, `all_h3`  same, at h = 2 and h = 3.
  * `champernowne`  the {2,3} binary-Champernowne creature of the filed
    creature test: aperiodic, mean h = 5/2, positive drift (3^12 > 2^19).
    This IS in the residual band, and it is the wall's own creature.
  * `alt_12`, `alt_13`, `alt_23`  simple aperiodic-adjacent controls.

The measurement is computational evidence over a stated finite depth.  It
proves nothing about tails; C4 cylinder fullness means no finite prefix
excludes anything.  Its use is to price the frontier honestly.

Tooth: `--mutate` forces c_n := 0 whenever v2(xi_n) == 2 (mod 3) alone (i.e.
drops the a == 5 (mod 8) half of (NJ-UNIQUE)); the zero counts must change.
"""

from __future__ import annotations

import json
import sys


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def tau_of(h: int) -> tuple[int, int]:
    q = 3 * h + 2
    return q, (pow(9, -1, 1 << q) * (5 * (1 << (3 * h - 1)) - 8)) % (1 << q)


def champernowne(n: int) -> list[int]:
    bits: list[int] = []
    width = 1
    while len(bits) < n:
        for value in range(1 << width):
            bits.extend((value >> s) & 1 for s in range(width - 1, -1, -1))
        width += 1
    return [2 + b for b in bits[:n]]


def stream(word, mutate: bool = False):
    """Exact coefficient stream and the state trace."""
    m, K, P, xi = 107, 7, 1, 8
    cs, zeros = [], []
    for n, h in enumerate(word):
        q, tau = tau_of(h)
        kappa = (xi - 8) // 9
        c = (pow(P, -1, 1 << q) * (tau - kappa)) % (1 << q)
        if mutate and v2(xi) % 3 == 2:
            c = 0
        xi_corr = xi + 9 * P * c
        num = pow(3, 2 * h + 1) * xi_corr + (1 << (3 * h - 1))
        if num % (1 << q):
            return cs, zeros, m, K, f"division failed at n={n}"
        xi = num >> q
        if c == 0:
            zeros.append(n)
        cs.append(c)
        m, K, P = m + (c << K), K + q, pow(3, 2 * h + 1) * P
    return cs, zeros, m, K, None


def longest_run(zeros):
    best = run = 0
    prev = -2
    for z in zeros:
        run = run + 1 if z == prev + 1 else 1
        best = max(best, run)
        prev = z
    return best


def main() -> int:
    mutate = "--mutate" in sys.argv
    depth = 120
    words = {
        "all_h1": [1] * depth,
        "all_h2": [2] * depth,
        "all_h3": [3] * depth,
        "alt_12": [1 + (i % 2) for i in range(depth)],
        "alt_13": [1 + 2 * (i % 2) for i in range(depth)],
        "alt_23": [2 + (i % 2) for i in range(depth)],
        "champernowne": champernowne(depth),
    }
    report, ok = {}, True
    for name, word in words.items():
        cs, zeros, m, K, err = stream(word, mutate)
        report[name] = {
            "depth": len(cs),
            "zero_count": len(zeros),
            "zero_density": round(len(zeros) / max(1, len(cs)), 4),
            "longest_zero_run": longest_run(zeros),
            "zero_indices": zeros[:40],
            "minimum_bits": m.bit_length(),
            "pin_exponent": K,
            "error": err,
        }
        if err:
            ok = False
    # Heuristic (labelled as such): c_n is a residue in [0, 2^{q_n}), so
    # P(c_n = 0) ~ 2^{-q_n} = 2^{-(3h_n+2)} -- the chance of a FREE continuation
    # is exactly 2^{-(bit cost of the event)}.  This is the pay-as-you-go
    # balance at the minimum's clock, and it is why no counting argument can
    # gain: the gain is exactly the price.
    for name, word in words.items():
        report[name]["heuristic_expected_zeros"] = round(
            sum(2.0 ** -(3 * h + 2) for h in word), 3)
    print(json.dumps(report, indent=2, sort_keys=True))
    print()
    if not ok:
        if mutate:
            errs = [f"{k}: {v['error']}" for k, v in report.items()
                    if isinstance(v, dict) and v.get("error")]
            print(f"MUTATION RED [drop_a5_half]: {errs[0]}")
            return 1
        print("JUMP STREAM PROFILE FAILED")
        return 1
    line = "; ".join(
        f"{k}: {report[k]['zero_count']}/{report[k]['depth']} zeros, "
        f"longest run {report[k]['longest_zero_run']}"
        for k in words
    )
    if mutate:
        print(f"MUTATION SURVIVED [drop_a5_half]: {line}")
        return 0
    print(f"JUMP STREAM PROFILE PASS (depth {depth}): {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
