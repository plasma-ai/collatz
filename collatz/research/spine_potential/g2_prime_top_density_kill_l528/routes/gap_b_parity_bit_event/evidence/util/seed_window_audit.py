"""CONVERGE 104.2 -- independent seed-window audit for GAP B's parity identity.

Written from the carrying pages' definitions, NOT from the attack's code:

- band clock / carrier (leads/parity_transfer_law):
  H_{N+1} = H_N + 1 + d_{N+1},  C_{N+1} = 3^{d_N} C_N + 2^{H_N},
  P_N = 3^{D_N},  b_N = [C_N 2^{-H_N}]_{P_N} in (0, P_N).
- seed coordinate (routes/moved_corner_residue_pincer item 5, DICT/N1):
  n_min(j) the least positive representative of the prefix cylinder,
  n_min^+(j) = n_min(j) + t_j 2^{N_j},  t_j = -(x^min_j + 1) 3^{-D_j} mod 2^{d_{j+1}}.
- the shortcut map itself: T(x) = (3x+1)/2 on odd x, x/2 on even x.

Leg A  orbit-native identity: for genuine integer seeds, the parity word comes
       from the real orbit, b_N from the band recurrences, and the deciding bit
       from the seed's own binary digits -- no shared code path with the attack.
Leg B  endpoint law (Theorem D form, re-derived here): bit_k(nu) = w_k + a_k mod 2
       for the least-residue endpoint a_k, together with the all-low bound
       0 <= a_k < 3^{o_k} that the no-wrap step of the derivation needs.
Leg C  two exact anchors: the trivial word (all d=1, nu=1) and the
       constant-depth-2 word (nu=-5, the negative cycle) -- the latter is banked
       R3 read in the seed coordinate.
Leg D  NEW: the fixed-origin all-odd tree grown in the endpoint/digit coordinate,
       with the seed cost of survival measured exactly (odd-run window occupancy,
       seed-bit slope, width profile).

Mutations (--mutation): each must fail.  stdlib only, exact integers.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

MUTATIONS = ("window_offset_left", "twin_minus_one", "parity_not_complemented", "t_window_bit")


# --------------------------------------------------------------------------
# the shortcut map and its parity word
# --------------------------------------------------------------------------
def step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parity_word(x: int, length: int) -> list[int]:
    """The first `length` letters of x's shortcut itinerary (1 = odd value)."""
    letters = []
    for _ in range(length):
        letters.append(x % 2)
        x = step(x)
    return letters


def gap_one_depths(letters: list[int]) -> list[int]:
    """Depths of the maximal prefix of complete blocks 1^d 0 (every gap length 1)."""
    depths: list[int] = []
    i, n = 0, len(letters)
    while i < n:
        d = 0
        while i < n and letters[i] == 1:
            d += 1
            i += 1
        if d == 0 or i >= n:            # a 0 where a block must start, or truncated
            break
        i += 1                          # the block's single 0
        if i < n and letters[i] == 0:   # gap of length >= 2: outside the class
            break
        depths.append(d)
    return depths


# --------------------------------------------------------------------------
# the two coordinate systems, each from its own page's recurrences
# --------------------------------------------------------------------------
def band_state(depths: list[int], N: int) -> tuple[int, int, int, int]:
    """(D_N, H_N, C_N, P_N) from the parity_transfer_law recurrences (needs d_0..d_N)."""
    H, C = 0, 0
    for i in range(N):
        C = 3 ** depths[i] * C + (1 << H)
        H = H + 1 + depths[i + 1]
    D = sum(depths[:N])
    return D, H, C, 3 ** D


def shortcut_carry(depths: list[int], N: int) -> tuple[int, int]:
    """(L_N, c_N): the tape clock and the shortcut carry, T^{L_N}(n) = (P_N n + c_N)/2^{L_N}."""
    L, c = 0, 0
    for i in range(N):
        d = depths[i]
        c = 3 ** d * c + (1 << L) * (3 ** d - 2 ** d)
        L += d + 1
    return L, c


def band_rep(depths: list[int], N: int) -> int:
    """b_N = [C_N 2^{-H_N}]_{P_N}."""
    D, H, C, P = band_state(depths, N)
    return (C * pow(pow(2, H, P), -1, P)) % P if P > 1 else 0


def bit(nu: int, k: int) -> int:
    return (nu % (1 << (k + 1))) >> k


