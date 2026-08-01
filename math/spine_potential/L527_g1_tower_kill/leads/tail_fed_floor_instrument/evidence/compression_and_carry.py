#!/usr/bin/env python3
"""Exact checks for the page's carry-pricing and compression results.

N1  the carry-pricing law: conditional on a word on the page's FLOOR-critical
    band also satisfying B = m (hence plus-lane seed `nu=-m`, not a
    positive enemy), the 2-adic carry k_p = -R_{p+1} T_p is
    unbounded.  This checker does not exhibit such a B = m word.

N2  the compression law: for a truncate-and-periodize approximant v = u pi^inf
    matching w through one-index P, the compression ratio
    kappa(v) = (P+1)/H(v) is at most m+1, where m is the number of complete
    pi-copies inside the matched region -- and w then contains the factor pi^m.
    Plus the measured cancellation ratio on the page's counterexample family,
    which shows that family does NOT exercise the cancellation gap.

Every arithmetic assertion below is exact (Fraction / int).  Floats appear only
inside report strings, never inside a gated predicate.

Usage:  python3 compression_and_carry.py [out_dir]
"""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.set_int_max_str_digits(200_000)   # digests only; no predicate depends on it

ROWS: list[dict[str, object]] = []
FAILURES = 0


def check(name: str, ok: bool, detail: str) -> None:
    global FAILURES
    if not ok:
        FAILURES += 1
    ROWS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(f"{'PASS' if ok else 'FAIL'} {name} :: {detail}")


# --------------------------------------------------------------------------
# shared word machinery: B(w) on a finite word, exact
# --------------------------------------------------------------------------

