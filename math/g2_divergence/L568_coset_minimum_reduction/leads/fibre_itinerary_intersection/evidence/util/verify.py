#!/usr/bin/env python3
"""Independent verifier for the identity-chain certificate.  Recomputes
every V-count by a THIRD implementation -- the integer halving recurrence
s_{t+1} = (s_t + q*x_t)/2, x_t = s_t mod 2, s_0 = rho, reading the digit
x_f at each forced position (no modular inversion, no modular powers) --
and checks: (1) recurrence counts equal both certificate implementations
and the recorded exact table, (2) each 46075 V_2 witness satisfies the
parity conditions, the forced-bit membership of a = -rho*q^{-1} mod 2^{2S},
and the round trip u*a mod 2^{2S} = rho, (3) the intersection counts equal
V_2 and the genesis residues agree row-wise, (4) the direct A_2 count at
46075 agrees.  Exits nonzero on any mismatch."""

from __future__ import annotations

import json
import sys

# The recorded exact table (pattern, M, r, V_1, V_2).
RECORDED = {
    7153: (52, 0),
    46075: (719, 10),
    84095: (327, 1),
    588665: (2301, 16),
}


def recurrence_counts(q: int, f1: list[int], f2: list[int]) -> tuple[int, int]:
    fmax = max(f2)
    set1, set2 = set(f1), set(f2)
    v1 = v2 = 0
    for rho in range(1, q):
        s = rho
        ok1 = ok2 = True
        for t in range(fmax + 1):
            x = s & 1
            if x:
                if t in set1:
                    ok1 = False
                if t in set2:
                    ok2 = False
                    break
            s = (s + q * x) >> 1
        if ok1:
            v1 += 1
        if ok2:
            v2 += 1
    return v1, v2


def check(label: str, cond: bool) -> None:
    print(f"{'PASS' if cond else 'FAIL'}  {label}")
    if not cond:
        raise SystemExit(1)


def main() -> int:
    cert = json.loads(open(sys.argv[1]).read())
    for row in cert["rows"]:
        q, f1, f2 = row["q"], row["F1"], row["F2"]
        v1_rec, v2_rec = recurrence_counts(q, f1, f2)
        v1_exp, v2_exp = RECORDED[q]
        check(f"q={q} recurrence V1={v1_rec} == recorded {v1_exp}",
              v1_rec == v1_exp)
        check(f"q={q} recurrence V2={v2_rec} == recorded {v2_exp}",
              v2_rec == v2_exp)
        check(f"q={q} itinerary == recurrence == forced-bit (V1)",
              row["V1_itinerary"] == v1_rec == row["V1_forced_bit"])
        check(f"q={q} itinerary == recurrence == forced-bit (V2)",
              row["V2_itinerary"] == v2_rec == row["V2_forced_bit"])
        check(f"q={q} |W meet 2^S W| == V2", row["int_2S"] == v2_rec)
        check(f"q={q} |W meet 3^D W| == V2", row["int_3D"] == v2_rec)
        check(f"q={q} genesis 2^S == 3^Delta (mod M)",
              row["genesis_equal_mod_M"]
              and row["genesis_2S"] == pow(2, row["S"], q)
              and row["genesis_3D"] == pow(3, row["delta"], q)
              and (row["genesis_2S"] - row["genesis_3D"]) % row["M"] == 0)
        if "V2_direct_A2" in row:
            check(f"q={q} direct A_2 enumeration == V2",
                  row["V2_direct_A2"] == v2_rec)
            s = row["S"]
            n = 1 << (2 * s)
            u = (-q) % n
            uinv = pow(u, -1, n)
            members = row["V2_members"]
            check(f"q={q} witness count == V2", len(members) == v2_rec)
            for rho in members:
                a = (uinv * rho) % n
                check(f"q={q} witness rho={rho}: forced bits zero and "
                      f"round trip",
                      all(not (a >> f) & 1 for f in f2)
                      and (u * a) % n == rho and 0 < rho < q)
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
