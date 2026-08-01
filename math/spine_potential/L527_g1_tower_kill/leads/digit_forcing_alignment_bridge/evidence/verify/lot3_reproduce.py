#!/usr/bin/env python3
"""Branch-state and analytic-family reproduction for THEOREM N1."""

from __future__ import annotations

import argparse


State = tuple[int, int, int, int, int, int]  # n,O,C,R,y,3^O


def step(s: State, bit: int) -> State:
    n, O, C, R, y, p3 = s
    eps = (y & 1) ^ bit
    if eps:
        R += 1 << n
        y += p3
    if bit:
        y = (3 * y + 1) // 2
        C = 3 * C + (1 << n)
        O += 1
        p3 *= 3
    else:
        y //= 2
    return n + 1, O, C, R, y, p3


def state_for(bits: str) -> State:
    s: State = (0, 0, 0, 0, 0, 1)
    for c in bits:
        s = step(s, int(c))
    return s


def packet(s: State, L: int) -> tuple[int, int]:
    t, _O, _C, Rt, _y, _p = s
    cur = s
    for _ in range(L):
        cur = step(cur, 1)
    return (cur[3] - Rt) >> t, cur[3]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmax", type=int, default=20)
    ap.add_argument("--lmax", type=int, default=18)
    ap.add_argument("--prefix-family-max", type=int, default=512)
    ap.add_argument("--overstrengthen", action="store_true")
    a = ap.parse_args()
    assert 0 <= a.tmax <= 23 and 2 <= a.lmax <= 28
    assert 3 <= a.prefix_family_max <= 4096

    pasts = eligible = lower_bad = pinned_bad = open_bad = vacuity_bad = 0
    strengthened_bad = 0
    best = None

    def visit(s: State) -> None:
        nonlocal pasts, eligible, lower_bad, pinned_bad, open_bad
        nonlocal vacuity_bad, strengthened_bad, best
        t, O, C, Rt, yt, p3 = s
        pasts += 1
        q = (p3 + C).bit_length() - 1
        cur = s
        for L in range(1, a.lmax + 1):
            cur = step(cur, 1)
            if L < 2:
                continue
            RN = cur[3]
            lhs = (1 << t) * ((1 << L) - 1) - C
            lower_bad += RN * p3 < lhs
            dhat = p3.bit_length() - 1 - t - L
            vacuity_bad += dhat >= 1 and lhs >= 2 * p3
            delta = q - t - L
            if delta <= -2:
                eligible += 1
                beta = RN.bit_length() - 1
                pinned_bad += beta < -delta - 3
                gap = beta + delta + 1
                open_bad += gap < 0
                row = (gap, t, L, O, C, Rt, yt, RN, delta, beta)
                if best is None or row < best:
                    best = row
                if a.overstrengthen:
                    strengthened_bad += beta < -delta + 1
        if t < a.tmax:
            visit(step(s, 0))
            visit(step(s, 1))

    visit((0, 0, 0, 0, 0, 1))

    prefix_bad = 0
    max_difference = 0
    for t in range(3, a.prefix_family_max + 1):
        s = state_for("0" * (t - 1) + "1")
        _n, O, C, _R, _y, p3 = s
        delta_minus_hat = (p3 + C).bit_length() - 1 - (p3.bit_length() - 1)
        prefix_bad += O != 1 or C != (1 << (t - 1)) or delta_minus_hat != t - 2
        max_difference = max(max_difference, delta_minus_hat)

    # Cleaner separation on a MAXIMAL, zero-flanked length-2 window: strict
    # past 0^(t-8)1^7 0, followed by 11 then 0.  Here
    # C=2059*2^(t-8), floor(log2 Lambda)=t+3, delta=1, while
    # hat_delta=9-t.  The two purportedly "one" scalars even have opposite
    # signs, with an unbounded gap, on the exact domain of N1(4).
    opposite_bad = 0
    opposite_max_difference = 0
    for t in range(10, a.prefix_family_max + 1):
        s = state_for("0" * (t - 8) + "1" * 7 + "0")
        _n, O, C, _R, _y, p3 = s
        delta = (p3 + C).bit_length() - 1 - t - 2
        dhat = p3.bit_length() - 1 - t - 2
        opposite_bad += (O != 7 or C != 2059 * (1 << (t - 8))
                         or delta != 1 or dhat != 9 - t)
        opposite_max_difference = max(opposite_max_difference, delta - dhat)

    # Same t,L,O,delta,hat_delta in the vacuity region, opposite packet zero
    # status.  This attacks any silent claim that the scalar determines F.
    pair_bits = ("00000111111111111111", "00001111101111111111")
    pair_rows = []
    for bits in pair_bits:
        s = state_for(bits)
        F, RN = packet(s, 2)
        t, O, C, Rt, y, p3 = s
        pair_rows.append((t, 2, O, (p3 + C).bit_length() - 1 - t - 2,
                          p3.bit_length() - 1 - t - 2, F, Rt, y, RN))
    pair_ok = (pair_rows[0][:5] == pair_rows[1][:5]
               and pair_rows[0][3:5] == (6, 1)
               and pair_rows[0][5] == 3 and pair_rows[1][5] == 0)

    # Literal zero-pair index identity on many constructed maximal windows.
    zero_pair_bad = zero_pair_cases = 0
    for t in range(1, 257):
        for L in range(1, 17):
            O = (3 * t + 1) // 5  # arbitrary legal count before the left zero
            zJ, zJ1, kJ = t - 1, t + L, O
            gap = zJ1 - (3**kJ).bit_length() + 1
            dhat = (3**O).bit_length() - 1 - t - L
            zero_pair_bad += gap != -dhat
            zero_pair_cases += 1

    total_bad = (lower_bad + pinned_bad + vacuity_bad + prefix_bad
                 + opposite_bad + zero_pair_bad)
    if a.overstrengthen:
        total_bad += strengthened_bad
    print(f"TMAX={a.tmax} LMAX={a.lmax} PASTS={pasts}")
    print(f"ELIGIBLE_DELTA_WINDOWS={eligible}")
    print(f"UNCONDITIONAL_BOUND_BAD={lower_bad}")
    print(f"PINNED_MINUS_DELTA_MINUS_3_BAD={pinned_bad}")
    print(f"OPEN_MINUS_DELTA_MINUS_1_BAD={open_bad}")
    print("BEST_OPEN_GAP_ROW=(beta+delta+1,t,L,O,C,R_t,y_t,R_N,delta,beta)")
    print(best)
    print(f"VACUITY_BAD={vacuity_bad}")
    print(f"LONG_ZERO_PREFIX_CASES={a.prefix_family_max - 2}")
    print(f"LONG_ZERO_PREFIX_BAD={prefix_bad} MAX_DELTA_MINUS_HAT={max_difference}")
    print(f"OPPOSITE_SIGN_FAMILY_CASES={a.prefix_family_max - 9}")
    print(f"OPPOSITE_SIGN_BAD={opposite_bad} MAX_OPPOSITE_GAP={opposite_max_difference}")
    print(f"ZERO_PAIR_CASES={zero_pair_cases} ZERO_PAIR_BAD={zero_pair_bad}")
    print(f"VACUITY_PAIR_ROWS={pair_rows} PAIR_OK={int(pair_ok)}")
    print(f"OVERSTRENGTHEN_BAD={strengthened_bad}")
    total_bad += not pair_ok
    print(f"TOTAL_BAD={total_bad}")
    print("FAIL_INPUT=--overstrengthen")
    return 1 if total_bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
