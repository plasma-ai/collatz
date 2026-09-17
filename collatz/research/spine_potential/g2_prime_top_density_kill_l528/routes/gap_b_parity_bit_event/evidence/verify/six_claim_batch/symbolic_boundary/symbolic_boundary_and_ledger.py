#!/usr/bin/env python3
"""Exact independent audit of (T1)+(T3), including a direct refutation.

The capital table is computed as a finite symbolic quotient table modulo
2^(e+1), rather than by the frozen programs' large forward sweep.  Fixed-origin
representatives use the closed deposit sum.  All arithmetic is exact integers.

Rerun from the worktree root:
  python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/symbolic_boundary/symbolic_boundary_and_ledger.py --max-blocks 12
"""

from __future__ import annotations

import argparse
from itertools import product


def v2(n: int) -> int:
    assert n != 0
    a = abs(n)
    return (a & -a).bit_length() - 1


def closed_band(depths: tuple[int, ...], n: int) -> tuple[int, int]:
    D = sum(depths[:n])
    h = [0]
    for r in range(1, n + 1):
        h.append(sum(1 + depths[i] for i in range(1, r + 1)))
    C = sum(3 ** sum(depths[r + 1 : n]) * (1 << h[r]) for r in range(n))
    P = 3**D
    return D, (C * pow(1 << h[n], -1, P)) % P


def child(d: int, D: int, b: int, d_next: int) -> tuple[int, int]:
    e = 1 + d_next
    P = 3 ** (D + d)
    A = 3**d * b + 1
    # Search the tiny correction alphabet rather than using the author's
    # inverse formula.
    js = [j for j in range(1 << e) if (A + j * P) % (1 << e) == 0]
    assert len(js) == 1
    j = js[0]
    return (A + j * P) // (1 << e), j


def symbolic_boundary() -> tuple[int, int, int]:
    child1: dict[tuple[int, int, int, int], set[int]] = {}
    child2: dict[tuple[int, int, int, int], set[int]] = {}
    cells = 0
    # P=3^M mod 16 is represented by M mod 4; b uses a complete mod-256
    # rail table, with valuations >=8 kept as one symbolic high-capital cell.
    for m4 in range(4):
        P = pow(3, m4, 16)
        for d in (1, 2):
            mpar = m4 & 1
            for b in range(1, 256, 2):
                ph = min(v2(b + 1), 8)
                ps = 8 if b == 1 else min(v2(b - 1), 8)
                key = (d, mpar, ph, ps)
                A = 3**d * b + 1
                for dnext, table in ((1, child1), (2, child2)):
                    e = 1 + dnext
                    mod = 1 << (e + 1)
                    pp = P % mod
                    aa = A % mod
                    js = [j for j in range(1 << e) if (aa + j * pp) % (1 << e) == 0]
                    assert len(js) == 1
                    table.setdefault(key, set()).add(((aa + js[0] * pp) >> e) & 1)
                cells += 1
    assert all(len(s) == 1 for s in child1.values())
    undecided = [k for k, s in child2.items() if len(s) > 1]
    assert undecided and {max(k[2], k[3]) for k in undecided} == {2}
    assert all(len(s) == 1 for k, s in child2.items() if max(k[2], k[3]) >= 3)
    return cells, len(child1), len(undecided)


def check_t1(depths: tuple[int, ...]) -> bool:
    states = []
    for n in range(1, len(depths)):
        D, b = closed_band(depths, n)
        states.append((D, b, depths[n]))
    if len(states) < 2 or any(not (b & 1) or b == 1 for _, b, _ in states):
        return False
    phi = [v2(b + 1) for _, b, _ in states]
    R = X = K = L = 0
    for i in range(len(states) - 1):
        D, b, d = states[i]
        dn = states[i + 1][2]
        bp, j = child(d, D, b, dn)
        assert bp == states[i + 1][1]
        if (d, dn, j) == (2, 2, 0):
            assert phi[i + 1] == phi[i] - 3
            R += 1
        else:
            X += d == 2 == dn
            K += max(phi[i + 1] - phi[i], 0)
            L += max(phi[i] - phi[i + 1], 0)
    n = len(states) - 1
    ds = [s[2] for s in states]
    T = sum(d == 2 for d in ds[:-1])
    A = sum(ds[i] == 2 == ds[i + 1] for i in range(n))
    N11 = sum(ds[i] == 1 == ds[i + 1] for i in range(n))
    delta = (ds[-1] == 2) - (ds[0] == 2)
    W = K + 3 * X
    assert 3 * R == phi[0] - phi[-1] + K - L
    assert A == 2 * T - n + N11 + delta
    assert A == R + X
    assert W == 3 * A - phi[0] + phi[-1] + L
    assert W >= 3 * (2 * T - n - 1) - phi[0] + 1
    return R > 0