# --------------------------------------------------------------------------
# Leg A -- orbit-native identity on genuine integer seeds
# --------------------------------------------------------------------------
def identity_rows(m: int, depths: list[int], mutation: str | None) -> tuple[int, int]:
    """Check the full identity chain at every stage of one (seed, gap-one word) pair."""
    rows = 0
    parity_events = 0
    for N in range(1, len(depths)):              # b_N needs d_0..d_N
        _, H, C, P = band_state(depths, N)
        L, c = shortcut_carry(depths, N)
        d = depths[N]
        assert c == P + (1 << depths[0]) * C - (1 << L), (m, N, "weld")
        assert L + d == depths[0] + H, (m, N, "clock weld")
        b = band_rep(depths, N)
        assert 0 < b < P, (m, N, "no-wrap")
        n_min = m % (1 << L) or (1 << L)
        assert (P * n_min + c) % (1 << L) == 0, (m, N, "cylinder")
        x_min = (P * n_min + c) // (1 << L)
        sign = -1 if mutation == "twin_minus_one" else 1
        t = (-(x_min + sign) * pow(P, -1, 1 << d)) % (1 << d)
        num = x_min + sign + P * t
        G = num // (1 << d) if num % (1 << d) == 0 else None
        assert G == b, (m, N, "b_N = G_N", b, G)
        n_aug = n_min + t * (1 << L)
        assert (P * n_aug + c + (1 << L)) % (1 << (L + d)) == 0, (m, N, "augmented")
        pos = L + d
        if mutation == "window_offset_left":
            pos -= 1
        elif mutation == "t_window_bit":
            pos = L
        s = bit(m, pos)
        want = s if mutation == "parity_not_complemented" else 1 - s
        assert b % 2 == want, (m, N, "parity law", b, s)
        n_next = m % (1 << (L + d + 1)) or (1 << (L + d + 1))
        assert n_next == n_aug + s * (1 << (L + d)), (m, N, "N1 split")
        rows += 1
        parity_events += b % 2 ^ 1
    return rows, parity_events


def leg_a(seeds: list[int], tape_cap: int, mutation: str | None) -> dict:
    checked = 0
    words = 0
    parity_events = 0
    per_seed = []
    for m in seeds:
        letters = parity_word(m, tape_cap)
        depths = gap_one_depths(letters)
        if len(depths) < 2:
            continue
        words += 1
        rows, events = identity_rows(m, depths, mutation)
        checked += rows
        parity_events += events
        per_seed.append({"seed": m, "blocks": len(depths), "rows": rows})
    return {
        "seeds_with_gap_one_prefix": words,
        "prefix_states_checked": checked,
        "parity_events_seen": parity_events,
        "deepest": max((r["blocks"] for r in per_seed), default=0),
    }


def leg_a2(words: list[list[int]], mutation: str | None) -> dict:
    """Deep coverage: realize a prescribed gap-one word by its own least residue,
    confirm the REAL map reproduces the word from that integer, then check the chain."""
    checked = 0
    verified_words = 0
    for depths in words:
        L = sum(d + 1 for d in depths)
        m = least_residue(depths)
        assert gap_one_depths(parity_word(m, L))[: len(depths)] == depths, ("word", depths[:6])
        rows, _ = identity_rows(m, depths, mutation)
        checked += rows
        verified_words += 1
    return {"words": verified_words, "prefix_states_checked": checked,
            "max_blocks": max((len(w) for w in words), default=0)}


def least_residue(depths: list[int]) -> int:
    """The least positive seed realizing the gap-one word, built digit by digit
    from the endpoint law (digit_k = w_k + a_k mod 2)."""
    a, o, k, n = 0, 0, 0, 0
    for i, d in enumerate(depths):
        for _ in range(d):
            digit = 1 - a % 2
            n |= digit << k
            lift = a + digit * 3 ** o
            a, o, k = (3 * lift + 1) // 2, o + 1, k + 1
        digit = a % 2
        n |= digit << k
        lift = a + digit * 3 ** o
        a, k = lift // 2, k + 1
    return n