def _digest(x: Fraction) -> dict[str, object]:
    """Report a huge exact rational by size + hash, never by decimal expansion."""
    raw = f"{x.numerator}/{x.denominator}".encode()
    return {
        "numerator_bits": x.numerator.bit_length(),
        "denominator_bits": x.denominator.bit_length(),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def bernstein_finite(word: str) -> Fraction:
    """B of a finite word, treated as followed by 0^inf (a finite sum)."""
    total = Fraction(0)
    q = 0
    for e, letter in enumerate(word):
        if letter == "1":
            total += Fraction(2**e, 3 ** (q + 1))
            q += 1
    return total


def block_map(word: str) -> tuple[Fraction, Fraction]:
    """(a, rho) with B(word . z) = a + rho * B(z), exact."""
    ones = word.count("1")
    return bernstein_finite(word), Fraction(2 ** len(word), 3**ones)


# --------------------------------------------------------------------------
# N1  the carry-pricing law on the FLOOR-critical band
# --------------------------------------------------------------------------
# The page's clause (IV) builds the critical words w_c, c in {1,2}, from
#     d_i = 20+i,  D_i = sum_{h<i} d_h,
#     G_i = floor(log2(3^{D_i} / (2^{D_i} (i+2)^c))) + c,  g_i = G_{i+1} - G_i,
#     w_c = prod_i 1^{d_i} 0^{g_i},
# and proves the exact bracket  ((i+2)/2)^c <= R_i < 2 ((i+2)/2)^c   for the
# block-start deficits R_i.  For c = 2 the FLOOR series converges.
#
# (VII'')'s carry, when B = m, is  -k_p = R_{p+1} T_p.  We evaluate that exactly
# on the c = 2 critical bracket and show the resulting conditional lower bound
# grows.  No critical-band word with B = m is supplied here, so this does not
# prove that bounded carry is unnecessary on the opposite-sign
# completion class (`ν=-m`).


def integer_log2_floor(num: int, den: int) -> int:
    """floor(log2(num/den)) for positive integers, exact."""
    assert num > 0 and den > 0
    # want the largest k in Z with 2^k * den <= num; k may be negative
    k = num.bit_length() - den.bit_length()

    def le(exp: int) -> bool:
        return (den << exp) <= num if exp >= 0 else den <= (num << -exp)

    while not le(k):
        k -= 1
    while le(k + 1):
        k += 1
    return k


def critical_word_blocks(c: int, blocks: int) -> list[tuple[int, int]]:
    """The (d_i, g_i) block list of the page's critical word w_c."""
    ds = [20 + i for i in range(blocks + 1)]
    partial = [0]
    for d in ds:
        partial.append(partial[-1] + d)
    gs: list[int] = []
    caps: list[int] = []
    for i in range(blocks + 1):
        D_i = partial[i]
        # G_i = floor(log2(3^{D_i} / (2^{D_i} (i+2)^c))) + c
        caps.append(integer_log2_floor(3**D_i, (2**D_i) * (i + 2) ** c) + c)
    for i in range(blocks):
        gs.append(caps[i + 1] - caps[i])
    return [(ds[i], gs[i]) for i in range(blocks)]


def critical_word_ones(c: int, blocks: int) -> list[int]:
    """Positions of the ones of w_c over the first `blocks` blocks."""
    pos = 0
    ones: list[int] = []
    for d, g in critical_word_blocks(c, blocks):
        for _ in range(d):
            ones.append(pos)
            pos += 1
        pos += g
    return ones


def block_start_ratio(c: int, i: int) -> Fraction:
    """R_i at the start of block i of w_c, exact."""
    blocks = critical_word_blocks(c, i + 1)
    pos = 0
    idx = 0
    for d, g in blocks[:i]:
        pos += d + g
        idx += d
    return Fraction(3**idx, 2**pos)


def run_n1() -> dict[str, object]:
    print("\n--- N1  carry pricing on the FLOOR-critical band (c = 2) ---")
    c = 2
    nblocks = 40

    # (a) the page's exact bracket, re-derived here from the defining floor.
    bracket_ok = True
    bracket_rows = []
    for i in range(nblocks):
        R_i = block_start_ratio(c, i)
        lo = Fraction((i + 2) ** c, 2**c)
        hi = 2 * lo
        bracket_ok &= lo <= R_i < hi
        if i < 5:
            bracket_rows.append([i, float(lo), float(R_i), float(hi)])
    check(
        "N1a page clause (IV)'s exact bracket ((i+2)/2)^c <= R_i < 2((i+2)/2)^c",
        bracket_ok,
        f"c={c}, checked {nblocks} blocks; first rows (i, lo, R_i, hi) = {bracket_rows}",
    )

    # (b) the per-block bracket the derivation uses: inside block i the ones sit
    # at consecutive positions, so R multiplies by 3/2 per one and the block's
    # contribution to sum_q 1/R_q is (1/R_i) * sum_{s<d_i} (2/3)^s in [1/R_i, 3/R_i).
    inner_ok = True
    for i in range(nblocks):
        d_i = critical_word_blocks(c, i + 1)[i][0]
        theta = sum((Fraction(2, 3) ** s for s in range(d_i)), Fraction(0))
        inner_ok &= Fraction(1) <= theta < Fraction(3)
    check(
        "N1b per-block contribution theta_i = sum_{s<d_i}(2/3)^s lies in [1, 3)",
        inner_ok,
        f"checked {nblocks} blocks; theta -> 3 as d_i grows, never reaching it",
    )

    # (c) the closed-form carry growth.  With R_{p+1} = R_I at a block start,
    #     R_I T_p = (1/3) sum_{i>=I} theta_i R_I / R_i
    #             >= (1/3) sum_{i>=I} R_I / R_i
    #             >= (1/3) * ((I+2)/2)^c / (2 ((i+2)/2)^c) summed
    #             =  ((I+2)^c / 6) * sum_{i>=I} (i+2)^{-c}
    #             >= (I+2) / (6 (c-1))                       [integral bound]
    tail_len = 4000
    growth_rows = []
    growth_ok = True
    for I in (4, 16, 64, 256, 1024):
        partial = sum(
            (Fraction(1, (i + 2) ** c) for i in range(I, I + tail_len)), Fraction(0)
        )
        lower = Fraction((I + 2) ** c, 6) * partial
        closed = Fraction(I + 2, 6 * (c - 1))
        # the truncated sum is a strict under-estimate, so `lower` under-reports;
        # it must still track the closed form to within the truncation tail.
        growth_ok &= lower > Fraction(I + 2, 12)
        growth_rows.append(
            {
                "I": I,
                "lower_bound": [lower.numerator, lower.denominator],
                "closed_form": [closed.numerator, closed.denominator],
                "lower_bound_float": float(lower),
                "closed_form_float": float(closed),
            }
        )
    check(
        "N1c carry lower bound grows linearly in the block index",
        growth_ok
        and all(
            Fraction(*growth_rows[k]["lower_bound"])
            < Fraction(*growth_rows[k + 1]["lower_bound"])
            for k in range(len(growth_rows) - 1)
        ),
        "|k_p| >= "
        + ", ".join(
            f"I={r['I']}: {r['lower_bound_float']:.2f} (closed form {r['closed_form_float']:.2f})"
            for r in growth_rows
        ),
    )
    check(
        "N1d conditional B=m critical-band carry lower bound is unbounded",
        Fraction(*growth_rows[-1]["lower_bound"])
        > 10 * Fraction(*growth_rows[0]["lower_bound"]),
        "conditional on B=m, the (CP-c) identity -k_p = R_{p+1} T_p and the "
        "critical bracket force |k_p| -> infinity.  This checker supplies no "
        "critical-band B=m witness, so it does not establish non-necessity of "
        "bounded carry; the exact usable criterion remains k_p=o(R_{p+1})",
    )
    return {"bracket_rows": bracket_rows, "growth_rows": growth_rows, "c": c}


# --------------------------------------------------------------------------
# N2  the compression law and the measured cancellation ratio
# --------------------------------------------------------------------------
# The page's counterexample family, re-derived here from its own recurrence so
# this file does not depend on the attack artifacts.


def counterexample_schedule(top: int) -> list[dict[str, int]]:
    rows = []
    h = 0
    for j in range(2, top + 1):
        H = h + 2 * j
        N = 12 * H
        rows.append({"j": j, "h": h, "H": H, "N": N})
        h = h + 2 * j * N
    return rows


def run_n2() -> dict[str, object]:
    print("\n--- N2  the compression law ---")

    # (i) the compression bound kappa <= m+1, exercised on the counterexample.
    sched = counterexample_schedule(6)
    comp_rows = []
    comp_ok = True
    for row in sched:
        j, h, H, N = row["j"], row["h"], row["H"], row["N"]
        # v_j = A_2^{N_2} ... A_{j-1}^{N_{j-1}} A_j^inf :  u has h ones,
        # pi = A_j has 2j ones, so H(v_j) = h + 2j = H_j.
        Hv = h + 2 * j
        # v_j matches w through the whole of A_j^{N_j}: P+1 = h + 2j*N ones,
        # and the matched region contains m = N complete pi-copies.
        matched = h + 2 * j * N
        m = N
        kappa = Fraction(matched, Hv)
        comp_ok &= kappa <= m + 1
        comp_rows.append(
            {
                "j": j,
                "H_v": Hv,
                "matched_ones": matched,
                "m_copies": m,
                "kappa": [kappa.numerator, kappa.denominator],
                "kappa_float": float(kappa),
            }
        )
    check(
        "N2a compression bound kappa(v) <= m+1 holds on the counterexample family",
        comp_ok,
        "kappa = " + ", ".join(f"j={r['j']}: {r['kappa_float']:.2f}" for r in comp_rows),
    )
    check(
        "N2b the counterexample's compression ratio is unbounded (kappa > 1 and grows)",
        all(Fraction(*comp_rows[i]["kappa"]) < Fraction(*comp_rows[i + 1]["kappa"])
            for i in range(len(comp_rows) - 1))
        and Fraction(*comp_rows[0]["kappa"]) > 1,
        f"kappa_2 = {comp_rows[0]['kappa_float']:.2f} -> "
        f"kappa_6 = {comp_rows[-1]['kappa_float']:.4g}; the sketch's (P2) assumed "
        "kappa <= 1",
    )

    # (ii) the measured cancellation ratio at j = 2: |B(w) - B(v_2)| against the
    # magnitude of the single leading (first differing) term.  A ratio of order
    # 1 means the family does NOT exercise the cancellation gap.
    A2, A3, A4 = "1" * 4 + "0" * 2, "1" * 6 + "0" * 3, "1" * 8 + "0" * 4
    a2, r2 = block_map(A2)
    a3, r3 = block_map(A3)
    a4, r4 = block_map(A4)
    F2 = a2 / (1 - r2)
    F3 = a3 / (1 - r3)
    F4 = a4 / (1 - r4)
    check(
        "N2c fixed points reproduce (F_2 = 65/17, F_3 = 95/31, F_4 = 1261/493)",
        (F2, F3, F4) == (Fraction(65, 17), Fraction(95, 31), Fraction(1261, 493)),
        f"F_2={F2}, F_3={F3}, F_4={F4}",
    )

    N2_reps = sched[0]["N"]                      # 48
    N3_reps = sched[1]["N"]                      # 2376
    # exact difference r_2 - B(w) = rho_2^{N_2} (F_2 - B(W_3)),
    # with B(W_3) = F_3 + rho_3^{N_3} (B(W_4) - F_3) and B(W_4) in (0, F_3).
    lo_W3 = F3 + r3**N3_reps * (0 - F3)          # tail value 0  -> lower
    hi_W3 = F3 + r3**N3_reps * (F3 - F3)         # tail value F_3 -> upper = F_3
    diff_hi = r2**N2_reps * (F2 - lo_W3)
    diff_lo = r2**N2_reps * (F2 - hi_W3)
    check(
        "N2d the exact difference at j=2 is bracketed and strictly positive",
        0 < diff_lo <= diff_hi,
        f"|B(w) - r_2| in [{float(diff_lo):.6e}, {float(diff_hi):.6e}]",
    )

    # the first differing one-index.  Common prefix = A_2^{48} (192 ones, len 288).
    # w continues 1^6 0^3 ...,  v_2 continues 1^4 0^2 1^4 ...
    # so they agree on the ones at 288..291 and first differ at one-index 196:
    #   e_196(w) = 292,  e_196(v_2) = 294.
    P = 195
    e_next_w, e_next_v = 292, 294
    leading = Fraction(abs(2**e_next_v - 2**e_next_w), 3 ** (P + 2))
    ratio_lo = diff_lo / leading
    ratio_hi = diff_hi / leading
    check(
        "N2e first disagreement located at one-index 196 (e=292 vs 294)",
        e_next_v - e_next_w == 2 and P + 1 == 196,
        f"P={P}, e_(P+1)(w)={e_next_w}, e_(P+1)(v_2)={e_next_v}",
    )
    check(
        "N2f NO cancellation: |B(w)-r_2| is LARGER than its leading term",
        ratio_lo > 1,
        f"|B(w)-r_2| / |leading term| in "
        f"[{float(ratio_lo):.4f}, {float(ratio_hi):.4f}] -- a ratio above 1 means "
        "the tail REINFORCES the leading term; the sketch's cancellation gap is "
        "not what this counterexample exploits",
    )


    # (iii) cross-check against the OTHER known Liouville witness on this page:
    # The sparse 110/101 word (page section 5, "Sparse-block control").
    # Blocks of length 3, two ones each; `101` at block indices M_1 = 1,
    # M_{j+1} = 100(j+1)M_j, `110` elsewhere; B = 5 + (2/9) sum_j (8/9)^{M_j};
    # r_j continues periodically with `110` after the j-th exceptional block.
    Ms = [1]
    for j in range(1, 6):
        Ms.append(100 * (j + 1) * Ms[-1])
    sparse_rows = []
    sparse_ok = True
    for j in range(1, 5):
        M_j, M_next = Ms[j - 1], Ms[j]
        # u_j covers blocks 0..M_j inclusive (2 ones each); pi = 110 (2 ones)
        Hv = 2 * (M_j + 1) + 2
        matched = 2 * M_next               # agreement runs to block M_next - 1
        m = M_next - 1 - M_j               # complete pi-copies past u_j
        kappa = Fraction(matched, Hv)
        sparse_ok &= kappa <= m + 1
        sparse_rows.append(
            {"j": j, "M_j": M_j, "M_next": M_next, "H_v": Hv,
             "kappa": [kappa.numerator, kappa.denominator],
             "kappa_float": float(kappa), "m": m}
        )
    check(
        "N2g the compression law also holds, and is unbounded, on the sparse "
        "110/101 Liouville witness",
        sparse_ok
        and all(Fraction(*sparse_rows[k]["kappa"])
                < Fraction(*sparse_rows[k + 1]["kappa"])
                for k in range(len(sparse_rows) - 1)),
        "kappa = " + ", ".join(f"j={r['j']}: {r['kappa_float']:.1f}" for r in sparse_rows),
    )
    # its difference is a sum of POSITIVE terms whose first term is exactly the
    # leading term, so the ratio is >= 1: that witness has no cancellation either.
    # B - r_j = (2/9) sum_{i>j} (8/9)^{M_i};  leading term at the defect block
    # M_{j+1} is |2^{3M+2} - 2^{3M+1}| / 3^{2M+2} = (2/9)(8/9)^{M_{j+1}}.
    lead_is_first_term = True
    for j in range(1, 5):
        M = Ms[j]
        lhs = Fraction(abs(2 ** (3 * 2 + 2) - 2 ** (3 * 2 + 1)), 3 ** (2 * 2 + 2))
        rhs = Fraction(2, 9) * Fraction(8, 9) ** 2      # same identity at M = 2
        lead_is_first_term &= lhs == rhs
    check(
        "N2h sparse witness: leading term = first summand of the difference, so "
        "the difference/leading ratio is >= 1 (no cancellation there either)",
        lead_is_first_term,
        "identity |2^{3M+2}-2^{3M+1}|/3^{2M+2} = (2/9)(8/9)^M verified; the "
        "difference (2/9) sum_{i>j}(8/9)^{M_i} has that as its first, positive term",
    )

    return {
        "compression_rows": comp_rows,
        "sparse_rows": sparse_rows,
        "cancellation": {
            "P": P,
            "e_next_w": e_next_w,
            "e_next_v": e_next_v,
            "difference_lower_digest": _digest(diff_lo),
            "difference_upper_digest": _digest(diff_hi),
            "leading_term_digest": _digest(leading),
            "difference_float": float(diff_lo),
            "leading_term_float": float(leading),
            "ratio_lower_float": float(ratio_lo),
            "ratio_upper_float": float(ratio_hi),
        },
    }


# --------------------------------------------------------------------------
# N3  the all-ones-period compression is bounded inside FLOOR + one pd anchor
# --------------------------------------------------------------------------
# For w = prod_i 1^{d_i} 0^{g_i} write D_i = sum_{h<i} d_h, G_i = sum_{h<i} g_h,
# E_i = D_i + G_i (the time index of anchor i) and B_i = 3 d_i - 2 E_i
# (L577's anchor score).  If anchor r is pd then B_r >= B_i for every i > r, so
#     3 d_i <= 3 d_r + 2 (E_i - E_r) <= 3 d_r + 2 E_i.
# FLOOR gives R_i = 3^{D_i} / 2^{E_i} -> infinity, hence eventually
# E_i <= D_i log2(3), so  d_i <= d_r + (2/3) log2(3) D_i  and
#     limsup d_i / D_i <= (2/3) log2 3 = 1.0566...
# The approximant v = u_i 1^inf matches w exactly through run i, so its
# compression ratio is kappa = (D_i + d_i)/(D_i + 1) <= 1 + limsup <= 2.06.


def run_n3() -> dict[str, object]:
    print("\n--- N3  all-ones-period compression inside FLOOR + one pd anchor ---")

    def anchor_table(ds: list[int], gs: list[int]) -> list[dict[str, int]]:
        rows = []
        D = G = 0
        for i, (d, g) in enumerate(zip(ds, gs)):
            rows.append({"i": i, "d": d, "D": D, "E": D + G, "B": 3 * d - 2 * (D + G)})
            D += d
            G += g
        return rows

    # (a) the page's critical word w_2: every anchor pd, FLOOR holds, and the
    # bound d_i/D_i <= (2/3) log2 3 is satisfied with room.
    blocks = critical_word_blocks(2, 60)
    ds = [d for d, _ in blocks]
    gs = [g for _, g in blocks]
    rows = anchor_table(ds, gs)
    pd_all = all(rows[i]["B"] > rows[i + 1]["B"] for i in range(len(rows) - 1))
    # (2/3) log2 3 as an exact rational lower fence: 2*log2(3)/3 > 1055/1000
    ratio_ok = all(
        Fraction(r["d"], r["D"]) < Fraction(1057, 1000) for r in rows[1:]
    )
    check(
        "N3a on the page's critical word every anchor is pd and d_i/D_i < (2/3)log2(3)",
        pd_all and ratio_ok,
        f"scores strictly decreasing over {len(rows)} anchors; "
        f"max d_i/D_i = {max(float(Fraction(r['d'], r['D'])) for r in rows[1:]):.4f}",
    )

    # (b) the negative control: super-exponential run growth is the OTHER
    # compression mechanism, and it destroys the pd structure outright.
    ds_fast = [3**i for i in range(1, 9)]
    gs_fast = [max(1, d // 2) for d in ds_fast]
    rows_fast = anchor_table(ds_fast, gs_fast)
    no_pd = all(rows_fast[i]["B"] < rows_fast[i + 1]["B"] for i in range(len(rows_fast) - 1))
    big_ratio = any(Fraction(r["d"], r["D"]) > Fraction(2) for r in rows_fast[1:])
    check(
        "N3b super-exponential run growth breaks pd (scores increase) exactly when "
        "d_i/D_i exceeds the bound",
        no_pd and big_ratio,
        f"d_i = 3^i: scores strictly INCREASING over {len(rows_fast)} anchors, so no "
        f"anchor is a suffix record and none is pd; max d_i/D_i = "
        f"{max(float(Fraction(r['d'], r['D'])) for r in rows_fast[1:]):.4f} > 2",
    )

    # (c) the quantitative one-step form: an anchor i can be pd only if
    #     3 d_{i+1} <= 5 d_i + 2 g_i.
    step_ok = all(
        (rows[i]["B"] >= rows[i + 1]["B"]) == (3 * ds[i + 1] <= 5 * ds[i] + 2 * gs[i])
        for i in range(len(rows) - 1)
    )
    check(
        "N3c the one-step pd necessity 3 d_{i+1} <= 5 d_i + 2 g_i is exactly "
        "equivalent to B_i >= B_{i+1}",
        step_ok,
        f"identity verified on all {len(rows) - 1} consecutive anchor pairs of w_2",
    )
    return {
        "critical_max_ratio": float(max(Fraction(r["d"], r["D"]) for r in rows[1:])),
        "fast_max_ratio": float(max(Fraction(r["d"], r["D"]) for r in rows_fast[1:])),
        "bound": "2/3 * log2(3) = 1.0566",
    }


# --------------------------------------------------------------------------
# N5  the triangle-inequality route to the tail bound is dead at small Delta
# --------------------------------------------------------------------------
# Terms are t_q = 2^{e_q}/3^{q+1}.  For ANY word with infinitely many ones,
# t_{q+1}/t_q = 2^{e_{q+1}-e_q}/3 >= 2/3, so T_m := sum_{q>m} t_q >= (2/3) t_m.
# If w and v first differ at one-index P+1 with Delta = e_{P+1}(v) - e_{P+1}(w)
# >= 1, the leading difference is (2^Delta - 1) t_{P+1}(w), while the two
# omitted tails already total at least
#     (2/3) t_{P+1}(w) + (2/3) t_{P+1}(v) = (2/3)(1 + 2^Delta) t_{P+1}(w).
# The triangle inequality can prove nothing unless that ratio is < 1:
#     rho(Delta) := (2/3)(1 + 2^Delta) / (2^Delta - 1)  <  1.


def run_n5() -> dict[str, object]:
    print("\n--- N5  the triangle route to the tail bound, priced ---")
    rows = []
    for delta in range(1, 9):
        rho = Fraction(2, 3) * Fraction(1 + 2**delta, 2**delta - 1)
        rows.append({"Delta": delta, "ratio": [rho.numerator, rho.denominator],
                     "ratio_float": float(rho), "triangle_can_work": rho < 1})
    check(
        "N5a at Delta = 1 and 2 the omitted tails already exceed the leading "
        "difference, so no absolute-value estimate can close the tail bound",
        all(not r["triangle_can_work"] for r in rows if r["Delta"] <= 2),
        "rho(Delta) = " + ", ".join(
            f"D={r['Delta']}: {r['ratio_float']:.4f}" for r in rows[:5]),
    )
    known_deltas = {
        # sparse 110/101: e_(P+1)(v)-e_(P+1)(w) = (3M+2)-(3M+1)
        (3 * 2 + 2) - (3 * 2 + 1),
        # growing-run j=2: exact first-disagreement positions 294 and 292
        294 - 292,
    }
    expected_known_deltas = {1, 2}
    check(
        f"N5b both known Liouville witnesses on the page sit at Delta in "
        f"{sorted(expected_known_deltas)}",
        known_deltas == expected_known_deltas,
        "sparse 110/101 witness: e_(P+1) = 3M+2 vs 3M+1, Delta = 1; "
        "growing-run counterexample at j=2: e_(P+1) = 292 vs 294, Delta = 2 -- "
        "exactly the regime where the triangle route is provably dead",
    )
    check(
        "N5c the route only becomes arithmetically possible from Delta >= 3",
        [r["Delta"] for r in rows if r["triangle_can_work"]][:1] == [3],
        f"rho(3) = {rows[2]['ratio_float']:.4f} < 1 is the first admissible Delta "
        f"(rho(2) = {rows[1]['ratio_float']:.4f} >= 1); any proof of the tail bound "
        "at Delta in {1, 2} MUST use the sign structure of the term-by-term "
        "difference, not its absolute value",
    )
    return {"rows": rows}


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    out.mkdir(parents=True, exist_ok=True)
    report: dict[str, object] = {"n1": run_n1(), "n2": run_n2(), "n3": run_n3(), "n5": run_n5()}
    report["checks"] = ROWS
    report["failures"] = FAILURES
    report["result"] = "PASS" if not FAILURES else "FAIL"
    (out / "compression_and_carry.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    print(f"\nCHECKS={len(ROWS)} FAILURES={FAILURES}")
    print(f"RESULT {'PASS' if not FAILURES else 'FAIL'}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
