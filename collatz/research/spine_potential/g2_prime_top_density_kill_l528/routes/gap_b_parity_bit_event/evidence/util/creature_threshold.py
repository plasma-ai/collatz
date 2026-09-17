#!/usr/bin/env python3
"""CONVERGE: the creature/twin geometry of GAP B's p* threshold, exactly.

Three exact facts, all in the route's own gap-one block coordinates.

F1  The C_8 creature's word is low-lift but NOT gap-one: cyclically it has one
    even run of length 2 and eight of length 1.  In BLOCK coordinates it is
    9 blocks with 8 of depth two, i.e. depth-two density 8/9 = 0.888..., which
    is ABOVE p* = 0.70951.  It is subcritical only because its mean gap is
    10/9 > 1.  The number 17/27 is the ODD-LETTER density D/N (compared against
    1/log2 3 = 0.630930), not the depth-two block density.

F2  The general criticality surface for low-lift words with mean gap gbar is
        A = 3^D / 2^N > 1   <=>   p > gbar/(log2 3 - 1) - 1,
    which at gbar = 1 is exactly p*.  The creature's threshold at gbar = 10/9
    is 0.899456, against its own 8/9 = 0.8888...: subcritical by 0.010567.

F3  (corollary of the BANKED L268(a), tier 1, cited never re-proved)
    For c > 0, every positive cycle of T_c satisfies sign(2^E - 3^r) = sign(c),
    hence 2^N > 3^D, hence -- ON GAP-ONE WORDS -- depth-two density < p*
    STRICTLY.  Conversely every gap-one low-lift word with 2^N > 3^D IS
    realized by a positive c > 0 creature (take c = 2^N - 3^D, which is odd and
    positive and trivially divides c*R).  So the plus-lane gap-one creature
    family fills the whole subcritical region and p* is exactly its supremum,
    not attained.  A density kill at threshold p* is creature-safe; a kill at
    any threshold p* - eps is creature-REFUTED.  The twin (c < 0) has positive
    gap-one cycles ABOVE p* -- 5 -> 7 -> 10 -> 5 is one block of depth two,
    density 1 -- so the sign of c must be spent.

Exact integer / Fraction arithmetic only.
"""

from __future__ import annotations

import argparse
import json
import re
from fractions import Fraction
from math import log2
from pathlib import Path

STAMP = "126.2"
# p* = (2 - log2 3)/(log2 3 - 1) as an exact predicate: p > p* <=> 3^{(1+p)b} > 2^{(2+p)b}
P_STAR_DECIMAL = "0.7095112913514547"  # for reporting only; all tests are exact


def affine_shortcut(x: int, c: int) -> int:
    return (3 * x + c) // 2 if x & 1 else x // 2


def cyclic_runs(word: str) -> tuple[list[int], list[int]]:
    """Odd-run lengths and even-run lengths of the word read CYCLICALLY."""
    # rotate so the word starts at a 1 whose predecessor is a 0
    n = len(word)
    start = next(i for i in range(n) if word[i] == "1" and word[i - 1] == "0")
    rot = word[start:] + word[:start]
    odd_runs = [len(r) for r in re.findall(r"1+", rot)]
    even_runs = [len(r) for r in re.findall(r"0+", rot)]
    return odd_runs, even_runs


def creature_geometry() -> dict:
    c = 5077565
    assert (1 << 27) - 3**17 == c
    start = 2273747284
    x, bits = start, []
    for _ in range(27):
        bits.append(x & 1)
        x = affine_shortcut(x, c)
    assert x == start, "creature does not close"
    word = "".join(map(str, bits))
    odd_runs, even_runs = cyclic_runs(word)
    D, N = sum(bits), len(bits)
    assert D == 17 and N == 27
    assert sum(odd_runs) == D and sum(even_runs) == N - D
    assert max(odd_runs) <= 2, "not low-lift"
    blocks = len(odd_runs)
    twos = odd_runs.count(2)
    gbar = Fraction(sum(even_runs), blocks)
    p = Fraction(twos, blocks)
    # exact criticality: A > 1 iff 3^D > 2^N
    subcritical = 3**D < (1 << N)
    # exact threshold at this gbar: p > gbar/(log2 3 - 1) - 1  <=>
    #   (1+p)*log2 3 > 1 + p + gbar  <=>  3^{(1+p)b} > 2^{(1+p+gbar)b}, and
    # (1+p)*b = D while (1+p+gbar)*b = N, so the surface IS 3^D vs 2^N.
    assert (3**D > (1 << N)) is (not subcritical)
    return {
        "affine_c": c,
        "identity": f"2^27 - 3^17 = {(1 << 27) - 3**17}",
        "start": start,
        "parity_word": word,
        "cyclic_odd_runs": odd_runs,
        "cyclic_even_runs": even_runs,
        "gap_one": set(even_runs) == {1},
        "blocks": blocks,
        "depth2_blocks": twos,
        "depth2_density_num_den": [twos, blocks],
        "depth2_density_decimal": float(p),
        "mean_gap_num_den": [gbar.numerator, gbar.denominator],
        "odd_letter_density_num_den": [D, N],
        "odd_letter_density_decimal": D / N,
        "A_num_den": [3**D, 1 << N],
        "subcritical_3^D_lt_2^N": subcritical,
        "note": (
            "low-lift but NOT gap-one: one cyclic even run has length 2. "
            "depth-two BLOCK density is 8/9 = 0.8888... > p*; the word is "
            "subcritical only because its mean gap exceeds 1. 17/27 is the "
            "odd-letter density, compared against 1/log2 3, not against p*."
        ),
    }