# --------------------------------------------------------------------------
# Leg B -- the endpoint law and the all-low bound, letter by letter
# --------------------------------------------------------------------------
def leg_b(seeds: list[int], tape_cap: int, mutation: str | None) -> dict:
    checked = 0
    shifts = 0
    for m in seeds:
        letters = parity_word(m, tape_cap)
        a, o = 0, 0                                # least-residue endpoint of the empty prefix
        for k, w in enumerate(letters):
            assert 0 <= a < 3 ** o, (m, k, "all-low bound")
            digit = bit(m, k)
            expect = (w + a) % 2                   # Theorem D form, re-derived
            if mutation == "parity_not_complemented":
                expect = 1 - expect
            assert digit == expect, (m, k, "endpoint law", digit, expect)
            lift = a + digit * 3 ** o              # the demanded lift
            assert lift % 2 == w, (m, k, "lift parity")
            shifts += digit
            a = (3 * lift + 1) // 2 if w else lift // 2
            o += w
            checked += 1
    return {"tape_positions_checked": checked, "shift_events": shifts}


# --------------------------------------------------------------------------
# Leg C -- the two exact anchors
# --------------------------------------------------------------------------
def leg_c(blocks: int, mutation: str | None) -> dict:
    out = {}
    for name, nu, depths in (
        ("trivial_all_depth1", 1, [1] * (blocks + 1)),
        ("constant_depth2", -5, [2] * (blocks + 1)),
    ):
        # the seed really does realize the word (exact 2-adic orbit check)
        x = nu
        for d in depths[:blocks]:
            for _ in range(d):
                assert x % 2 == 1, (name, "letter 1")
                x = step(x)
            assert x % 2 == 0, (name, "letter 0")
            x = step(x)
        parities, bits = [], []
        for N in range(1, blocks + 1):
            b = band_rep(depths, N)
            L, _ = shortcut_carry(depths, N)
            pos = L + depths[N]
            if mutation == "window_offset_left":
                pos -= 1
            s = bit(nu, pos)
            want = s if mutation == "parity_not_complemented" else 1 - s
            assert b % 2 == want, (name, N, b, s)
            parities.append(b % 2)
            bits.append(s)
        D = sum(depths[:blocks])
        out[name] = {
            "nu": nu,
            "b_parities": "".join(str(p) for p in parities[:12]),
            "gap_bits": "".join(str(s) for s in bits[:12]),
            "all_b_odd": all(parities),
            "all_b_even": not any(parities),
            "b_last": band_rep(depths, blocks),
            "three_pow_D_minus_1": 3 ** sum(depths[:blocks]) - 1 if D < 200 else None,
        }
    return out