def successor_counterexample() -> tuple[dict, dict]:
    # Both prefixes are fixed-origin gap-one words inside the displayed
    # d=1, psi>=3 twin-ride clause.  They have identical filed key
    # (d, M mod 2, phi, psi)=(1,0,1,3), take an odd depth-1 child, yet the full
    # successor capital is different (the funded psi rail is 1 in both).
    out = []
    for depths, n in (((1, 2, 1, 1), 2), ((1, 2, 2, 2, 1, 1), 4)):
        D, b = closed_band(depths, n)
        assert depths[n] == 1 and depths[n + 1] == 1
        bp, j = child(1, D, b, 1)
        row = {
            "depths": depths,
            "D": D,
            "M_parity": (D + 1) & 1,
            "b": b,
            "phi": v2(b + 1),
            "psi": v2(b - 1),
            "j": j,
            "child": bp,
            "child_phi": v2(bp + 1),
            "child_psi": v2(bp - 1),
            "successor_capital": max(v2(bp + 1), v2(bp - 1)),
        }
        assert bp & 1
        out.append(row)
    a, b = out
    assert (a["M_parity"], a["phi"], a["psi"]) == (0, 1, 3)
    assert (b["M_parity"], b["phi"], b["psi"]) == (0, 1, 3)
    assert a["child_psi"] == b["child_psi"] == 1
    assert a["successor_capital"] != b["successor_capital"]
    return a, b


def charge_two_witness(depths: tuple[int, ...]) -> dict:
    states = [(closed_band(depths, n)[0], closed_band(depths, n)[1], depths[n])
              for n in range(1, len(depths))]
    for i in range(len(states) - 1):
        D, b, d = states[i]
        bp, j = child(d, D, b, states[i + 1][2])
        if (d, states[i + 1][2], j) == (2, 2, 0):
            actual = v2(b + 1) - v2(bp + 1)
            assert actual == 3 and actual != 2
            return {"depths": depths, "index": i, "b": b, "child": bp,
                    "actual_ride_drop": actual, "mutant_drop": 2}
    raise AssertionError("chosen ride word contains no ride")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-blocks", type=int, default=12)
    args = ap.parse_args()
    assert 5 <= args.max_blocks <= 16

    cells, keys, undecided = symbolic_boundary()
    ledger_words = ride_words = 0
    first_ride_word = None
    for length in range(4, args.max_blocks + 1):
        for depths in product((2, 1), repeat=length):
            try:
                rode = check_t1(depths)
            except AssertionError:
                raise
            # check_t1 returns False both outside its all-odd domain and on a
            # valid no-ride word; count valid words independently here.
            states = [closed_band(depths, n)[1] for n in range(1, len(depths))]
            valid = len(states) >= 2 and all((x & 1) and x != 1 for x in states)
            ledger_words += valid
            ride_words += valid and rode
            if valid and rode and first_ride_word is None:
                first_ride_word = depths
    assert ledger_words and ride_words
    assert first_ride_word is not None
    ride_red = charge_two_witness(first_ride_word)
    first, second = successor_counterexample()
    print(
        "SUBJECT F SYMBOLIC BOUNDARY PASS: "
        f"residue_cells={cells} keys={keys} undecided_capital2_keys={undecided}"
    )
    print(f"T1 LEDGER PASS: all_odd_words={ledger_words} ride_words={ride_words}")
    print(f"T1 CHARGE-TWO RED WITNESS: {ride_red}")
    print("EXACT-SUCCESSOR-CAPITAL REFUTATION:")
    print(first)
    print(second)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
