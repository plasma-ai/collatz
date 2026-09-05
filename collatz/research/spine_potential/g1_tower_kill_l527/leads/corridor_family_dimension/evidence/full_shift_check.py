#!/usr/bin/env python3
"""Driver R2: the full-shift-language corridor word w_FS.

Construction (exact, stdlib only, integer arithmetic decides every verdict):

  plateaus q = 1, 2, ...; anchor depth d_q = 6q + 24;
  plateau q has 2^q blocks, one per gadget u in {0,1}^q (lex order);
  block(u) = 1^{d_q} 0 u 0^{z}, z = z(u) >= 1 the LARGEST integer with
      3^{O + d_q + ones(u)} >= 2^{N + d_q + 1 + q + z}
  at block-start state (N, O)  [i.e. the greedy zero tail returns P to [1,2)].

Claimed properties verified here on finite prefixes:
  band        : 1 <= P < 2 at every block start (exact power comparison)
  p_ge_1      : P_N >= 1 at EVERY position (exact, bitlen fast path)
  gap_dom     : every gap position scores strictly below the next anchor
  anchor_desc : delta_i = a(n_i) - a(n_{i+1}) > 0 for every block
  pd_closed   : suffix-max pd set == {n_i + j : 5j <= delta_i, j < d_i}
  depth_floor : per-plateau min pd depth >= (38q + 206)/25   (-> infinity)
  factor_full : exactly 2^K distinct K-factors for K = 1..KF  (full shift)
  appearance  : R_w(K) = 1 + max first-start <= E_K (end of plateau K)
  height_poly : H_N <= 2^16 (N+2)^6 at every position of the ledger prefix
  s_growth    : S_N = C_N/3^{O_N} >= blocks/6  (DIV* margin, exact compare)
  divergence  : H at block starts strictly exceeds any bound eventually
                (monotone lower ledger reported)

Mutation battery (each rebuilds the construction with one design parameter
broken; a NAMED predicate must then fail; baseline must be clean):
  M1 shallow anchors d_q = 2q + 2       -> gap_dom fails
  M2 no zero tail (z = 0)               -> band (upper) fails
  M3 over-greedy tail (z + 1)           -> p_ge_1 / band (lower) fails
  M4 no separator after the anchor      -> anchor_run_exact fails
  M5 gadget forced to 1^q               -> factor_full fails at K = 4

Usage: python3 full_shift_check.py <output-dir> [Q_FACTOR] [Q_HEAVY]
Defaults: Q_FACTOR = 12 (word for factor/pd audits), Q_HEAVY = 9 (exact
height/P ledgers). Exit 0 iff FAILURES == 0.
"""

import json
import os
import sys

CHECKS = 0
FAILURES = 0
REPORT = {}


def check(name, ok, detail=""):
    global CHECKS, FAILURES
    CHECKS += 1
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAILURES += 1
    print(f"{status} {name}" + (f": {detail}" if detail else ""))
    REPORT.setdefault("checks", []).append(
        {"name": name, "ok": bool(ok), "detail": str(detail)}
    )
    return ok


def build(qmax, variant=None):
    """Build w_FS through complete plateau qmax.

    Returns dict with word (bytearray of 0/1), blocks (list of dicts),
    plateau_ends (list of positions), and the running exact state.
    variant in {None, 'shallow', 'no_tail', 'over_greedy', 'no_sep',
    'gadget_ones'}.
    """
    word = bytearray()
    blocks = []
    plateau_ends = []
    N = 0
    O = 0
    A = 1  # A = 3^O, maintained incrementally
    for q in range(1, qmax + 1):
        d = (2 * q + 2) if variant == "shallow" else (6 * q + 24)
        for k in range(2 ** q):
            u = [(k >> (q - 1 - j)) & 1 for j in range(q)]
            if variant == "gadget_ones":
                u = [1] * q
            ou = sum(u)
            n_start = N
            o_start = O
            # X = final ones count, Y = N before the tail
            sep = 0 if variant == "no_sep" else 1
            X = O + d + ou
            Y = N + d + sep + q
            AX = A * (3 ** (d + ou))
            z = AX.bit_length() - 1 - Y  # largest z with 2^(Y+z) <= 3^X
            if variant == "no_tail":
                z = 0
            elif variant == "over_greedy":
                z = z + 1
            if z < 0:
                z = 0
            word.extend([1] * d)
            if sep:
                word.append(0)
            word.extend(u)
            word.extend([0] * z)
            N = Y + z
            O = X
            A = AX
            blocks.append(
                {
                    "q": q,
                    "k": k,
                    "start": n_start,
                    "o_start": o_start,
                    "d": d,
                    "u": u,
                    "ou": ou,
                    "z": z,
                    "end": N,
                }
            )
        plateau_ends.append(N)
    return {
        "word": word,
        "blocks": blocks,
        "plateau_ends": plateau_ends,
        "N": N,
        "O": O,
        "A": A,
    }