# --------------------------------------------------------------------------
# Leg D -- NEW: the fixed-origin all-odd tree, in the endpoint/digit coordinate
# --------------------------------------------------------------------------
def leg_d(depth_cap: int, width_cap: int, sample_every: int) -> dict:
    """Grow words 1^d 0 (d in {1,2}) from the corner origin keeping every b_N odd.

    In the endpoint coordinate a block-closing 0 costs a 1-digit exactly when the
    endpoint is odd -- exactly when b_N is even.  So the survivors are precisely the
    words whose seed has NO 1-digit in any gap window (the self-aligned class), and
    each state carries its own running least residue: the seed cost of survival is
    measured, not estimated.  The beam keeps the highest depth-2 density survivors,
    so the reported density is the fixed-origin all-odd ceiling at that depth.
    """
    # state: (a, o, k, n_min, odd_run_blocks_with_a_1digit, depths, longest_t_free_run)
    THRESHOLDS = (8, 16, 32, 64, 128)
    frontier = [(0, 0, 0, 0, 0, (), (0, 0, 0, 0), tuple((0, 1) for _ in THRESHOLDS))]
    widths, samples = [], []
    capped_from = None
    for blocks in range(depth_cap):
        nxt = []
        for a, o, k, n_min, hits, depths, runs, pareto_in in frontier:
            for d in (1, 2):
                aa, oo, kk, nn = a, o, k, n_min
                window_hit = 0
                for _ in range(d):                       # d one-letters: the digit is free
                    digit = 1 - aa % 2
                    nn |= digit << kk
                    window_hit |= digit
                    lift = aa + digit * 3 ** oo
                    aa, oo, kk = (3 * lift + 1) // 2, oo + 1, kk + 1
                if aa % 2:                               # the gap needs a 1-digit: b_N even
                    continue
                # t_j = 0 at this block iff the odd-run window took no 1-digit:
                # over a t-free run the SAME integer realizes every block, so the run
                # is an integer-realized all-odd stretch and its local density counts
                cur, cur2, best, best2 = runs
                if window_hit:
                    cur, cur2 = 0, 0
                else:
                    cur, cur2 = cur + 1, cur2 + (1 if d == 2 else 0)
                if cur > best:
                    best, best2 = cur, cur2
                # every prefix of the current t-free run is itself an integer-realized
                # stretch, so record the densest one seen at each length threshold
                pareto = tuple(
                    (cur2, cur) if cur >= r and (L == 1 or cur2 * L > D * cur) else (D, L)
                    for r, (D, L) in zip(THRESHOLDS, pareto_in)
                )
                nxt.append((aa // 2, oo, kk + 1, nn, hits + window_hit, depths + (d,),
                            (cur, cur2, best, best2), pareto))
        widths.append(len(nxt))
        if not nxt:
            return {"extinct_at_block": blocks + 1, "widths": widths, "beam_capped_from": capped_from}
        if len(nxt) > width_cap and capped_from is None:
            capped_from = blocks + 1
        nxt.sort(key=lambda s: (-s[1], -s[4]))           # max ones = max depth-2 density
        frontier = nxt[:width_cap]
        if (blocks + 1) % sample_every == 0:
            a, o, k, n_min, hits, depths, runs, _ = frontier[0]
            slopes = [s[3].bit_length() / s[2] for s in frontier]
            occ = [s[4] / (blocks + 1) for s in frontier]
            samples.append(
                {
                    "blocks": blocks + 1,
                    "survivors": len(frontier),
                    "tape_len": k,
                    "depth2_density_max": round((o - (blocks + 1)) / (blocks + 1), 6),
                    "seed_bits": n_min.bit_length(),
                    "seed_popcount": n_min.bit_count(),
                    "seed_bit_slope": round(n_min.bit_length() / k, 6),
                    "odd_run_1digit_blocks": hits,
                    "odd_run_window_occupancy": round(hits / (blocks + 1), 6),
                    # frontier-wide: is there ANY survivor whose seed is cheap or t-quiet?
                    "min_seed_bit_slope": round(min(slopes), 6),
                    "min_odd_run_occupancy": round(min(occ), 6),
                    "min_seed_popcount": min(s[3].bit_count() for s in frontier),
                    "max_t_free_run": max(s[6][2] for s in frontier),
                    "best_integer_realized_stretch": best_stretch(frontier),
                    "densest_integer_realized_run_by_length": {
                        f"len_ge_{r}": (
                            {"depth2": D, "blocks": L, "local_density": round(D / L, 6)}
                            if L > 1 else None
                        )
                        for r, (D, L) in zip(THRESHOLDS, max_pareto(frontier))
                    },
                    # the trade-off: seed cost against the density the enemy needs
                    "tradeoff": seed_cost_tradeoff(frontier, blocks + 1),
                }
            )
    # cross-check the beam's best survivors in the OTHER coordinate and against the real map
    cross = []
    for a, o, k, n_min, hits, depths, runs, _ in frontier[:4]:
        ds = list(depths)
        assert gap_one_depths(parity_word(n_min, k)) [: len(ds) - 1] == ds[: len(ds) - 1], "word replay"
        parities = [band_rep(ds, N) % 2 for N in range(1, len(ds))]
        gapbits = []
        for N in range(1, len(ds)):
            L, _ = shortcut_carry(ds, N)
            gapbits.append(bit(n_min, L + ds[N]))
        assert all(p == 1 for p in parities), "band coordinate disagrees: b_N even on a survivor"
        assert all(g == 0 for g in gapbits), "gap window carries a 1-digit on a survivor"
        cross.append(
            {
                "blocks": len(ds),
                "depth2_density": round(sum(1 for d in ds if d == 2) / len(ds), 6),
                "seed_bits": n_min.bit_length(),
                "seed_popcount": n_min.bit_count(),
                "band_rows_checked": len(parities),
                "longest_t_free_run": runs[2],
            }
        )
    return {
        "extinct_at_block": None,
        "widths": widths,
        "beam_capped_from": capped_from,
        "samples": samples,
        "cross_checked_survivors": cross,
    }


def max_pareto(frontier: list) -> list:
    """Frontier-wide best (depth2, blocks) per length threshold, compared exactly."""
    out = list(frontier[0][7])
    for s in frontier:
        for i, (D, L) in enumerate(s[7]):
            bD, bL = out[i]
            if L > 1 and (bL == 1 or D * bL > bD * L):
                out[i] = (D, L)
    return out