def syracuse_word_from_blocks(depths: list[int]) -> list[int]:
    """A gap-one depth-d block is the Syracuse letters (1,)*(d-1) + (2,)."""
    out: list[int] = []
    for d in depths:
        out.extend([1] * (d - 1))
        out.append(2)
    return out


def L268_R(word: list[int]) -> int:
    """R(W) = sum_{i<r} 3^{r-1-i} 2^{A_i}, A_i = a_1+...+a_i, A_0 = 0."""
    r = len(word)
    R, A = 0, 0
    for i in range(r):
        R += 3 ** (r - 1 - i) * (1 << A)
        A += word[i]
    return R


def build_gap_one_creature(depths: list[int]) -> dict | None:
    """L268(a) forward direction with c = d(W): does the cycle materialize?"""
    syr = syracuse_word_from_blocks(depths)
    r, E = len(syr), sum(syr)
    d = (1 << E) - 3**r
    if d <= 0:
        return None  # supercritical: no c > 0 positive cycle exists (L268(a))
    R = L268_R(syr)
    c = d  # odd and positive; |d| divides |c| R trivially
    assert c % 2 == 1
    x0 = c * R // d
    assert x0 * d == c * R
    # verify literally: x0 must follow the shortcut word and close
    x, bits = x0, []
    for _ in range(E):
        bits.append(x & 1)
        x = affine_shortcut(x, c)
    want: list[int] = []
    for dd in depths:
        want.extend([1] * dd)
        want.append(0)
    if x != x0 or bits != want:
        return None
    blocks = len(depths)
    twos = depths.count(2)
    return {
        "blocks": blocks,
        "depth2_blocks": twos,
        "depth2_density_num_den": [twos, blocks],
        "depth2_density_decimal": twos / blocks,
        "affine_c": c,
        "affine_c_bits": c.bit_length(),
        "cycle_start": x0,
        "cycle_start_bits": x0.bit_length(),
        "N": E,
        "D": r,
        "gap_one": True,
        "low_lift": max(depths) <= 2,
        "subcritical_2^N_gt_3^D": (1 << E) > 3**r,
    }


def approach_p_star(max_blocks: int = 60) -> dict:
    """Push gap-one c>0 creatures as close to p* from below as we can."""
    best: dict | None = None
    rows = []
    # for each block count b, take the largest depth-two count with 2^N > 3^D
    for b in range(1, max_blocks + 1):
        for twos in range(b, -1, -1):
            D, N = b + twos, 2 * b + twos
            if (1 << N) <= 3**D:
                continue  # supercritical -> excluded by L268(a) for c>0
            # a concrete word with this profile: twos first, then ones
            depths = [2] * twos + [1] * (b - twos)
            got = build_gap_one_creature(depths)
            if got is None:
                # try a spread-out arrangement before giving up on this profile
                alt = []
                for i in range(b):
                    alt.append(2 if (i * twos) % b < twos else 1)
                if alt.count(2) == twos:
                    got = build_gap_one_creature(alt)
            if got is None:
                break
            rows.append(got)
            if best is None or got["depth2_density_decimal"] > best["depth2_density_decimal"]:
                best = got
            break
    return {
        "p_star_decimal": P_STAR_DECIMAL,
        "highest_density_gap_one_plus_creature": best,
        "count": len(rows),
        "sample": rows[-8:],
        "all_strictly_below_p_star": all(
            (1 << (2 * r["blocks"] + r["depth2_blocks"])) > 3 ** (r["blocks"] + r["depth2_blocks"])
            for r in rows
        ),
    }


