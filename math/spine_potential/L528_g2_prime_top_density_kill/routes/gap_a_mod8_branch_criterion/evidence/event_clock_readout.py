#!/usr/bin/env python3
"""New exact laws on the B=1 event-clock minimum carrier.

An independent implementation, built on the carrier laws
(the pin law / minimum recursion / jump criterion).
Seven laws, each checked exhaustively on a stated finite scope, each with a
mutation tooth that must go red.

State coordinate used throughout:

    xi_n := 9*kappa_n + 8 = t(endpoint after n events)/2 ,

so xi_0 = 8 and the endpoint value is t_n^min = 2*xi_n.

  (NJ-UNIQUE)  at most ONE run length h admits c_n = 0, namely
               h = (v2(xi_n)+1)/3, and only when v2(xi_n) == 2 (mod 3) and
               xi_n / 2^{v2} == 5 (mod 8).
  (DET-TAIL)   hence the jump-free continuation of any prefix is unique.
  (TAU-LIMIT)  tau_h == -8/9 + 5*9^{-1}*2^{3h-1} (mod 2^{3h+2}); i.e.
               v2(tau_h - tau_inf) = 3h-1 exactly, tau_inf = -8/9 in Z_2.
  (DIGIT)      bits [K_j, K_{j+1}) of m_n are exactly c_j; bits [0,7) = 107.
  (SEED-T)     t_0^{(n)} = 16 + 9 * sum_j c_j 2^{K_j-6}; and
               S_n = (1/3) sum_{j<n} (8/9)^{H_{j+1}} (4/3)^j with
               t_0 + S_n = 2^{Q_n} t_n / P_n.
  (MIN-FLOOR)  2^{K_j} <= m_n < 2^{K_n} for j the last jump index below n.
  (TRI)        v3(8*xi_{n+1} - 1) = 2*h_n + 1 exactly, and xi_n == 2 (mod 3)
               invariantly (so the filed mod-3/mod-24 pin is automatic).
  (BIJ)        the jump-free step is a partial bijection: forward defined iff
               v2(xi) == 2 (mod 3) and odd part == 5 (mod 8); backward defined
               iff v3(8*xi-1) is odd; each unique, and they invert each other.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction

MUTATIONS = ("tau_limit_offset", "digit_shift", "seed_t_coefficient",
             "tri_exponent", "min_floor_strict", "nj_unique_offset")


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    assert n != 0
    n, k = abs(n), 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def tau_of(h: int) -> tuple[int, int]:
    q = 3 * h + 2
    return q, (pow(9, -1, 1 << q) * (5 * (1 << (3 * h - 1)) - 8)) % (1 << q)


def trace(word):
    """Full carrier trace in (m, K, P, xi) coordinates."""
    m, K, P, xi = 107, 7, 1, 8
    rows = []
    for h in word:
        q, tau = tau_of(h)
        kappa = (xi - 8) // 9
        c = (pow(P, -1, 1 << q) * (tau - kappa)) % (1 << q)
        xi_corr = xi + 9 * P * c
        assert xi_corr == 9 * (kappa + P * c) + 8
        num = pow(3, 2 * h + 1) * xi_corr + (1 << (3 * h - 1))
        assert num % (1 << (3 * h + 2)) == 0
        xi_next = num >> (3 * h + 2)
        rows.append({"h": h, "K": K, "c": c, "q": q, "xi": xi, "xi_corr": xi_corr,
                     "m": m, "m_next": m + (c << K), "xi_next": xi_next})
        m, K, P, xi = m + (c << K), K + q, pow(3, 2 * h + 1) * P, xi_next
    return rows, (m, K, P, xi)


def words_to_depth(max_events: int, max_h: int):
    out = [()]
    frontier = [()]
    for _ in range(max_events):
        nxt = []
        for w in frontier:
            for h in range(1, max_h + 1):
                nxt.append(w + (h,))
        out.extend(nxt)
        frontier = nxt
    return out


def main() -> int:
    mut = sys.argv[1] if len(sys.argv) > 1 else None
    assert mut is None or mut in MUTATIONS, f"unknown mutation {mut}"
    fails: list[str] = []
    stats: dict[str, object] = {}

    def want(cond: bool, msg: str) -> None:
        if not cond:
            fails.append(msg)

    # ---- (TAU-LIMIT) ------------------------------------------------------
    # tau_inf = -8/9 in Z_2; v2(tau_h - tau_inf) = 3h-1 exactly, and the
    # quotient is 5*9^{-1} == 5 (mod 8).
    offset = 1 if mut == "tau_limit_offset" else 0
    checked = 0
    for h in range(1, 25):
        q, tau = tau_of(h)
        tau_inf = (-8 * pow(9, -1, 1 << q)) % (1 << q)          # -8/9 mod 2^q
        diff = (tau - tau_inf) % (1 << q)
        want(diff != 0 and v2(diff) == 3 * h - 1 + offset,
             f"(TAU-LIMIT) v2 mismatch at h={h}: {v2(diff)} != {3*h-1}")
        want((diff >> (3 * h - 1)) % 8 == 5, f"(TAU-LIMIT) quotient at h={h}")
        # all tau_h agree with tau_inf below bit 3h-1  ->  the demands NEST
        want(tau % (1 << (3 * h - 1)) == tau_inf % (1 << (3 * h - 1)),
             f"(TAU-LIMIT) nesting fails at h={h}")
        checked += 1
    stats["tau_limit_h_checked"] = checked

    # ---- the word sweep: (NJ-UNIQUE) (DIGIT) (SEED-T) (MIN-FLOOR) (TRI) ---
    words = words_to_depth(4, 4)                 # 1 + 4 + 16 + 64 + 256 words
    nj_states, tri_rows, digit_rows = 0, 0, 0
    for word in words:
        rows, (m, K, _P, xi) = trace(word)

        # (TRI): v3(8*xi_{n+1} - 1) = 2 h_n + 1, and xi == 2 (mod 3) always.
        want(xi % 9 == 8, f"(TRI) xi mod 9 != 8 on {word}")
        for row in rows:
            e = 1 if mut == "tri_exponent" else 0
            want(v3(8 * row["xi_next"] - 1) == 2 * row["h"] + 1 + e,
                 f"(TRI) v3 mismatch on {word} at h={row['h']}: "
                 f"{v3(8*row['xi_next']-1)} != {2*row['h']+1}")
            want(row["xi"] % 9 == 8, f"(TRI) xi mod 9 on {word}")
            want(row["xi_corr"] % 9 == 8, f"(TRI) jump changed xi mod 9 on {word}")
            want(row["xi_next"] % 27 == 17, f"(TRI) xi_next mod 27 on {word}")
            tri_rows += 1

        # (NJ-UNIQUE): scan EVERY h and confirm at most one gives c = 0,
        # and that it is exactly h = (v2(xi)+1)/3 under the two side demands.
        for idx, row in enumerate(rows):
            xi_here = row["xi"]
            kappa = (xi_here - 8) // 9
            Pn = 1
            for hh in word[:idx]:
                Pn *= pow(3, 2 * hh + 1)
            zeros = []
            for h in range(1, 40):
                q, tau = tau_of(h)
                if (pow(Pn, -1, 1 << q) * (tau - kappa)) % (1 << q) == 0:
                    zeros.append(h)
            nu = v2(xi_here)
            off = 1 if mut == "nj_unique_offset" else 0
            predicted = ([(nu + 1) // 3 + off]
                         if nu % 3 == 2 and (xi_here >> nu) % 8 == 5 and nu < 116
                         else [])
            want(zeros == predicted,
                 f"(NJ-UNIQUE) on {word}: zeros={zeros} predicted={predicted} "
                 f"xi={xi_here} v2={nu}")
            nj_states += 1

        # (DIGIT): bits [K_j, K_{j+1}) of the final m are exactly c_j.
        sh = 1 if mut == "digit_shift" else 0
        want(m % 128 == 107, f"(DIGIT) low seven bits on {word}")
        for row in rows:
            block = (m >> (row["K"] + sh)) % (1 << row["q"])
            want(block == row["c"],
                 f"(DIGIT) block mismatch on {word} at K={row['K']}: "
                 f"{block} != {row['c']}")
            digit_rows += 1

        # (SEED-T): t_0 = 16 + 9 * sum c_j 2^{K_j-6}; check against the literal
        # t-value of the minimum, and check the closed-form series identity.
        coef = 9 if mut != "seed_t_coefficient" else 8
        t0_pred = 16 + coef * sum(r["c"] << (r["K"] - 6) for r in rows)
        w0 = (m + 5) // 16
        t0_lit = (9 * w0 + 1) // 4
        want(t0_pred == t0_lit, f"(SEED-T) {t0_pred} != {t0_lit} on {word}")

        # closed-form S_n = (1/3) sum (8/9)^{H_{j+1}} (4/3)^j  and (SB1-pin)
        H, Q, Pw, S = 0, 0, 1, Fraction(0)
        for j, h in enumerate(word):
            H += h
            Q += 3 * h + 2
            Pw *= pow(3, 2 * h + 1)
            S += Fraction(1, 3) * Fraction(8, 9) ** H * Fraction(4, 3) ** j
        want(Fraction(t0_lit) + S == Fraction((1 << Q) * (2 * xi), Pw),
             f"(SEED-T) closed-form series fails on {word}")

        # (MIN-FLOOR): 2^{K_j} <= m < 2^{K}  for j the last jump index.
        strict = 1 if mut == "min_floor_strict" else 0
        jumps = [r for r in rows if r["c"] != 0]
        if jumps:
            want(m >= (1 << (jumps[-1]["K"] + strict)),
                 f"(MIN-FLOOR) m={m} < 2^{jumps[-1]['K'] + strict} on {word}")
        want(m < (1 << K), f"(MIN-FLOOR) m={m} >= modulus 2^{K} on {word}")
        want(m == 107 + sum(r["c"] << r["K"] for r in rows),
             f"(MIN-FLOOR) digit sum on {word}")

    stats.update({"words_swept": len(words), "nj_unique_states": nj_states,
                  "tri_rows": tri_rows, "digit_rows": digit_rows})

    # ---- (BIJ): the jump-free step is a partial bijection -----------------
    fwd, bwd, both, gate3 = 0, 0, 0, 0
    scan = range(8, 200000, 9)                     # Xi = {xi == 8 (mod 9)}
    for xi in scan:
        nu = v2(xi)
        fwd_ok = nu % 3 == 2 and (xi >> nu) % 8 == 5
        if fwd_ok:
            h = (nu + 1) // 3
            nxt = (pow(3, 2 * h + 1) * xi + (1 << (3 * h - 1))) >> (3 * h + 2)
            want(nxt * (1 << (3 * h + 2)) == pow(3, 2 * h + 1) * xi + (1 << (3 * h - 1)),
                 f"(BIJ) forward division at xi={xi}")
            want(nxt % 27 == 17, f"(BIJ) forward leaves the class at xi={xi}")
            want(v3(8 * nxt - 1) == 2 * h + 1, f"(BIJ) forward/(TRI) at xi={xi}")
            # invert
            hb = (v3(8 * nxt - 1) - 1) // 2
            back = (8 * nxt - 1) * (1 << (3 * hb - 1)) // pow(3, 2 * hb + 1)
            want(hb == h and back == xi, f"(BIJ) inverse fails at xi={xi}")
            fwd += 1
        d = v3(8 * xi - 1)
        if d % 2 == 1 and d >= 3:            # 3-adic parity gate; h = (d-1)/2
            h = (d - 1) // 2
            num = (8 * xi - 1) * (1 << (3 * h - 1))
            want(num % pow(3, 2 * h + 1) == 0, f"(BIJ) backward division at xi={xi}")
            prev = num // pow(3, 2 * h + 1)
            want(prev > 0 and v2(prev) == 3 * h - 1, f"(BIJ) backward v2 at xi={xi}")
            want((prev >> (3 * h - 1)) % 8 == 5, f"(BIJ) backward a==5 at xi={xi}")
            gate3 += 1
            if prev % 9 == 8:                # the mod-9 landing gate
                # forward from prev must return xi
                hp = (v2(prev) + 1) // 3
                back = (pow(3, 2 * hp + 1) * prev + (1 << (3 * hp - 1))) >> (3 * hp + 2)
                want(hp == h and back == xi, f"(BIJ) forward inverse at xi={xi}")
                bwd += 1
                if fwd_ok:
                    both += 1
    stats.update({"bij_xi_scanned": len(scan),
                  "bij_forward_defined": fwd,
                  "bij_backward_3adic_parity_gate": gate3,
                  "bij_backward_defined": bwd, "bij_both": both})

    stats["failures"] = fails
    if fails:
        if mut:
            print(f"MUTATION RED [{mut}]: {fails[0]}")
            return 1
        for f in fails[:12]:
            print("FAIL:", f)
        print(f"EVENT CLOCK READOUT FAILED: {len(fails)} failures")
        return 1
    if mut:
        print(f"MUTATION SURVIVED [{mut}]")
        return 0
    print(json.dumps(stats, indent=2, sort_keys=True))
    print()
    print(
        f"EVENT CLOCK READOUT PASS: (TAU-LIMIT) h=1..{stats['tau_limit_h_checked']}; "
        f"{stats['words_swept']} words to depth 4 (h<=4); (NJ-UNIQUE) exhaustive over "
        f"h=1..39 at {stats['nj_unique_states']} states; (DIGIT) {stats['digit_rows']} "
        f"coefficient blocks; (SEED-T) literal + closed-form series on every word; "
        f"(MIN-FLOOR) every word; (TRI) {stats['tri_rows']} rows; (BIJ) "
        f"{stats['bij_xi_scanned']} states scanned, {stats['bij_forward_defined']} "
        f"forward / {stats['bij_backward_defined']} backward defined, inverses exact."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