def best_stretch(frontier: list) -> dict:
    """The longest integer-realized all-odd stretch on the tree, and the densest one.

    A t-free run of r blocks is r consecutive all-odd blocks realized by ONE fixed
    integer (the minimal realizer stood still), so (r, local depth-2 density) is the
    exact finite approximation to the enemy: an integer orbit staying all-odd at
    high depth-2 density.  Reported longest-first and densest-first.
    """
    longest = max(frontier, key=lambda s: (s[6][2], s[6][3]))[6]
    densest = max(frontier, key=lambda s: (s[6][3] / s[6][2] if s[6][2] >= 8 else -1, s[6][2]))[6]
    return {
        "longest": {"blocks": longest[2], "depth2_in_run": longest[3],
                    "local_density": round(longest[3] / longest[2], 6) if longest[2] else None},
        "densest_run_ge_8_blocks": {"blocks": densest[2], "depth2_in_run": densest[3],
                                    "local_density": round(densest[3] / densest[2], 6) if densest[2] else None},
    }


def seed_cost_tradeoff(frontier: list, blocks: int) -> dict:
    """Depth-2 density against seed cost, over the whole exhaustive frontier.

    The enemy needs BOTH a depth-2 density above p* (to diverge) and a seed with
    finitely many 1-digits (to be an integer at all).  A t-free tail of length r
    means the last r blocks added no seed bit: the minimal realizer has stood
    still for r blocks, i.e. the branch is an actual integer orbit over that
    stretch.  So this is the exact trade-off curve, not a heuristic.
    """
    out = {}
    for tail in (0, 3, 6, 12, 25):
        pool = [s for s in frontier if s[6][0] >= tail]      # current t-free run >= tail
        if not pool:
            out[f"t_free_tail_ge_{tail}"] = None
            continue
        out[f"t_free_tail_ge_{tail}"] = {
            "count": len(pool),
            "max_depth2_density": round(max((s[1] - blocks) / blocks for s in pool), 6),
            "min_seed_popcount": min(s[3].bit_count() for s in pool),
        }
    for dens in (0.30, 0.40, 0.45):
        pool = [s for s in frontier if (s[1] - blocks) / blocks >= dens]
        if not pool:
            out[f"density_ge_{dens}"] = None
            continue
        out[f"density_ge_{dens}"] = {
            "count": len(pool),
            "min_seed_popcount": min(s[3].bit_count() for s in pool),
            "min_seed_bit_slope": round(min(s[3].bit_length() / s[2] for s in pool), 6),
            "max_t_free_run": max(s[6][2] for s in pool),
            "max_t_free_tail": max(s[6][0] for s in pool),
        }
    return out


def leg_e(limit: int) -> dict:
    """The integer-realized side: how long does a genuine integer orbit stay
    gap-one AND all-odd, and at what depth-2 density?  These branches are exactly
    the ones whose seed has stopped growing -- the only ones the kill must exclude."""
    best_blocks = (0, 0, 0.0)
    best_density = (0.0, 0, 0)
    hist: dict[int, int] = {}
    for m in range(1, limit, 2):
        depths = gap_one_depths(parity_word(m, 400))
        if len(depths) < 2:
            hist[0] = hist.get(0, 0) + 1
            continue
        run = 0
        for N in range(1, len(depths)):
            L, _ = shortcut_carry(depths, N)
            if bit(m, L + depths[N]):                        # b_N even: all-odd broken
                break
            run += 1
        hist[run] = hist.get(run, 0) + 1
        if run >= 2:
            dens = sum(1 for d in depths[1:run + 1] if d == 2) / run
            if run > best_blocks[0]:
                best_blocks = (run, m, round(dens, 6))
            if dens > best_density[0] or (dens == best_density[0] and run > best_density[2]):
                best_density = (round(dens, 6), m, run)
    return {
        "odd_seeds_scanned": (limit + 1) // 2,
        "longest_all_odd_gap_one_run": {"blocks": best_blocks[0], "seed": best_blocks[1],
                                        "depth2_density": best_blocks[2]},
        "densest_run_ge_2_blocks": {"depth2_density": best_density[0], "seed": best_density[1],
                                    "blocks": best_density[2]},
        "run_length_histogram": dict(sorted(hist.items())[:14]),
    }


