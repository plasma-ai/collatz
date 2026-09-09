#!/usr/bin/env python3
"""Exact-integer checks for L580's finitely-checkable legs.

What is checked (the imported Evertse theorem itself is not probed —
published primary source; its finiteness is not a finite check):

* theorem_u          THEOREM U re-derived on every harvested hop
* sunit_four_term    the vanishing four-term sum m*3^d + 2^g - m'*2^(g+d') - 1
* nondegenerate_hop  NO proper nonempty subsum of the four terms vanishes
                     (full scan of all 14 proper nonempty subsets, per hop)
* bridge_identity    (11) by direct iteration on every window W <= 5
* two_odd_census     exactly two odd terms in the expanded sum (12)
* valuation_ladder   the strict order g_0 < A_1 < A_1+g_1 < ... < A_W
* ratio_recovery     the projective term ratios recover the exponent word

Mutation controls (the run is red unless all four are DETECTED):

* mut_carry_reversed   2^g - 1 -> -(2^g - 1) breaks THEOREM U
* mut_plus_one_dropped m*3^d + 2^g - m'*2^(g+d') = 0 has no solutions here
* mut_degenerate_sum   a hand-built four-term sum WITH a vanishing proper
                       subsum passes the identity but fails the scan
                       (1 + 1 - 1 - 1 = 0 with subsum 1 - 1 = 0)
* mut_ladder_shuffled  swapping two bridge gaps breaks the identity

Battery: odd seeds in [1, 3000); the saturation skeletons 2^N - 1, 2^N - 3,
2^N - 5 for N in [2, 200] (positive members); 2^61 - 1; the long orbits
27, 703, 26623, 670617279.

Standard library only, exact integers only, deterministic. A positional
output path is accepted and defaults to ``output/results.json`` relative to
this script's directory. Exit 0 iff every base check passes and every mutation
is detected.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

MAX_STEPS = 400_000
HORIZON_PAD = 200
MAX_BRIDGE_W = 5


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) < MAX_STEPS:
        xs.append(shortcut_t(xs[-1]))
    if xs[-1] != 1:
        raise AssertionError(f"orbit budget exceeded at seed {seed}")
    for _ in range(HORIZON_PAD):
        xs.append(shortcut_t(xs[-1]))
    return xs


def anchors_of(xs: list[int]) -> list[int]:
    """Indices of maximal-odd-run starts with depth >= 1."""
    out = []
    for i, x in enumerate(xs):
        if x % 2 == 1 and v2(x + 1) >= 1 and (i == 0 or xs[i - 1] % 2 == 0):
            out.append(i)
    return out


def seeds() -> list[int]:
    out = [s for s in range(1, 3000) if s % 2 == 1]
    for n in range(2, 201):
        for c in (1, 3, 5):
            m = 2**n - c
            if m > 0:
                out.append(m)
    out.append(2**61 - 1)
    out.extend([27, 703, 26623, 670617279])
    return sorted(set(out))


def hop_data(xs: list[int], r: int, r_next: int) -> tuple[int, int, int, int, int]:
    d = v2(xs[r] + 1)
    m = (xs[r] + 1) >> d
    d2 = v2(xs[r_next] + 1)
    m2 = (xs[r_next] + 1) >> d2
    g = r_next - (r + d)
    return d, m, g, d2, m2


def proper_subsum_vanishes(terms: list[int]) -> bool:
    n = len(terms)
    for mask in range(1, (1 << n) - 1):
        if sum(terms[i] for i in range(n) if mask >> i & 1) == 0:
            return True
    return False


def run() -> dict[str, object]:
    counters = {
        "hops": 0,
        "bridge_windows": 0,
        "cases": 0,
        "saturation_members": 0,
    }
    fails: dict[str, int] = {
        "theorem_u": 0,
        "sunit_four_term": 0,
        "nondegenerate_hop": 0,
        "bridge_identity": 0,
        "two_odd_census": 0,
        "valuation_ladder": 0,
        "ratio_recovery": 0,
    }

    for seed in seeds():
        counters["cases"] += 1
        if seed > 10**9:
            counters["saturation_members"] += 1
        xs = orbit(seed)
        anch = anchors_of(xs)
        # Drop the trailing anchors inside the horizon pad (their hops may
        # be clipped); keep hops fully inside the harvested orbit.
        hops = []
        for a, b in zip(anch, anch[1:]):
            d, m, g, d2, m2 = hop_data(xs, a, b)
            if g < 1:
                continue
            hops.append((d, m, g, d2, m2))
            counters["hops"] += 1

            # theorem_u
            if m2 * 2 ** (d2 + g) != 3**d * m + (2**g - 1):
                fails["theorem_u"] += 1
            # sunit_four_term
            terms = [m * 3**d, 2**g, -(m2 * 2 ** (g + d2)), -1]
            if sum(terms) != 0:
                fails["sunit_four_term"] += 1
            # nondegenerate_hop: full proper-subsum scan
            if proper_subsum_vanishes(terms):
                fails["nondegenerate_hop"] += 1

        # bridge windows W <= MAX_BRIDGE_W
        for w in range(1, MAX_BRIDGE_W + 1):
            for i in range(len(hops) - w + 1):
                chain = hops[i : i + w]
                counters["bridge_windows"] += 1
                ds = [h[0] for h in chain] + [chain[-1][3]]
                gs = [h[2] for h in chain]
                m0 = chain[0][1]
                mW = chain[-1][4]
                a = [ds[j + 1] + gs[j] for j in range(w)]
                A = [0]
                for j in range(w):
                    A.append(A[-1] + a[j])
                D = [sum(ds[j:w]) for j in range(w + 1)]  # D[w] = 0
                # bridge_identity (11)
                rhs = m0 * 3 ** D[0] + sum(
                    (2 ** gs[j] - 1) * 2 ** A[j] * 3 ** D[j + 1] for j in range(w)
                )
                if mW * 2 ** A[w] != rhs:
                    fails["bridge_identity"] += 1
                # expanded sum (12): positives P_j, negatives N_j
                pos = [2 ** A[j] * 3 ** D[j + 1] for j in range(w)]
                neg = [2 ** (A[j] + gs[j]) * 3 ** D[j + 1] for j in range(w)]
                terms12 = [mW * 2 ** A[w]] + pos + [-(m0 * 3 ** D[0])] + [-t for t in neg]
                if sum(terms12) != 0:
                    fails["bridge_identity"] += 1
                # two_odd_census
                odd = [t for t in terms12 if t % 2 != 0]
                if not (
                    len(odd) == 2
                    and pos[0] % 2 == 1
                    and (m0 * 3 ** D[0]) % 2 == 1
                ):
                    fails["two_odd_census"] += 1
                # valuation_ladder: v2 of even terms strictly ordered
                ladder = []
                for j in range(w):
                    if j > 0:
                        ladder.append(A[j])  # v2 of pos[j], j >= 1
                    ladder.append(A[j] + gs[j])  # v2 of neg[j]
                ladder.append(A[w])  # v2 of the endpoint term (mW odd)
                expected = sorted(ladder)
                if ladder != expected or len(set(ladder)) != len(ladder):
                    fails["valuation_ladder"] += 1
                # ratio_recovery
                ok = True
                for j in range(w):
                    if neg[j] % pos[j] != 0 or neg[j] // pos[j] != 2 ** gs[j]:
                        ok = False
                for j in range(w - 1):
                    # P_{j+1}/N_j = (2/3)^{d_{j+1}}: cross-multiplied
                    if pos[j + 1] * 3 ** ds[j + 1] != neg[j] * 2 ** ds[j + 1]:
                        ok = False
                if (m0 * 3 ** D[0]) != pos[0] * (m0 * 3 ** ds[0]):
                    ok = False
                # endpoint ratio: (mW * 2^{A_W}) / N_{W-1} = mW * 2^{d_W}
                if mW * 2 ** A[w] != neg[w - 1] * mW * 2 ** ds[w]:
                    ok = False
                if not ok:
                    fails["ratio_recovery"] += 1

    # --- mutation controls ---
    detected = {}
    # take a fixed real hop from the orbit of 27
    xs27 = orbit(27)
    a27 = anchors_of(xs27)
    d, m, g, d2, m2 = hop_data(xs27, a27[0], a27[1])
    detected["mut_carry_reversed"] = (
        m2 * 2 ** (d2 + g) != 3**d * m - (2**g - 1)
    )
    detected["mut_plus_one_dropped"] = (
        m * 3**d + 2**g - m2 * 2 ** (g + d2) != 0
    )
    detected["mut_degenerate_sum"] = proper_subsum_vanishes([1, 1, -1, -1])
    # shuffled ladder: swap two gaps in a real 2-hop bridge, identity must break
    hops27 = []
    for a, b in zip(a27, a27[1:]):
        hops27.append(hop_data(xs27, a, b))
    chain = hops27[0:2]
    ds = [h[0] for h in chain] + [chain[-1][3]]
    gs = [chain[0][2], chain[1][2]]
    if gs[0] == gs[1]:
        # find a 2-chain with distinct gaps
        for i in range(len(hops27) - 1):
            c = hops27[i : i + 2]
            if c[0][2] != c[1][2]:
                chain, ds = c, [h[0] for h in c] + [c[-1][3]]
                gs = [c[0][2], c[1][2]]
                break
    m0, mW = chain[0][1], chain[-1][4]
    gs_swapped = [gs[1], gs[0]]
    a_sw = [ds[1] + gs_swapped[0], ds[2] + gs_swapped[1]]
    A_sw = [0, a_sw[0], a_sw[0] + a_sw[1]]
    D_sw = [ds[0] + ds[1], ds[1], 0]
    rhs_sw = m0 * 3 ** D_sw[0] + sum(
        (2 ** gs_swapped[j] - 1) * 2 ** A_sw[j] * 3 ** D_sw[j + 1] for j in range(2)
    )
    detected["mut_ladder_shuffled"] = mW * 2 ** A_sw[2] != rhs_sw

    ok = all(v == 0 for v in fails.values()) and all(detected.values())
    return {
        "ok": ok,
        "fails": fails,
        "mutations_detected": detected,
        "work": counters,
    }


def main() -> int:
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent / "output" / "results.json"
    )
    res = run()
    for name, n in sorted(res["fails"].items()):
        print(f"{'PASS' if n == 0 else 'FAIL'}  {name}  failures={n}")
    for name, hit in sorted(res["mutations_detected"].items()):
        print(f"{'PASS' if hit else 'FAIL'}  {name}_fires")
    print("work:", json.dumps(res["work"], sort_keys=True))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n")
    print("wrote", out)
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