def scores(word):
    """v(n) = forward 1-run length; a(n) = 3 v(n) - 2 n.

    The word must end at a block boundary (last letter a tail zero), so no
    run is truncated by the cut.
    """
    n = len(word)
    v = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        v[i] = v[i + 1] + 1 if word[i] == 1 else 0
    a = [3 * v[i] - 2 * i for i in range(n)]
    return v, a


def suffix_max(a):
    n = len(a)
    m = [0] * n
    cur = a[-1]
    for i in range(n - 1, -1, -1):
        if a[i] > cur:
            cur = a[i]
        m[i] = cur
    return m


def p_ge_1_everywhere(word):
    """Exact check 3^{O_N} >= 2^N at every position, bitlen fast path."""
    A = 1
    L = 1  # bitlength of A
    bad = []
    for i, w in enumerate(word):
        # state BEFORE position i is (i, O_i); check 3^{O_i} >= 2^i
        if L - 1 < i:
            bad.append(i)
            if len(bad) > 4:
                break
        elif L - 1 == i:
            # boundary: A in [2^i, 2^{i+1}) means P in [1,2) -- fine
            pass
        # (L-1 > i means A >= 2^{L-1} > 2^i: fine)
        if w == 1:
            A *= 3
            L = A.bit_length()
    return bad


