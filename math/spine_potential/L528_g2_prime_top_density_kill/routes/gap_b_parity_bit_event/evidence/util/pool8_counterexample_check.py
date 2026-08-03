#!/usr/bin/env python3
"""Exact verification of pool8's successor-capital counterexample pair."""

from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path


def v2(n: int) -> int:
    n = abs(n)
    assert n
    return (n & -n).bit_length() - 1


def band_b(depths: list[int], N: int) -> int:
    H = C = 0
    for i in range(N):
        C = 3 ** depths[i] * C + (1 << H)
        H += 1 + depths[i + 1]
    P = 3 ** sum(depths[:N])
    return C * pow(1 << H, -1, P) % P if P > 1 else 0


def row(word: list[int], N: int) -> dict[str, object]:
    b = band_b(word, N)
    bp = band_b(word, N + 1)
    phi, psi = v2(b + 1), v2(b - 1)
    phip, psip = v2(bp + 1), v2(bp - 1)
    key = (word[N], sum(word[: N + 1]) % 2, phi, psi, word[N + 1])
    return {"word": word, "N": N, "D": sum(word[:N]), "b": b, "b_prime": bp,
            "key": list(key), "phi_prime": phip, "psi_prime": psip,
            "successor_capital": max(phip, psip)}


def run() -> dict[str, object]:
    a = row([1, 2, 1, 1], 2)
    b = row([1, 2, 2, 2, 1, 1], 4)
    expected_key = [1, 0, 1, 3, 1]
    assert a["b"] == 25 and a["b_prime"] == 19
    assert b["b"] == 2185 and b["b_prime"] == 1639
    assert a["key"] == b["key"] == expected_key
    assert a["successor_capital"] == 2
    assert b["successor_capital"] == 3
    # The funded twin rail is nevertheless exact in both rows.
    assert a["psi_prime"] == b["psi_prime"] == expected_key[3] - 2 == 1

    # Finite corroboration that the surviving funded-rail clauses are the
    # correct repair.  Only rows whose prescribed child remains odd enter.
    twin_rides = plus_rides = 0
    for length in range(3, 11):
        for tup in product((1, 2), repeat=length):
            w = list(tup)
            for N in range(1, length - 1):
                cur = band_b(w, N)
                nxt = band_b(w, N + 1)
                if cur % 2 == 0 or nxt % 2 == 0 or cur == 1 or nxt == 1:
                    continue
                phi, psi = v2(cur + 1), v2(cur - 1)
                if w[N] == 1 and w[N + 1] == 1 and psi >= 3:
                    assert v2(nxt - 1) == psi - 2
                    twin_rides += 1
                if w[N] == 2 and w[N + 1] == 2 and phi >= 4:
                    assert v2(nxt + 1) == phi - 3
                    plus_rides += 1
    assert twin_rides and plus_rides
    return {"status": "PASS", "counterexample_pair": [a, b],
            "same_key_different_successor_capital": True,
            "funded_rail_scope_survives": {"twin_rides": twin_rides,
                                             "plus_rides": plus_rides}}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("pool8_counterexample_output.json"))
    ap.add_argument("--run-stamp", default="unstamped")
    args = ap.parse_args()
    report = run()
    report["run_stamp"] = args.run_stamp
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"[{args.run_stamp}] POOL8 COUNTEREXAMPLE PASS: "
          "same key, successor capitals 2 and 3; "
          f"rides={report['funded_rail_scope_survives']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
