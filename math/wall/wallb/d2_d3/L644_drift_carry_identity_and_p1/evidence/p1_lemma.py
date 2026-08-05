#!/usr/bin/env python3
"""Runnable check for L644 Lemma P1/C1 and the identity (I).

P1 (proved on the claim page): with

    eta_j = sum_{k<j} (1 - 2^(-e_(k+1))) * 2^(A_j - A_(k+1)) / 3^(j-k)   (I)

every term is >= (1/2) * 2^(A_j-A_(k+1))/3^(j-k) > 0 as soon as
e_(k+1) >= 1.  Hence if e_k >= 1 for all 1 <= k <= j then
eta_j >= zeta_j / 2 > 0, so the event margin m_j is NEGATIVE.  A
positive-margin (P+) first mismatch therefore forces min_k e_k <= 0 for
some 1 <= k <= j, i.e. the companion's 2l-bit lead must be spent.

Corollary C1: e_j <= 0 forces S_j >= S'_j + 2l >= 2l, so every P+ event at
bump level l has S_j >= 2l -- for l = 1 that is S_j >= 2.

The driver asserts, on the full plus-sign head domain:
  * the identity (I) at every first mismatch (exact Fraction arithmetic);
  * eta_j >= zeta_j/2 at every event whose e-trace stays >= 1;
  * min_k e_k <= 0 at every positive-margin event (P1);
  * S_j >= 2l at every positive-margin event (C1);
and reports the in-window corridor statistic j/bitlen(h) for the corridor
bounds (K).
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction

from independent_l1 import gap, margin, up


def trace(head: int, ell: int) -> dict | None:
    """Walk to the first mismatch, keeping the full e-trace and the (I) sum."""
    b = head.bit_length()
    x, y = head, head << (2 * ell)
    j, S, D, c, cc = 0, 0, 0, 0, 0
    e_trace: list[int] = [2 * ell]
    Aseq = [0]                      # A_k for k = 0..j
    while j <= 3 * b:
        if x < 2 or y < 2:
            return None
        mx, my = margin(x), margin(y)
        if (mx <= 0) != (my <= 0):
            beta = x.bit_length()
            A = j + S
            e = y.bit_length() - beta
            assert e == e_trace[-1], (head, ell, j, e, e_trace[-1])
            eta = (Fraction(y, 1 << e) if e >= 0 else Fraction(y << -e)) - x
            zeta = Fraction(c, 3**j)
            # (I): eta_j = sum_{k<j} (1 - 2^-e_(k+1)) 2^(A_j - A_(k+1)) / 3^(j-k)
            n1 = sum(
                (1 - Fraction(1, 1 << e_trace[k + 1]) if e_trace[k + 1] >= 0
                 else 1 - Fraction(1 << -e_trace[k + 1]))
                * Fraction(1 << (A - Aseq[k + 1]), 3 ** (j - k))
                for k in range(j)
            )
            assert n1 == eta, (head, ell, j, n1, eta)
            emin = min(e_trace[1:]) if j >= 1 else e_trace[0]
            if emin >= 1:
                assert eta >= zeta / 2, (head, ell, j, eta, zeta)
            if mx > 0:                                  # P1 and C1
                assert emin <= 0, ("P1 FAILS", head, ell, j, e_trace)
                assert S >= 2 * ell, ("C1 FAILS", head, ell, j, S)
            return {"head": head, "ell": ell, "epoch": j, "A": A, "beta": beta,
                    "offset": A - beta + 2, "margin": mx, "S": S, "D": D,
                    "b": b, "e": e, "emin": emin, "eta": str(eta),
                    "zeta": str(zeta), "in_l1_window": A <= beta}
        D += int(mx <= 0)
        a, x = up(x, 1)
        at, y = up(y, 1)
        c = (1 << (a + 1)) * c + 3**j
        cc = (1 << (at + 1)) * cc + 3**j
        S += a
        j += 1
        e_trace.append(y.bit_length() - x.bit_length())
        Aseq.append(j + S)
    return None


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--bits", type=int, default=15)
    p.add_argument("--output", default="output/p1_lemma.json")
    args = p.parse_args()

    rows = []
    for h in range(2, 1 << args.bits):
        if h % 3 == 0:
            continue
        for ell in (1, 2):
            r = trace(h, ell)
            if r is not None:
                rows.append(r)
    pos = [r for r in rows if r["margin"] > 0]
    stable = [r for r in rows if r["emin"] >= 1]
    # corridor statistic: what j/b does the offset floor actually sit at?
    ratios = sorted((r["epoch"] / r["b"], r["head"], r["offset"]) for r in rows)
    print(f"P1 / (I) CHECK bits={args.bits}: {len(rows)} first mismatches "
          f"(plus sign, l in 1,2)")
    print(f"  (I) identity asserted at every one of them: PASS")
    print(f"  events with e_k >= 1 throughout: {len(stable)}; "
          f"eta >= zeta/2 asserted on all: PASS; all have margin < 0: "
          f"{all(r['margin'] < 0 for r in stable)}")
    print(f"  positive-margin events: {len(pos)}; P1 (min e <= 0) asserted: "
          f"PASS; C1 (S >= 2l) asserted: PASS")
    if pos:
        print("  positive-margin rows:",
              [(r["head"], r["ell"], r["epoch"], r["offset"], r["margin"],
                r["emin"], r["S"]) for r in pos[:8]])
    print(f"  epoch/bitlen(head) over all events: min={ratios[0][0]:.4f} "
          f"max={ratios[-1][0]:.4f}")
    print(f"  1/log2(3) = 0.6309...; corridor (K) confines an in-window event "
          f"to (b+d-2)/2 <= j < (b+2)/log2(3) - 1, i.e. j/b in [~0.5, 0.631)")
    print(f"  events with j/b in [0.58, 0.64]: "
          f"{sum(1 for r in ratios if 0.58 <= r[0] <= 0.64)}; "
          f"their offsets: "
          f"{sorted({r[2] for r in ratios if 0.58 <= r[0] <= 0.64})}")
    with open(args.output, "w") as fh:
        json.dump({"bits": args.bits, "rows": rows}, fh, indent=1)
    print("  output=", args.output, sep="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