def band_at_starts(blocks):
    """Exact band 1 <= P < 2 at every block start: 2^N <= 3^O < 2^{N+1}.

    A = 3^{o_start} is maintained incrementally across the block list
    (each block adds d + ones(u) ones), never recomputed from scratch.
    """
    bad = []
    A = 1
    o_prev = 0
    for b in blocks:
        A *= 3 ** (b["o_start"] - o_prev)
        o_prev = b["o_start"]
        N = b["start"]
        lo = A.bit_length() - 1  # floor(log2 3^O), exact
        if lo != N:  # 1 <= P < 2  <=>  bitlen(3^O) - 1 == N
            bad.append((b["q"], b["k"], N, lo))
            if len(bad) > 4:
                break
    return bad


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "output"
    q_factor = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    q_heavy = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    os.makedirs(outdir, exist_ok=True)

    # ---------------- baseline build ----------------
    B = build(q_factor)
    word, blocks, plateau_ends = B["word"], B["blocks"], B["plateau_ends"]
    n_total = len(word)
    REPORT["word_length"] = n_total
    REPORT["blocks"] = len(blocks)
    REPORT["plateau_ends"] = plateau_ends
    print(f"built w_FS: plateaus 1..{q_factor}, length {n_total}, "
          f"blocks {len(blocks)}")

    # tail sanity: z >= 1 in the baseline (separation of runs)
    check("tail_positive", all(b["z"] >= 1 for b in blocks),
          f"min z = {min(b['z'] for b in blocks)}")

    # ---------------- band + P >= 1 ----------------
    bad_band = band_at_starts(blocks)
    check("band", not bad_band, f"violations: {bad_band[:3]}")

    heavy_end = plateau_ends[q_heavy - 1]
    bad_p = p_ge_1_everywhere(word[:heavy_end])
    check("p_ge_1", not bad_p,
          f"checked every position < {heavy_end}; violations {bad_p[:3]}")

    # ---------------- scores, gap-dom, anchor descent, pd ----------------
    v, a = scores(word)
    m = suffix_max(a)
    anchor_starts = [b["start"] for b in blocks]

    # anchor-run exactness: the separator + positive tail guarantee that the
    # 1-run at each anchor start has length exactly d (no merge with gadget)
    check("anchor_run_exact", all(v[b["start"]] == b["d"] for b in blocks))
    a_anchor = [a[s] for s in anchor_starts]
    deltas = []
    ok_desc = True
    for i in range(len(blocks) - 1):
        delta = a_anchor[i] - a_anchor[i + 1]
        deltas.append(delta)
        if delta <= 0:
            ok_desc = False
    check("anchor_desc", ok_desc,
          f"min delta = {min(deltas)}, max = {max(deltas)}")

    # identity check: delta_i == 5 d_i + 2 g_i - 3 d_{i+1} (g = gap length)
    ok_id = True
    for i in range(len(blocks) - 1):
        bi, bj = blocks[i], blocks[i + 1]
        g = bi["end"] - (bi["start"] + bi["d"])
        if deltas[i] != 5 * bi["d"] + 2 * g - 3 * bj["d"]:
            ok_id = False
            break
    check("delta_identity", ok_id)

    # gap domination: every non-anchor-run position of block i scores
    # strictly below a(n_{i+1}); direct, all blocks except the last
    ok_gap = True
    worst = None
    for i in range(len(blocks) - 1):
        bi = blocks[i]
        nxt = a_anchor[i + 1]
        for t in range(bi["start"] + bi["d"], bi["end"]):
            margin = nxt - a[t]
            if worst is None or margin < worst:
                worst = margin
            if margin <= 0:
                ok_gap = False
                break
        if not ok_gap:
            break
    check("gap_dom", ok_gap, f"min margin a(next anchor) - a(gap) = {worst}")

    # analytic gap-dom for the LAST block (its next anchor is off-prefix):
    # worst case 3 v <= 3 q against 3 d' - 2 g_last, d' = d_{q}(+6)
    bl = blocks[-1]
    g_last = bl["end"] - (bl["start"] + bl["d"])
    dprime = 6 * (bl["q"] + 1) + 24
    check("gap_dom_last_analytic", 3 * bl["q"] < 3 * dprime - 2 * g_last,
          f"3q = {3*bl['q']} < {3*dprime - 2*g_last}")

    # pd set: audit every position n < last anchor start
    horizon = anchor_starts[-1]
    pd_computed = [n for n in range(horizon) if a[n] == m[n]]
    pd_closed = []
    for i in range(len(blocks) - 1):
        bi = blocks[i]
        dlt = deltas[i]
        jmax = min(bi["d"] - 1, dlt // 5)
        pd_closed.extend(bi["start"] + j for j in range(jmax + 1))
    pd_closed = [n for n in pd_closed if n < horizon]
    check("pd_closed", pd_computed == pd_closed,
          f"computed {len(pd_computed)} pd positions; closed form "
          f"{len(pd_closed)}")
    REPORT["pd_positions"] = len(pd_computed)

    # depth floor per plateau: min pd depth >= (38 q + 206)/25
    ok_floor = True
    floor_rows = []
    per_plateau_min = {}
    for i, bi in enumerate(blocks[:-1]):
        dlt = deltas[i]
        jmax = min(bi["d"] - 1, dlt // 5)
        depth_min_block = bi["d"] - jmax
        qq = bi["q"]
        if qq not in per_plateau_min or depth_min_block < per_plateau_min[qq]:
            per_plateau_min[qq] = depth_min_block
    for qq, dm in sorted(per_plateau_min.items()):
        floor = (38 * qq + 206) / 25.0
        floor_rows.append((qq, dm, floor))
        if 25 * dm < 38 * qq + 206:  # exact integer comparison
            ok_floor = False
    check("depth_floor", ok_floor,
          "per-plateau min pd depth vs (38q+206)/25: "
          + "; ".join(f"q={qq}:{dm}>={fl:.1f}" for qq, dm, fl in floor_rows))
    REPORT["per_plateau_min_pd_depth"] = floor_rows

    # H1 strong reading: per-plateau min depth nondecreasing and unbounded
    mins = [dm for _, dm, _ in floor_rows]
    check("h1_strong_monotone",
          all(mins[i + 1] >= mins[i] for i in range(len(mins) - 1))
          and mins[-1] > mins[0],
          f"minima: {mins}")

    # ---------------- factor completeness + appearance ----------------
    kf_max = q_factor
    factor_rows = []
    ok_full = True
    ok_app = True
    wb = bytes(word)
    for K in range(1, kf_max + 1):
        first = {}
        for s in range(n_total - K + 1):
            f = wb[s:s + K]
            if f not in first:
                first[f] = s
        pK = len(first)
        RK = 1 + max(first.values())
        EK = plateau_ends[K - 1]
        factor_rows.append((K, pK, RK, EK))
        if pK != 2 ** K:
            ok_full = False
        if RK > EK:
            ok_app = False
    check("factor_full", ok_full,
          "p(K) = 2^K for K = 1.." + str(kf_max))
    check("appearance", ok_app,
          "R(K) <= E_K for all K; rows (K, p, R, E_K): "
          + str([(K, p, R, E) for K, p, R, E in factor_rows[:6]]))
    REPORT["factor_rows"] = factor_rows

    # ---------------- exact height ledger (plateau <= q_heavy) ----------
    # H_N = (3^{O_N} + C_N)/2^N ; C <- 3C + 2^N at ones, C <- C at zeros.
    # Verify H_N <= 2^16 (N+2)^6 at every position, and S >= blocks/6 at end.
    C = 0
    A = 1
    O = 0
    ok_h = True
    hstar_lo = -(10 ** 9)
    hstar_hi = -(10 ** 9)
    hstar_at = {}
    h_worst = None
    for i in range(heavy_end):
        num = A + C  # H_i = num / 2^i
        # poly bound: num <= 2^{i+16} (i+2)^6
        bound = ((i + 2) ** 6) << (i + 16)
        if num > bound:
            ok_h = False
            if h_worst is None:
                h_worst = i
        bl_ = num.bit_length()
        lo = bl_ - 1 - i
        hi = bl_ - i
        if lo > hstar_lo:
            hstar_lo = lo
        if hi > hstar_hi:
            hstar_hi = hi
        hstar_at[i] = (hstar_lo, hstar_hi)
        if word[i] == 1:
            C = 3 * C + (1 << i)
            A *= 3
            O += 1
        # zero: C unchanged
    check("height_poly", ok_h,
          f"H_N <= 2^16 (N+2)^6 at every N < {heavy_end}"
          + ("" if ok_h else f"; first violation at {h_worst}"))

    # S growth: S_end = C/3^O >= blocks_done/6  <=>  6C >= blocks * 3^O
    blocks_done = sum(1 for b in blocks if b["end"] <= heavy_end)
    check("s_growth", 6 * C >= blocks_done * A,
          f"S at N={heavy_end} exceeds blocks/6 = {blocks_done}/6")

    REPORT["log2_Hstar_interval_at_heavy_end"] = (hstar_lo, hstar_hi)

    # ---------------- cap-race table ----------------
    cap_rows = []
    for K in range(2, 9):
        RK = factor_rows[K - 1][2]
        hK = RK + K
        if hK <= heavy_end:
            lo, hi = hstar_at[hK - 1]
            pK = 2 ** K
            row = {
                "K": K, "p": pK, "R": RK, "h": hK,
                "log2Hstar_lo": lo, "log2Hstar_hi": hi,
                "ratio_hi_A0": hi / pK,
                "ratio_hi_A2": (K ** 2) * hi / pK,
                "ratio_hi_A3": (K ** 3) * hi / pK,
            }
            cap_rows.append(row)
    REPORT["cap_rows"] = cap_rows
    check("cap_table", len(cap_rows) >= 5,
          "; ".join(f"K={r['K']}: p={r['p']} R={r['R']} "
                    f"log2H*(h) in [{r['log2Hstar_lo']},{r['log2Hstar_hi']}] "
                    f"K^3-ratio<={r['ratio_hi_A3']:.3f}" for r in cap_rows))

    # cumulative density at plateau ends (band-pinned -> log3 2).
    # Exact six-place decision: the final plateau-end density's six-place
    # display is 0.630930 iff Ocum/N lies in [6309295, 6309305) / 10^7,
    # decided by integer cross-multiplication; log3 2 lies in the same
    # display band, certified by the exact integer power comparisons
    # 3^15601 < 2^24727 (so log3 2 > 15601/24727 > 6309295/10^7) and
    # 2^1054 < 3^665 (so log3 2 < 665/1054 < 6309305/10^7). No float
    # decides this check; the float column is display only.
    dens = []
    dens_exact = []
    Ocum = 0
    pe_idx = 0
    for i, w in enumerate(word):
        Ocum += w
        if pe_idx < len(plateau_ends) and i + 1 == plateau_ends[pe_idx]:
            dens.append((plateau_ends[pe_idx], Ocum / plateau_ends[pe_idx]))
            dens_exact.append((plateau_ends[pe_idx], Ocum))
            pe_idx += 1
    REPORT["density_at_plateau_ends"] = dens
    REPORT["density_at_plateau_ends_exact"] = dens_exact
    N_last, O_last = dens_exact[-1][0], dens_exact[-1][1]
    in_band = 6309295 * N_last <= O_last * 10**7 < 6309305 * N_last
    log32_in_band = (
        3**15601 < 2**24727 and 15601 * 10**7 > 6309295 * 24727
        and 2**1054 < 3**665 and 665 * 10**7 < 6309305 * 1054
    )
    check("density_to_log3_2", in_band and log32_in_band,
          f"density at N={N_last}: {O_last}/{N_last} displays as "
          f"{O_last / N_last:.6f} at six places; log3 2 certified in "
          f"[0.6309295, 0.6309305) (= 0.630930 to six places)")

    # ---------------- mutation battery ----------------
    # M1 shallow anchors -> gap_dom fails
    Bm = build(7, variant="shallow")
    vm, am = scores(Bm["word"])
    anchors_m = [b["start"] for b in Bm["blocks"]]
    fired = False
    for i in range(len(Bm["blocks"]) - 1):
        bi = Bm["blocks"][i]
        nxt = am[anchors_m[i + 1]]
        for t in range(bi["start"] + bi["d"], bi["end"]):
            if am[t] >= nxt:
                fired = True
                break
        if fired:
            break
    check("mutation_shallow_fires_gap_dom", fired)

    # M2 no tail -> band upper fails
    Bm = build(5, variant="no_tail")
    bad = band_at_starts(Bm["blocks"])
    check("mutation_no_tail_fires_band", bool(bad),
          f"first violations {bad[:2]}")

    # M3 over-greedy -> P >= 1 fails
    Bm = build(5, variant="over_greedy")
    bad = p_ge_1_everywhere(Bm["word"])
    check("mutation_over_greedy_fires_p_ge_1", bool(bad),
          f"first violations {bad[:2]}")

    # M4 no separator -> anchor-run exactness fails (runs merge with the
    # gadget's leading ones, so the pd DEPTH accounting v(n_i) = d breaks)
    Bm = build(6, variant="no_sep")
    vm, am = scores(Bm["word"])
    check("mutation_no_sep_fires_anchor_run_exact",
          any(vm[b["start"]] != b["d"] for b in Bm["blocks"]),
          "some anchor run merged with its gadget")

    # M5 gadget forced to 1^q -> factor completeness fails at K = 4
    Bm = build(6, variant="gadget_ones")
    wmb = bytes(Bm["word"])
    K = 4
    seen = set()
    for s in range(len(wmb) - K + 1):
        seen.add(wmb[s:s + K])
    check("mutation_gadget_ones_fires_factor_full", len(seen) < 2 ** K,
          f"distinct 4-factors: {len(seen)} < 16")

    # ---------------- artifact ----------------
    REPORT["CHECKS"] = CHECKS
    REPORT["FAILURES"] = FAILURES
    with open(os.path.join(outdir, "full_shift_report.json"), "w") as f:
        json.dump(REPORT, f, indent=1, default=str)
    print(f"PASS word_length={n_total} blocks={len(blocks)} "
          f"pd_positions={len(pd_computed)}"
          if FAILURES == 0 else "FAILURES PRESENT")
    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    sys.exit(0 if FAILURES == 0 else 1)


if __name__ == "__main__":
    main()
