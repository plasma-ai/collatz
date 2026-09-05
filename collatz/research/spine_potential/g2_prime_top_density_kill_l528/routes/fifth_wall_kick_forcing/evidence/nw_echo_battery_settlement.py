#!/usr/bin/env python3
"""RESOLVE 167.1 settlement driver — independent implementation throughout.

Five sections, all exact integer/Fraction arithmetic, all bounds fixed below:

A. R23/R32/continuation gates: third independent implementation, checked
   against direct block-map iteration for every in-alphabet seed below ZMAX.
B. Steering battery repair: the witness family's word realization verified by
   literal T-iteration (r <= 4), the valuation formula and literal z-side run
   for r <= 8 — the leg the attack driver asserted without verifying.
C. Twin battery repair: the minus-lane deposit recursion RUN (not closed forms
   compared to each other), 64 blocks, checked against both closed forms.
D. Ghost battery repair: mutation-controlled discrimination — the same code
   path with deposits present yields S_j > 0 for all j >= 1, with deposits
   deleted yields S_j == 0; the attack's check could not fail by construction.
E. Real-germ identity walk (own implementation): master ledger, depth reading,
   I4 window identity, q/S/P laws, kicked contraction, pinned-tail CSD lemma
   quantities on the two named witnesses.

Usage: resolve_settlement.py [output.json]
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

CHECKS = 0
FAILURES: list[str] = []

ZMAX = 500_000          # section A seed bound
MAX_BLOCKS = 500        # section A per-orbit block cap (record germ is 16)
STEER_FULL_R = 4        # section B full word realization bound
STEER_VAL_R = 8         # section B valuation/run bound
TWIN_BLOCKS = 64        # section C
GHOST_WORD = [2, 2, 3, 2, 3, 3, 2, 2, 3, 2]  # section D word
WITNESSES = [7782396, 73392401154044]         # section E seeds (z-coordinate)


def check(cond: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(label)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def w(d: int, z: int) -> int:
    return (2 ** (d + 1) - 3**d) * z - 2**d


def block(d: int, z: int) -> int:
    num = 3**d * z + 2**d
    assert num % 2 ** (d + 1) == 0
    return num // 2 ** (d + 1)


# ---------------------------------------------------------------- section A
def section_a() -> dict:
    run_starts_2 = run_starts_3 = switches_23 = switches_32 = 0
    for z0 in range(4, ZMAX):
        d0 = v2(z0)
        if d0 not in (2, 3):
            continue
        # walk the in-alphabet orbit, recording the run decomposition
        z = z0
        blocks = 0
        runs: list[tuple[int, int, int]] = []  # (depth, start_z, length)
        cur_d, cur_start, cur_len = d0, z0, 0
        while blocks < MAX_BLOCKS:
            d = v2(z)
            if d not in (2, 3):
                break
            if d != cur_d:
                runs.append((cur_d, cur_start, cur_len))
                cur_d, cur_start, cur_len = d, z, 0
            z = block(d, z)
            cur_len += 1
            blocks += 1
        check(blocks < MAX_BLOCKS, f"A: block cap hit at z0={z0}")
        runs.append((cur_d, cur_start, cur_len))
        exit_z = z
        # analyze each maximal run against the UNIFIED RUN LAW / RUN-EXIT LAW
        for idx, (d, start, length) in enumerate(runs):
            V = v2(w(d, start))
            check(length == V // (d + 1), f"A: run length law z0={z0} run={idx}")
            # terminal state of this maximal run
            term = start
            for _ in range(length):
                term = block(d, term)
            e = V % (d + 1)
            check(v2(w(d, term)) == e, f"A: exit valuation law z0={z0} run={idx}")
            if d == 2:
                run_starts_2 += 1
                # switch analysis at e == 2 terminals (the only in-alphabet exit)
                check((w(3, term) == 11 * w(2, term) + 36), f"A: switch identity z0={z0}")
                if e == 2:
                    mu = w(2, term) // 4
                    check(mu % 2 != 0, f"A: mu odd z0={z0}")
                    check(v2(w(3, term)) == 2 + v2(11 * mu + 9), f"A: R23 valuation z0={z0}")
                    survived = v2(term) == 3
                    check(survived == (v2(11 * mu + 9) >= 2), f"A: R23 gate z0={z0}")
                    check(survived == (mu % 4 == 1), f"A: R23 mod-4 form z0={z0}")
                    if survived:
                        switches_23 += 1
                        s_pred = (2 + v2(11 * mu + 9)) // 4
                        nxt = runs[idx + 1] if idx + 1 < len(runs) else None
                        check(nxt is not None and nxt[0] == 3 and nxt[2] == s_pred,
                              f"A: R23 next-run length z0={z0}")
                        # continuation gate past the depth-3 run
                        cont = idx + 2 < len(runs)
                        check(cont == (v2(11 * mu + 9) % 4 == 0), f"A: 2->3 cont gate z0={z0}")
                else:
                    check(v2(term) == e, f"A: dead exit depth z0={z0}")
            else:
                run_starts_3 += 1
                if e == 2:
                    nu = w(3, term) // 4
                    check(nu % 2 != 0, f"A: nu odd z0={z0}")
                    check((nu - 9) % 11 == 0, f"A: 11 | nu-9 z0={z0}")
                    check(v2(w(2, term)) == 2 + v2(nu - 9), f"A: R32 valuation z0={z0}")
                    check(v2(term) == 2, f"A: R32 deterministic continuation z0={z0}")
                    switches_32 += 1
                    r_pred = (2 + v2(nu - 9)) // 3
                    nxt = runs[idx + 1] if idx + 1 < len(runs) else None
                    check(nxt is not None and nxt[0] == 2 and nxt[2] == r_pred,
                          f"A: R32 next-run length z0={z0}")
                    # 3->2 gate: congruence is NECESSARY, not sufficient — the
                    # following depth-2 exit adds its own mu' = 1 (mod 4) filter
                    cont = idx + 2 < len(runs)
                    if cont:
                        check(v2(nu - 9) % 3 == 0, f"A: 3->2 gate necessity z0={z0}")
                    # exact iff: congruence AND the next terminal's mu-filter
                    term2 = term
                    for _ in range(r_pred):
                        term2 = block(2, term2)
                    if v2(w(2, term2)) == 2:
                        mu2 = w(2, term2) // 4
                        check(cont == (v2(nu - 9) % 3 == 0 and mu2 % 4 == 1),
                              f"A: 3->2 exact iff z0={z0}")
                    else:
                        check(not cont, f"A: 3->2 dead exit z0={z0}")
                elif e == 3:
                    check(v2(term) >= 4, f"A: e=3 exits depth>=4 z0={z0}")
                else:
                    check(v2(term) == e, f"A: dead exit depth z0={z0}")
        _ = exit_z
    return {"zmax": ZMAX, "run_starts_2": run_starts_2, "run_starts_3": run_starts_3,
            "switches_23_survived": switches_23, "switches_32": switches_32}


# ---------------------------------------------------------------- section B
def T(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def section_b() -> dict:
    full, val = [], []
    for r in range(1, STEER_VAL_R + 1):
        j = 2 ** (3 * r - 1) - 1
        terminal = (9 ** (j + 2) - 25) // 4
        check(v2(terminal + 4) == 3 * r, f"B: valuation formula r={r}")
        check(v2(terminal) == 2, f"B: terminal depth-2 start r={r}")
        # literal z-side run of exactly r depth-2 blocks, then out of the run
        z = terminal
        for k in range(r):
            check(v2(z) == 2, f"B: run depth at k={k}, r={r}")
            z = block(2, z)
        check(v2(z) != 2, f"B: run ends after r blocks, r={r}")
        check(z % 2 == 1, f"B: exit odd (e=0) r={r}")
        val.append({"r": r, "j": j, "v2": 3 * r})
        if r <= STEER_FULL_R:
            # the missing leg: raw_seed realizes the prefix word (110)^j 1110
            n = 12 * 8**j - 5
            N = 3 * j + 4
            x = n
            word_bits = []
            for _ in range(N):
                word_bits.append(x % 2)
                x = T(x)
            expected = ([1, 1, 0] * j) + [1, 1, 1, 0]
            check(word_bits == expected, f"B: raw_seed word realization r={r}")
            # endpoint consistency: z-coordinate endpoint equals the terminal
            check(x + 1 == terminal, f"B: raw_seed endpoint = terminal r={r}")
            # pinned lifts: n < 2^N, so the r continuation blocks are zero-lift
            check(n < 2**N, f"B: seed below prefix modulus r={r}")
            full.append({"r": r, "n_bits": n.bit_length(), "N": N})
    return {"full_realization": full, "valuation_and_run": val}


# ---------------------------------------------------------------- section C
def section_c() -> dict:
    # minus lane on the all-two twin germ: B' = 9 B - 2^(N+2), N_j = 3j
    z = 4
    B = 0
    ok_rows = 0
    for jj in range(1, TWIN_BLOCKS + 1):
        check(v2(z) == 2, f"C: twin alphabet at {jj}")
        z_next, rem = divmod(9 * z - 4, 8)
        check(rem == 0 and z_next == 4, f"C: twin fixed point at {jj}")
        z = z_next
        B = 9 * B - 2 ** (3 * (jj - 1) + 2)
        S = Fraction(B, 9**jj)
        check(S == -4 * (1 - Fraction(8, 9) ** jj), f"C: S closed form at {jj}")
        P = S / (4 + S)
        check(P == 1 - Fraction(9, 8) ** jj, f"C: P closed form at {jj}")
        ok_rows += 1
    check(P < -1800, "C: P unbounded below (NO-arm)")
    return {"blocks": ok_rows, "final_P_float": float(P)}


# ---------------------------------------------------------------- section D
def section_d() -> dict:
    # same code path, deposits present vs deleted — the discriminating pair
    rows = []
    for deposits in (True, False):
        B = 0
        N = D = 0
        s_vals = []
        for d in GHOST_WORD:
            B = 3**d * B + (2 ** (N + d) if deposits else 0)
            N += d + 1
            D += d
            s_vals.append(Fraction(B, 3**D))
        rows.append((deposits, s_vals))
    with_dep, without_dep = rows[0][1], rows[1][1]
    for j, (sw, so) in enumerate(zip(with_dep, without_dep), start=1):
        check(sw > 0, f"D: S positive with deposits at {j}")
        check(so == 0, f"D: S zero without deposits at {j}")
        check(sw != so, f"D: discrimination at {j}")
    # strictly increasing with deposits
    for j in range(1, len(with_dep)):
        check(with_dep[j] > with_dep[j - 1], f"D: S strictly increasing at {j}")
    return {"word": GHOST_WORD, "S_final_with": str(with_dep[-1]),
            "S_final_without": str(without_dep[-1])}


# ---------------------------------------------------------------- section E
def section_e() -> dict:
    out = []
    for z0 in WITNESSES:
        n = z0 - 1
        # walk the in-alphabet z-orbit
        word = []
        z = z0
        while v2(z) in (2, 3) and len(word) < MAX_BLOCKS:
            word.append(v2(z))
            z = block(v2(z), z)
        # rebuild all streams
        N = D = 0
        B = 0
        zj = z0
        pinned_from = None
        prev = None  # (q, S, m, N)
        tv_q = tv_S = Fraction(0)
        seg_q_start = seg_S_start = None
        for jj, d in enumerate(word):
            check(v2(zj) == d, f"E: depth reading j={jj} z0={z0}")
            check(3**D * z0 + B == 2**N * zj, f"E: master ledger j={jj} z0={z0}")
            check(v2(3**D * z0 + B) == N + d, f"E: I4 window identity j={jj} z0={z0}")
            R = n % 2**N
            m = R + 1
            q = Fraction(m, 2**N)
            S = Fraction(B, 3**D)
            # x-side identity (4): q = f - b + g via literal truncated endpoint
            x = R
            for _ in range(N):
                x = T(x)
            f = Fraction(x, 3**D)
            b = Fraction(B, 2**N * 3**D)
            g = Fraction(1, 3**D)
            check(q == f - b + g, f"E: identity (4) j={jj} z0={z0}")
            if prev is not None:
                q_prev, S_prev, m_prev, N_prev = prev
                d_prev = word[jj - 1]
                tau = (R - n % 2**N_prev) // 2**N_prev
                check(0 <= tau < 2 ** (d_prev + 1), f"E: tau range j={jj} z0={z0}")
                check(q == (q_prev + tau) / 2 ** (d_prev + 1),
                      f"E: kicked contraction (5) j={jj} z0={z0}")
                w_dep = Fraction(2 ** (N_prev + d_prev), 3 ** (D))
                check(S == S_prev + w_dep, f"E: S recursion j={jj} z0={z0}")
                if tau == 0:
                    if pinned_from is None:
                        pinned_from = jj - 1
                        seg_q_start, seg_S_start = q_prev, S_prev
                        tv_q = tv_S = Fraction(0)
                    check(m == m_prev, f"E: m frozen on pinned edge j={jj} z0={z0}")
                    check(q < q_prev, f"E: q strict descent on pinned edge j={jj} z0={z0}")
                    P_prev = S_prev / (m_prev + S_prev)
                    P = S / (m + S)
                    check(P - P_prev == m * w_dep / ((m + S_prev) * (m + S_prev + w_dep)),
                          f"E: dP law j={jj} z0={z0}")
                    tv_q += abs(q - q_prev)
                    tv_S += abs(S - S_prev)
                else:
                    pinned_from = None  # only a terminal pinned segment counts
                    seg_q_start = seg_S_start = None
                    tv_q = tv_S = Fraction(0)
            prev = (q, S, m, N)
            zj = block(d, zj)
            N += d + 1
            D += d
            B = 3 ** d * B + 2 ** (N - 1)  # note: N already advanced; 2^(N_prev+d)
        # CSD lemma telescoping equalities on the terminal pinned segment
        if pinned_from is not None and prev is not None:
            q_final, S_final = prev[0], prev[1]
            check(tv_q == seg_q_start - q_final,
                  f"E: TV(q) telescoping equality z0={z0}")
            check(tv_S == S_final - seg_S_start,
                  f"E: TV(S) telescoping equality z0={z0}")
        out.append({"z0": z0, "blocks": len(word), "word": word,
                    "pinned_from": pinned_from,
                    "tv_q_on_pinned": str(tv_q), "tv_S_on_pinned": str(tv_S)})
    return out


def main() -> int:
    result = {
        "stamp": "167.1",
        "seat": "RESOLVE",
        "A_renewal": section_a(),
        "B_steering": section_b(),
        "C_twin": section_c(),
        "D_ghost": section_d(),
        "E_witnesses": section_e(),
    }
    result["checks"] = CHECKS
    result["failures"] = FAILURES
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("resolve_settlement.json")
    out.write_text(json.dumps(result, indent=1) + "\n")
    print(f"checks={CHECKS} failures={len(FAILURES)}")
    for f in FAILURES[:20]:
        print("FAIL:", f)
    print(f"output={out}")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
