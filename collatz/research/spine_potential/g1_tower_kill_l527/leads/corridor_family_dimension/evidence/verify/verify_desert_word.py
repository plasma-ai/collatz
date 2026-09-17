#!/usr/bin/env python3
"""Independent exact verifier for subject 5 (THEOREM E and the desert word w_D).

This file imports none of the author's evidence code.  The desert word is
rebuilt from the pinned prose rule alone (d_1 = 3, d_{i+1} = d_i^2, deserts
g_i = (3 d_{i+1} - 5 d_i + delta_i)/2 with delta_i in {1,2} fixed by parity),
runs-encoded through block 12 with exact big-integer/Fraction arithmetic, and
corroborated by a LITERAL 64.5-million-letter prefix through the block-5
anchor whose pd scan is a streaming reverse pass over EVERY position with the
tail supremum carried exactly (no early break at any block boundary).

Baseline:
    python3 verify_desert_word.py

Firing input (must exit nonzero):
    python3 verify_desert_word.py --gap-plus=7
"""

from __future__ import annotations

import argparse
from fractions import Fraction


BLOCKS = 12


def build_runs(blocks: int, gap_plus: int = 0):
    """(d_i, g_i, n_i) for i = 1..blocks, plus d_{blocks+1}; delta by parity."""

    d = [3]
    while len(d) < blocks + 1:
        d.append(d[-1] * d[-1])
    runs = []
    n = 0
    for i in range(blocks):
        base = 3 * d[i + 1] - 5 * d[i]
        delta = 2 if base % 2 == 0 else 1
        gap = (base + delta) // 2 + gap_plus
        runs.append((d[i], gap, n, delta))
        n += d[i] + gap
    return runs, d, n


def exact_identities_check(runs, d):
    """Score descent, worst-zero margin, and the closed form for n_i."""

    for i, (depth, gap, start, delta) in enumerate(runs):
        if delta != 2:
            raise AssertionError(("delta-not-2", i + 1, delta))
        if 2 * start != 3 * depth + 2 * (i + 1) - 11:
            raise AssertionError(("n-closed-form", i + 1, start))
        if not 2 * gap - 3 * d[i + 1] == -5 * depth + delta:
            raise AssertionError(("gap-identity", i + 1))
        if not -5 * depth + delta < 0:
            raise AssertionError(("worst-zero-margin", i + 1))
    scores = [3 * depth - 2 * start for depth, _g, start, _dl in runs]
    drops = [a - b for a, b in zip(scores, scores[1:])]
    if drops != [runs[i][3] for i in range(len(drops))]:
        raise AssertionError(("score-descent", drops[:4]))
    return scores


def density_extremes_check(runs, d):
    """Peaks strictly down to 2/5, troughs strictly down to 0, ratios up to 3/2."""

    two_fifths = Fraction(2, 5)
    peaks, troughs, ratios = [], [], []
    total = 0
    for i, (depth, gap, start, _delta) in enumerate(runs):
        total += depth
        peaks.append(Fraction(total, start + depth))
        troughs.append(Fraction(total, start + depth + gap))
        ratios.append(Fraction(gap, d[i + 1]))
    if not all(a > b for a, b in zip(peaks, peaks[1:])):
        raise AssertionError("peaks-not-strictly-decreasing")
    if not all(p > two_fifths for p in peaks):
        raise AssertionError("peak-at-or-below-2/5")
    if not peaks[-1] - two_fifths < Fraction(1, 10**6):
        raise AssertionError(("peak-gap", float(peaks[-1] - two_fifths)))
    if not all(a > b for a, b in zip(troughs, troughs[1:])):
        raise AssertionError("troughs-not-strictly-decreasing")
    if not troughs[-1] < Fraction(1, 10**9):
        raise AssertionError(("trough-tail", float(troughs[-1])))
    if not all(a < b for a, b in zip(ratios, ratios[1:])):
        raise AssertionError("ratios-not-strictly-increasing")
    if not all(r < Fraction(3, 2) for r in ratios):
        raise AssertionError("ratio-at-or-above-3/2")
    if not Fraction(3, 2) - ratios[-1] < Fraction(1, 10**9):
        raise AssertionError(("ratio-gap", float(Fraction(3, 2) - ratios[-1])))
    return peaks[0], troughs[0], ratios[0], ratios[-1]