def twin_gap_one_supercritical() -> dict:
    """The twin's realized 5 -> 7 -> 10 -> 5 is gap-one with density 1 > p*."""
    x, bits = 5, []
    seen = [5]
    for _ in range(3):
        bits.append(x & 1)
        x = affine_shortcut(x, -1)
        seen.append(x)
    assert x == 5 and seen == [5, 7, 10, 5]
    assert bits == [1, 1, 0]
    odd_runs, even_runs = cyclic_runs("110")
    return {
        "affine_c": -1,
        "cycle": seen,
        "parity_word": "110",
        "cyclic_odd_runs": odd_runs,
        "cyclic_even_runs": even_runs,
        "gap_one": set(even_runs) == {1},
        "blocks": 1,
        "depth2_blocks": 1,
        "depth2_density_num_den": [1, 1],
        "supercritical_3^D_gt_2^N": 3**2 > (1 << 3),
        "note": (
            "a POSITIVE gap-one low-lift cycle at depth-two density 1 > p*, on "
            "the twin lane. Any p*-threshold density kill must spend sign(c): "
            "L268(a) forbids this on the plus lane and permits it on the twin."
        ),
    }


def entropy_accounting() -> dict:
    """The first-moment margin, recorded as the HEURISTIC it is (fence-illegal
    as a proof step: it is an aggregate count over words)."""
    # H(p*) with p* = (2-log2 3)/(log2 3 - 1); computed in floats for reporting
    from math import log2

    l3 = log2(3)
    ps = (2 - l3) / (l3 - 1)
    H = -ps * log2(ps) - (1 - ps) * log2(1 - ps)
    return {
        "p_star": ps,
        "binary_entropy_at_p_star": H,
        "first_moment_exponent_per_block": 1 - H,
        "reading": (
            "words of length k with depth-two density >= p* number about "
            "2^{H(p*) k}; the all-odd constraint s_j = 0 is one bit per block "
            "and is observed BALANCED in the tree (see census law counts), so "
            "the first-moment count of high-density all-odd words decays like "
            "2^{-(1-H(p*)) k}. This is why the density form is expected true "
            "with a wide margin AND why no fence-legal instrument reaches it: "
            "the only known route is exactly the aggregate count the bar's "
            "clause 2 forbids."
        ),
        "status": "HEURISTIC / aggregate count -- fence-illegal as a proof step",
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--max-blocks", type=int, default=60)
    args = ap.parse_args()

    payload = {
        "stamp": STAMP,
        "role": "CONVERGE: creature/twin geometry of the p* threshold",
        "F1_creature_geometry": creature_geometry(),
        "F2_criticality_surface": {
            "statement": "A = 3^D/2^N > 1  <=>  p > gbar/(log2 3 - 1) - 1",
            "exact_form": "the surface is 3^D vs 2^N; at gbar = 1 the threshold is p*",
            "gap_one_threshold_is_p_star": True,
            "creature_gbar_threshold_decimal": (10 / 9) / (log2(3) - 1) - 1,
            "creature_own_density_decimal": 8 / 9,
        },
        "F3_gap_one_plus_creatures": approach_p_star(args.max_blocks),
        "F3_twin": twin_gap_one_supercritical(),
        "entropy_accounting": entropy_accounting(),
        "result": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    g = payload["F1_creature_geometry"]
    f = payload["F3_gap_one_plus_creatures"]
    best = f["highest_density_gap_one_plus_creature"]
    e = payload["entropy_accounting"]
    print(
        "CREATURE THRESHOLD PASS: "
        f"creature gap_one={g['gap_one']} even_runs={g['cyclic_even_runs']} "
        f"blocks={g['blocks']} depth2={g['depth2_blocks']}/{g['blocks']}"
        f"={g['depth2_density_decimal']:.6f} (p*={float(P_STAR_DECIMAL):.6f}) "
        f"oddletter={g['odd_letter_density_num_den']} subcritical={g['subcritical_3^D_lt_2^N']} | "
        f"gap-one plus creatures found={f['count']} all_below_p_star={f['all_strictly_below_p_star']} "
        f"best={best['depth2_blocks']}/{best['blocks']}={best['depth2_density_decimal']:.6f} "
        f"c={best['affine_c_bits']}bits | twin density=1>p* | "
        f"first-moment exponent={e['first_moment_exponent_per_block']:.4f}/block"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