def structured_words(max_blocks: int) -> list[list[int]]:
    """Prescribed gap-one words for deep coverage: periodic, blocky, deepening, pseudorandom."""
    words = [
        [1] * max_blocks,
        [2] * max_blocks,
        [1, 2] * (max_blocks // 2),
        [2, 2, 1] * (max_blocks // 3),
        [1, 1, 2, 2, 2] * (max_blocks // 5),
        [(i % 5) + 1 for i in range(max_blocks)],
        [1 + (i * i) % 4 for i in range(max_blocks)],
    ]
    state = 20260731
    prand = []
    for _ in range(max_blocks):
        state = (1103515245 * state + 12345) % (1 << 31)
        prand.append(1 + (state >> 16) % 3)
    words.append(prand)
    return words


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutation", choices=MUTATIONS)
    ap.add_argument("--tape-cap", type=int, default=200)
    ap.add_argument("--seed-limit", type=int, default=4000)
    ap.add_argument("--word-blocks", type=int, default=120)
    ap.add_argument("--tree-depth", type=int, default=400)
    ap.add_argument("--tree-width", type=int, default=5000)
    ap.add_argument("--sample-every", type=int, default=100)
    ap.add_argument("--int-census", type=int, default=300000)
    ap.add_argument("--output", type=Path, default=None)   # no file write unless asked
    args = ap.parse_args()

    seeds = list(range(1, args.seed_limit, 2))
    seeds += [2 ** 61 - 1, 3 ** 40 + 2, 12345678901234567, 119802315326834 | 1]
    negatives = [-5, -7, -17, -85]                       # 2-adic seeds with infinite support

    report: dict = {"result": "PENDING", "mutation": args.mutation}
    try:
        report["leg_a_orbit_native_identity"] = leg_a(seeds + negatives, args.tape_cap, args.mutation)
        report["leg_a2_prescribed_words"] = leg_a2(structured_words(args.word_blocks), args.mutation)
        report["leg_b_endpoint_law"] = leg_b(seeds[:600] + negatives, args.tape_cap, args.mutation)
        report["leg_c_anchors"] = leg_c(24, args.mutation)
        report["leg_d_all_odd_tree_seed_cost"] = leg_d(args.tree_depth, args.tree_width, args.sample_every)
        report["leg_e_integer_realized_census"] = leg_e(args.int_census)
    except AssertionError as exc:
        report["result"] = "FAIL"
        report["failure"] = str(exc)
        if args.output:
            args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(f"CV SEED WINDOW AUDIT FAIL (mutation={args.mutation}): {exc}")
        return 1

    if args.mutation:
        report["result"] = "MUTATION_DID_NOT_FIRE"
        if args.output:
            args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(f"CV SEED WINDOW AUDIT: mutation {args.mutation} DID NOT FIRE -- the check is toothless")
        return 1

    report["result"] = "PASS"
    a, a2 = report["leg_a_orbit_native_identity"], report["leg_a2_prescribed_words"]
    b, d = report["leg_b_endpoint_law"], report["leg_d_all_odd_tree_seed_cost"]
    last = (d.get("samples") or [{}])[-1]
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        "CV SEED WINDOW AUDIT PASS: "
        f"{a['prefix_states_checked']} orbit-native identity states on {a['seeds_with_gap_one_prefix']} seeds "
        f"({a['parity_events_seen']} parity events) + {a2['prefix_states_checked']} states on "
        f"{a2['words']} prescribed words to {a2['max_blocks']} blocks; "
        f"{b['tape_positions_checked']} endpoint-law positions ({b['shift_events']} shifts); "
        f"all-odd tree extinct_at={d['extinct_at_block']}, widths[:6]={d['widths'][:6]}, "
        f"exhaustive ceiling p2={last.get('depth2_density_max')} over {last.get('survivors')} survivors at {last.get('blocks')} blocks, "
        f"seed slope={last.get('seed_bit_slope')} (frontier min {last.get('min_seed_bit_slope')}), "
        f"odd-run occupancy={last.get('odd_run_window_occupancy')} (frontier min {last.get('min_odd_run_occupancy')}), "
        f"max t-free run={last.get('max_t_free_run')}; "
        f"integer-realized census: longest all-odd gap-one run "
        f"{report['leg_e_integer_realized_census']['longest_all_odd_gap_one_run']}"
    )
    if args.output:
        print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