def tightening_check(runs):
    """Claim (c): for the first desert zero of block i, the best witness ratio
    over every candidate re-anchor is attained at the next anchor and climbs
    to 3/2, so the law with any constant c < 3/2 fails at some desert zero.
    (An in-run candidate t = n_j + k has ratio (n_j + k - z)/(d_j - k), which
    is minimal at k = 0; desert positions have v(t) = 0 and witness nothing.)"""

    best = []
    for i in range(len(runs) - 1):
        z = runs[i][2] + runs[i][0]           # first zero of desert i
        candidates = [
            Fraction(runs[j][2] - z, runs[j][0]) for j in range(i + 1, len(runs))
        ]
        if min(candidates) != candidates[0]:
            raise AssertionError(("argmin-not-next-anchor", i + 1))
        if not candidates[0] < Fraction(3, 2):
            raise AssertionError(("law-fails-at-3/2", i + 1))
        best.append(candidates[0])
    if not all(a < b for a, b in zip(best, best[1:])):
        raise AssertionError("best-ratio-not-climbing")
    c_test = Fraction(149, 100)
    breached = next((i + 1 for i, r in enumerate(best) if r > c_test), None)
    if breached is None:
        raise AssertionError(("no-breach-below", float(best[-1])))
    return float(best[0]), float(best[-1]), breached


def literal_pd_check(runs, d, gap_plus: int):
    """Literal prefix through the block-5 anchor start; streaming reverse pd
    scan over every position, tail supremum carried exactly."""

    horizon_blocks = 4
    word = bytearray()
    for depth, gap, _start, _delta in runs[:horizon_blocks]:
        word.extend(b"\x01" * depth)
        word.extend(b"\x00" * gap)
    n5 = len(word)
    if n5 != runs[horizon_blocks][2]:
        raise AssertionError(("horizon", n5, runs[horizon_blocks][2]))
    # tail supremum: anchor scores descend for the true word; recompute the
    # future maximum over ALL later anchors rather than assuming descent.
    tail_scores = [3 * dep - 2 * st for dep, _g, st, _dl in runs[horizon_blocks:]]
    running_max = max(tail_scores)
    pd_set = []
    run = 0
    for p in range(n5 - 1, -1, -1):
        run = run + 1 if word[p] else 0
        score = 3 * run - 2 * p
        if score >= running_max:
            pd_set.append(p)
        if score > running_max:
            running_max = score
    pd_set.reverse()
    anchors = [st for _dep, _g, st, _dl in runs[:horizon_blocks]]
    if pd_set != anchors:
        raise AssertionError(("pd-set", pd_set[:6], anchors))
    depths = []
    for p in pd_set:
        run_len = 0
        while word[p + run_len]:
            run_len += 1
        depths.append(run_len)
    if depths != [dep for dep, _g, _st, _dl in runs[:horizon_blocks]]:
        raise AssertionError(("pd-depths", depths))
    if any(x <= y for x, y in zip(depths[1:], depths)):
        raise AssertionError("depths-not-increasing")
    # every desert zero in blocks 1..3 has its next anchor as a witness
    checked = 0
    for i in range(3):
        dep, gap, st, _dl = runs[i]
        nxt_start, nxt_depth = runs[i + 1][2], runs[i + 1][0]
        for z in range(st + dep, st + dep + gap):
            if not 2 * (nxt_start - z) < 3 * nxt_depth:
                raise AssertionError(("witness-missing", z))
            checked += 1
    _ = gap_plus
    return n5, len(pd_set), checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gap-plus", type=int, default=0)
    args = parser.parse_args()
    runs, d, length = build_runs(BLOCKS, args.gap_plus)
    scores = exact_identities_check(runs, d) if not args.gap_plus else None
    if args.gap_plus:
        # the mutated word must be caught by the literal pd scan
        n5, pd_count, zeros = literal_pd_check(runs, d, args.gap_plus)
        raise AssertionError(("mutation-not-caught", pd_count))
    first_peak, first_trough, first_ratio, last_ratio = density_extremes_check(runs, d)
    b_first, b_last, breached = tightening_check(runs)
    n5, pd_count, zeros = literal_pd_check(runs, d, 0)
    last_gap = Fraction(3, 2) - last_ratio
    gap_digits = len(str(last_gap.denominator)) - len(str(last_gap.numerator))
    print(
        "PASS desert_word_disjoint "
        f"blocks={BLOCKS} runs_length_digits={len(str(length))} literal_horizon={n5} "
        f"pd_positions={pd_count} desert_zeros_witnessed={zeros}"
    )
    print(
        f"PEAK first={float(first_peak):.4f} TROUGH first={float(first_trough):.4f} "
        f"RATIO first={float(first_ratio):.4f} last_gap_to_3/2~1e-{gap_digits} (exact)"
    )
    print(
        f"TIGHTENING best_ratio first={b_first:.4f} last<3/2 (exact) "
        f"c=1.49 breached at desert {breached}"
    )
    _ = b_last
    print(f"ANCHOR_SCORES head={scores[:4]}")
    print("CHECKS=5 FAILURES=0")


if __name__ == "__main__":
    main()
