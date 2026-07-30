#!/usr/bin/env python3
"""Structurally disjoint exact-integer reproduction for L599(a)-(h).

The pinned author harness computes suffix maxima by a backward dynamic pass.
This verifier instead compares every relevant time/anchor with every later
time/anchor directly.  Thus the maximum, first-attainer, tie, and pd decisions
do not share the author's suffix-array primitive.  The post-1 tail is the
explicit 1,2 cycle; its two-step score loss proves the finite direct scan
contains the infinite suffix maximum.

The bounded suite includes every odd seed through ``--seed-max`` and the
standing boundary family 2**N-1, 2**N-3, 2**N-5 for N=16,32,64 (subject to
``--boundary-max-n``).  Every operation used in a verdict is integer or
``Fraction`` arithmetic.

Named failing inputs:

* seed 3, anchor 0 rejects extending part (f)'s iff to Q=0;
* seed 27, pd anchors r=26 and r=33 reject interpreting h in part (g)
  as the previous pd anchor rather than the immediately previous anchor;
* replacing the factor 3**t in part (a) by 1 fails in the swept suite.

The separate twin-cycle certificate is a refuting input, not merely a mutation:
on the 3x-1 cycle 5 -> 7 -> 10 -> 5, the anchor hop has factor 8/9<1,
whereas L599(d)'s displayed plus-lane factor is 10/9>1.  Thus the card's
unqualified consequence sentence "twin-symmetric throughout" is false even
though the plus-lane formulas survive.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError("v2 expects a positive integer")
    return (x & -x).bit_length() - 1


def trajectory(seed: int, step_cap: int, tail_steps: int) -> tuple[list[int], int]:
    """Return the orbit through its first 1 and a certified periodic tail."""
    if seed <= 0:
        raise ValueError("seed must be positive")
    values = [seed]
    x = seed
    for _ in range(step_cap):
        if x == 1:
            break
        x = shortcut_t(x)
        values.append(x)
    else:
        raise RuntimeError(f"step cap {step_cap} exhausted for seed {seed}")
    if values[-1] != 1:
        raise RuntimeError(f"step cap {step_cap} exhausted for seed {seed}")
    first_one = len(values) - 1
    for _ in range(tail_steps):
        x = shortcut_t(x)
        values.append(x)
    if values[first_one : first_one + 6] != [1, 2, 1, 2, 1, 2]:
        raise AssertionError("post-1 periodic-tail certificate failed")
    return values, first_one


def direct_max(values: list[int]) -> int:
    """Deliberately use pairwise comparison, not max/suffix recursion."""
    if not values:
        raise ValueError("empty maximum")
    candidate = values[0]
    for value in values[1:]:
        if value > candidate:
            candidate = value
    return candidate


def analyze(seed: int, step_cap: int, tail_steps: int) -> dict[str, int]:
    xs, first_one = trajectory(seed, step_cap, tail_steps)
    depth = [v2(x + 1) for x in xs]
    score = [3 * depth[t] - 2 * t for t in range(len(xs))]

    # Equal-phase post-1 scores lose four every two steps.  Hence, for every
    # earlier time used below, no omitted periodic-tail term can exceed a term
    # already present in the direct finite comparison.
    for t in range(first_one, len(xs) - 2):
        assert score[t + 2] == score[t] - 4

    anchors = [
        r
        for r in range(len(xs))
        if depth[r] >= 1
        and (r == 0 or depth[r - 1] == 0)
        and r + depth[r] < len(xs)
    ]
    rows: list[tuple[int, int, int, int]] = []
    for r in anchors:
        d = depth[r]
        e = r + d
        clearance = direct_max(
            [3 * depth[t] - 2 * (t - e) for t in range(e, len(xs))]
        )
        assert clearance >= 0
        rows.append((r, d, e, clearance))

    def pd_time(t: int) -> bool:
        return score[t] == direct_max(score[t:])

    counts = {key: 0 for key in "abcdefgh"}
    controls = {"drop_growth": 0}

    # (a): exact integer form.  The periodic tail is included far enough to
    # exercise both branches repeatedly.
    for t in range(min(len(xs), first_one + 17)):
        counts["a"] += 1
        lhs = 1 << (depth[t] + t)
        assert lhs <= pow(3, t) * (seed + 1)
        if lhs > seed + 1:
            controls["drop_growth"] += 1

    usable = [i for i, (r, _, _, _) in enumerate(rows[:-1]) if r <= first_one]
    for i in usable:
        r_i, d_i, e_i, q_i = rows[i]
        later = rows[i + 1 :]
        later_scores = [score[r] for r, _, _, _ in later]
        future_max = direct_max(later_scores)
        attainers = [
            offset
            for offset, value in enumerate(later_scores)
            if value == future_max
        ]
        pd_after = [
            offset for offset, (r, _, _, _) in enumerate(later) if pd_time(r)
        ]
        assert pd_after

        # (b): Q=0 is intentionally not filtered.
        first = later[attainers[0]]
        r_j, d_j, _, _ = first
        assert attainers[0] == pd_after[0]
        assert q_i == max(0, 3 * d_j - 2 * (r_j - e_i))
        counts["b"] += 1

        # (e): every tied future maximum is pd.
        for offset in attainers:
            assert pd_time(later[offset][0])
            counts["e"] += 1

        # (f): only the positive face carries the iff.
        r_n, d_n, _, _ = rows[i + 1]
        gap = r_n - e_i
        reset_attains = 3 * d_n - 2 * gap == q_i
        if q_i > 0:
            assert reset_attains == pd_time(r_n)
            counts["f"] += 1

        # (c): the part of the cited clearance card restated on L599.
        if pd_time(r_i):
            assert q_i <= 5 * d_i
            assert (1 << d_i) <= xs[r_i] + 1
            counts["c"] += 1

        # (h) and the per-hop equality underlying (d).
        r_n, d_n, _, _ = rows[i + 1]
        gap = r_n - e_i
        m_i = (xs[r_i] + 1) >> d_i
        m_n = (xs[r_n] + 1) >> d_n
        carry = (1 << gap) - 1
        assert m_n * (1 << (d_n + gap)) == pow(3, d_i) * m_i + carry
        bank_drop = score[r_i] - score[r_n]
        assert bank_drop == 5 * d_i + 2 * gap - 3 * d_n
        # Clearing logarithms in
        # D=3 beta+(5-3L3)d+5g-3 epsilon leaves exactly THEOREM U.
        f = Fraction(pow(3, d_i) * m_i + carry, pow(3, d_i) * m_i)
        assert f > 1
        assert Fraction(m_n, m_i) == (
            Fraction(pow(3, d_i), 1 << (d_n + gap)) * f
        )
        counts["h"] += 1

    # (d): one exact product per pairwise-distinct preperiodic anchor segment.
    product = Fraction(1)
    hops = 0
    for i in range(len(rows) - 1):
        r_i, d_i, e_i, _ = rows[i]
        r_n, d_n, _, _ = rows[i + 1]
        if r_n > first_one:
            break
        gap = r_n - e_i
        m_i = (xs[r_i] + 1) >> d_i
        product *= Fraction(
            pow(3, d_i) * m_i + (1 << gap) - 1,
            pow(3, d_i) * m_i,
        )
        hops += 1
    if hops:
        assert len({xs[rows[i + 1][0]] for i in range(hops)}) == hops
        assert product < hops + 1
        counts["d"] += 1

    # Consecutive pd anchors: disjoint windows in (b), and (g) with h equal
    # to the immediately preceding member of the *all-anchor* list.
    pd_rows = [
        i for i, (r, _, _, _) in enumerate(rows) if r <= first_one and pd_time(r)
    ]
    for left, right in zip(pd_rows, pd_rows[1:]):
        assert rows[right][2] > rows[right][0]
        counts["b"] += 1
        r_i, _, e_i, q_i = rows[left]
        r_j, d_j, _, _ = rows[right]
        if q_i <= 0:
            continue
        h = right - 1
        _, _, e_h, _ = rows[h]
        gap_h = r_j - e_h
        assert 3 * d_j - 2 * gap_h == q_i + 2 * (e_h - e_i)
        counts["g"] += 1

    return {
        **counts,
        **controls,
        "anchors": len([r for r in anchors if r <= first_one]),
        "steps": first_one,
    }


def boundary_controls(step_cap: int, tail_steps: int) -> None:
    # Q=0 fence: the next anchor is pd although the raw immediate margin is -3.
    xs, _ = trajectory(3, step_cap, tail_steps)
    depth = [v2(x + 1) for x in xs]
    score = [3 * depth[t] - 2 * t for t in range(len(xs))]
    anchors = [
        r
        for r in range(len(xs))
        if depth[r] >= 1 and (r == 0 or depth[r - 1] == 0)
    ]
    r0, r1 = anchors[0], anchors[1]
    e0 = r0 + depth[r0]
    q0 = direct_max(
        [3 * depth[t] - 2 * (t - e0) for t in range(e0, len(xs))]
    )
    next_pd = score[r1] == direct_max(score[r1:])
    raw = 3 * depth[r1] - 2 * (r1 - e0)
    assert (r0, q0, raw, next_pd) == (0, 0, -3, True)
    assert (raw == q0) != next_pd
    print("NEGATIVE Q=0 CONTROL: seed=3 anchor=0 raw=-3 next_pd=True")

    # Seed 27 simultaneously certifies the r=18 reset tie and distinguishes
    # the all-anchor predecessor from the previous pd anchor in (g).
    xs, _ = trajectory(27, step_cap, tail_steps)
    depth = [v2(x + 1) for x in xs]
    score = [3 * depth[t] - 2 * t for t in range(len(xs))]
    anchors = [
        r
        for r in range(len(xs))
        if depth[r] >= 1 and (r == 0 or depth[r - 1] == 0)
    ]
    assert 18 in anchors and 23 in anchors and 26 in anchors
    tie_future = direct_max([score[r] for r in anchors if r > 18])
    tie_at = [r for r in anchors if r > 18 and score[r] == tie_future]
    assert tie_at[:2] == [23, 26]

    index = {r: i for i, r in enumerate(anchors)}
    i, h, j = index[26], index[30], index[33]
    e_i = 26 + depth[26]
    e_h = 30 + depth[30]
    q_i = direct_max(
        [3 * depth[t] - 2 * (t - e_i) for t in range(e_i, len(xs))]
    )
    assert q_i == 10 and h == j - 1
    assert 3 * depth[33] - 2 * (33 - e_h) == q_i + 2 * (e_h - e_i)
    wrong_gap = anchors[i + 1] - e_i
    assert 3 * depth[33] - 2 * wrong_gap == 16 != q_i
    print(
        "NEGATIVE PREDECESSOR CONTROL: seed=27 pd r=26->33; "
        "all-anchor h=30 passes, previous-pd gap gives 16!=10"
    )
    print("TIE CONTROL: seed=27 anchor r=18 future maxima at r=23 and r=26")


def twin_consequence_counterexample() -> None:
    """Exact sign-site refutation of the card's twin-symmetry consequence."""

    def twin_t(x: int) -> int:
        return (3 * x - 1) // 2 if x & 1 else x // 2

    orbit = [5]
    for _ in range(3):
        orbit.append(twin_t(orbit[-1]))
    assert orbit == [5, 7, 10, 5]

    # Twin anchors use x-1=2^d m.  The hop r=0 -> r=3 has d=d'=2,
    # g=1 and m=m'=1.
    d = v2(orbit[0] - 1)
    d_next = v2(orbit[3] - 1)
    m = (orbit[0] - 1) >> d
    m_next = (orbit[3] - 1) >> d_next
    gap = 1
    carry = (1 << gap) - 1
    assert (d, d_next, m, m_next, gap) == (2, 2, 1, 1, 1)
    assert m_next * (1 << (d_next + gap)) == pow(3, d) * m - carry
    assert m_next * (1 << (d_next + gap)) != pow(3, d) * m + carry

    twin_factor = Fraction(pow(3, d) * m - carry, pow(3, d) * m)
    displayed_plus_factor = Fraction(
        pow(3, d) * m + carry, pow(3, d) * m
    )
    assert twin_factor == Fraction(8, 9) < 1
    assert displayed_plus_factor == Fraction(10, 9) > 1
    print(
        "TWIN CONSEQUENCE REFUTED: 3x-1 cycle 5->7->10->5 has "
        "factor=8/9<1, not displayed plus factor=10/9>1"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-max", type=int, required=True)
    parser.add_argument("--boundary-max-n", type=int, required=True)
    parser.add_argument("--step-cap", type=int, required=True)
    parser.add_argument("--tail-steps", type=int, default=96)
    args = parser.parse_args()
    if not 3 <= args.seed_max <= 10_000:
        raise ValueError("seed-max must lie in [3,10000]")
    if not 16 <= args.boundary_max_n <= 128:
        raise ValueError("boundary-max-n must lie in [16,128]")
    if not 1_000 <= args.step_cap <= 10_000_000:
        raise ValueError("step-cap must lie in [1000,10000000]")
    if not 32 <= args.tail_steps <= 512:
        raise ValueError("tail-steps must lie in [32,512]")

    seeds = set(range(3, args.seed_max + 1, 2))
    boundary_seeds: list[tuple[int, int, int]] = []
    for exponent in (16, 32, 64):
        if exponent <= args.boundary_max_n:
            for delta in (1, 3, 5):
                seed = (1 << exponent) - delta
                seeds.add(seed)
                boundary_seeds.append((exponent, delta, seed))

    totals = {key: 0 for key in "abcdefgh"}
    totals.update({"drop_growth": 0, "anchors": 0, "steps": 0})
    results: dict[int, dict[str, int]] = {}
    for seed in sorted(seeds):
        result = analyze(seed, args.step_cap, args.tail_steps)
        results[seed] = result
        for key in totals:
            totals[key] += result[key]

    for exponent, delta, seed in boundary_seeds:
        result = results[seed]
        print(
            f"BOUNDARY N={exponent} seed=2^N-{delta}: "
            f"steps={result['steps']} anchors={result['anchors']}"
        )
    assert totals["drop_growth"] > 0
    boundary_controls(args.step_cap, args.tail_steps)
    twin_consequence_counterexample()
    print(
        "L599 DIRECT-PAIR REPRODUCTION PASS: "
        f"seeds={len(seeds)} counts={totals}"
    )


if __name__ == "__main__":
    main()
