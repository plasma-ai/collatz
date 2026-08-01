#!/usr/bin/env python3
"""Forward-absolute oracle for the two pages in the WELDLOT audit.

This intentionally does not import the author's evidence.  It follows the
shortcut orbit to the first 1, stores the absolute anchor scores, and takes an
explicit suffix maximum of that list.  In particular it does not propagate the
author's backward D3 recursion, use a run-sequence recursion, use the native C
sweep, or carry reverse-search registers.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from math import comb


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def v2(n: int) -> int:
    require(n > 0, "v2 requires a positive integer")
    return (n & -n).bit_length() - 1


def T(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def anchors(seed: int, cap: int = 2_000_000) -> list[dict[str, int | bool]]:
    """Compute anchor rows by an explicit absolute-score suffix scan."""
    require(seed > 0, "seed must be positive")
    x = seed
    previous_odd = False
    rows: list[dict[str, int | bool]] = []
    clock = 0
    while True:
        odd = bool(x & 1)
        if odd and (clock == 0 or not previous_odd):
            depth = v2(x + 1)
            rows.append(
                {
                    "r": clock,
                    "d": depth,
                    "e": clock + depth,
                    "score": 3 * depth - 2 * clock,
                }
            )
        if x == 1:
            break
        previous_odd = odd
        x = T(x)
        clock += 1
        require(clock <= cap, f"orbit cap reached for {seed}")

    # After the first terminal 1, the next anchor is the same value two clocks
    # later.  Its absolute score initializes the strict suffix beyond the rows.
    suffix = 3 - 2 * (clock + 2)
    for row in reversed(rows):
        score = int(row["score"])
        row["pd"] = score >= suffix
        row["Q"] = max(0, suffix + 2 * int(row["e"]))
        suffix = max(score, suffix)
    return rows


def prefix(rows: list[dict[str, int | bool]], V: int) -> list[dict[str, int | bool]]:
    out = []
    for row in rows:
        if not row["pd"]:
            continue
        if int(row["Q"]) <= V:
            break
        out.append(row)
    return out


def max_threshold(seed: int, rows: list[dict[str, int | bool]]) -> tuple[int | None, int | None]:
    tape = seed.bit_length()
    least_q: int | None = None
    seen_post = 0
    pd_index = 0
    for row in rows:
        if not row["pd"]:
            continue
        pd_index += 1
        q = int(row["Q"])
        if q <= 0:
            return None, None
        least_q = q if least_q is None else min(least_q, q)
        if int(row["r"]) >= tape:
            seen_post += 1
            if seen_post == 2:
                return least_q - 1, pd_index
    return None, None


def first_pd(rows: list[dict[str, int | bool]]) -> dict[str, int | bool]:
    return next(row for row in rows if row["pd"])


def census(limit: int) -> dict[str, object]:
    require(limit >= 3_000_000, "the independent census must cover [1,3000000)")
    fpt = 0
    fpt_witness = 0
    placement_at_second_post_v0: Counter[int] = Counter()
    actual_prefix_v0: Counter[int] = Counter()
    actual_prefix_at_max: Counter[int] = Counter()
    prefix_lengths_pairs: Counter[int] = Counter()
    prefix_lengths_nonfpt_pairs: Counter[int] = Counter()
    least: dict[int, int] = {}
    witness_pairs = 0
    dl_u_violations: list[tuple[int, int, str]] = []
    fpt_prefix_violations: list[tuple[int, int, int]] = []

    for seed in range(1, limit, 2):
        rows = anchors(seed)
        fp = first_pd(rows)
        is_fpt = int(fp["r"]) >= seed.bit_length()
        pre0 = prefix(rows, 0)
        post_positions0 = [
            i + 1 for i, row in enumerate(pre0)
            if int(row["r"]) >= seed.bit_length()
        ]
        if len(post_positions0) >= 2:
            placement_at_second_post_v0[post_positions0[1]] += 1
            actual_prefix_v0[len(pre0)] += 1
        top, plen = max_threshold(seed, rows)
        if is_fpt:
            fpt += 1
            if top is not None and top >= 1:
                fpt_witness += 1
        if top is None or top < 1:
            continue
        require(plen is not None, "witness has no prefix length")
        actual_prefix_at_max[len(prefix(rows, top))] += 1
        for V in range(1, top + 1):
            witness_pairs += 1
            least.setdefault(V, seed)
            pre = prefix(rows, V)
            if is_fpt and len(pre) != 2:
                fpt_prefix_violations.append((seed, V, len(pre)))
            prefix_lengths_pairs[len(pre)] += 1
            if not is_fpt:
                prefix_lengths_nonfpt_pairs[len(pre)] += 1
            post = [r for r in pre if int(r["r"]) >= seed.bit_length()]
            require(len(post) >= 2, "max-threshold classifier disagrees with prefix")
            p, pp = post[:2]
            pd_rows = [r for r in rows if r["pd"]]
            idx = pd_rows.index(p)
            if idx + 1 >= len(pd_rows) or pd_rows[idx + 1] is not pp:
                dl_u_violations.append((seed, V, "not consecutive"))
                continue
            tau = int(pp["r"]) - int(p["r"]) - int(p["d"])
            bound = (V + 5) // 5 + 1 + (V + 5) // 3
            clauses = [
                int(p["Q"]) <= 5 * int(p["d"]),
                int(p["d"]) >= (V + 5) // 5,
                int(pp["d"]) >= (V + 5) // 3,
                tau >= 1,
                int(p["Q"]) == 3 * int(pp["d"]) - 2 * tau,
                int(pp["r"]) + int(pp["d"]) - seed.bit_length() >= bound,
            ]
            if not all(clauses):
                dl_u_violations.append((seed, V, "clause"))

    return {
        "limit": limit,
        "fpt": fpt,
        "fpt_witness": fpt_witness,
        "placement_at_second_post_v0": dict(sorted(placement_at_second_post_v0.items())),
        "actual_prefix_v0": dict(sorted(actual_prefix_v0.items())),
        "actual_prefix_at_max": dict(sorted(actual_prefix_at_max.items())),
        "prefix_lengths_pairs": dict(sorted(prefix_lengths_pairs.items())),
        "prefix_lengths_nonfpt_pairs": dict(sorted(prefix_lengths_nonfpt_pairs.items())),
        "least": least,
        "witness_pairs": witness_pairs,
        "dl_u_violations": dl_u_violations,
        "fpt_prefix_violations": fpt_prefix_violations,
    }


def check_named_orbits() -> None:
    expected = {
        655_961: {"non_pd": [0, 2, 15, 17]},
        7_429_887: {"non_pd": [24]},
    }
    for seed, want in expected.items():
        rows = anchors(seed)
        non_pd = [int(r["r"]) for r in rows if not r["pd"]]
        require(all(r in non_pd for r in want["non_pd"]), f"non-pd clocks changed at {seed}")
        print(f"named seed={seed} required_non_pd={want['non_pd']} all_non_pd={non_pd}")

    # Failing input for the rooted page's "unconditionally" designed-chain
    # sentence.  The finite prefix has two (1^1 0) blocks, but the following
    # depth-five run changes the future maximum at both designed anchors.
    x = 737
    parity = []
    for _ in range(10):
        parity.append(x & 1)
        x = T(x)
    require(parity == [1, 0, 1, 0, 1, 1, 1, 1, 1, 0], "737 parity certificate")
    hijack = anchors(737)[:3]
    got_hijack = [(int(r["r"]), int(r["d"]), int(r["Q"]), bool(r["pd"])) for r in hijack]
    require(got_hijack == [(0, 1, 9, False), (2, 1, 13, False), (4, 5, 4, True)], "designed-chain hijack")
    require(any(int(r["Q"]) != 1 for r in hijack[:2]), "counterexample did not falsify Q=3D-2")
    hijack_N = [max(3 * int(r["d"]), int(r["Q"]) - 2 * int(r["d"])) for r in hijack[:2]]
    require(hijack_N == [7, 11], "designed-chain N values")
    print(f"COUNTEREXAMPLE designed_chain seed=737 prefix=1010111110 rows={got_hijack} N_first_two={hijack_N}")

    frontier = {
        30_877_535_909_344_329: (24, [[56, 9, 25], [66, 9, 25]]),
        1_023_186_548_584_017_913: (25, [[60, 10, 28], [71, 10, 28]]),
        116_243_230_214_582_271: (26, [[57, 11, 31], [69, 11, 31]]),
    }
    for seed, (V, want) in frontier.items():
        rows = anchors(seed)
        got = [
            [int(r["r"]), int(r["d"]), int(r["Q"])]
            for r in prefix(rows, V)
            if int(r["r"]) >= seed.bit_length()
        ][:2]
        require(got == want, f"rooted frontier mismatch at {seed}: {got}")
        print(f"rooted seed={seed} V={V} post={got}")

    n25 = anchors(1_023_186_548_584_017_913)
    require(prefix(n25, 26) == [], "n25 V=26 blocker did not fire")
    blocker25 = next(r for r in n25 if r["pd"] and int(r["Q"]) <= 26)
    require([blocker25[k] for k in ("r", "d", "Q")] == [33, 25, 26], "n25 blocker")
    n26 = anchors(116_243_230_214_582_271)
    require(all(len([r for r in prefix(n26, V) if int(r["r"]) >= 57]) >= 2 for V in range(1, 27)), "n26 threshold sweep")
    blocker26 = next(r for r in n26 if r["pd"] and int(r["Q"]) <= 27)
    require([blocker26[k] for k in ("r", "d", "Q")] == [0, 12, 27], "n26 blocker")

    low, high = anchors(29)[0], anchors(61)[0]
    require((int(low["d"]), int(low["score"]), int(low["Q"])) == (1, 3, 2), "29 fixture")
    require((int(high["d"]), int(high["score"]), int(high["Q"])) == (1, 3, 5), "61 fixture")
    print("blockers n25=(33,25,26) n26=(0,12,27); exit clearances 29/61=(2,5)")


def affine(seed: int, h: int) -> tuple[int, int, int]:
    x = seed
    odd = 0
    carry = 0
    for j in range(h):
        if x & 1:
            odd += 1
            carry = 3 * carry + (1 << j)
        x = T(x)
        require((1 << (j + 1)) * x == 3**odd * seed + carry, "affine identity")
    return x, odd, carry


def floor_log3(n: int) -> int:
    power = 1
    L = 0
    while 3 * power <= n:
        power *= 3
        L += 1
    require(power <= n < 3 * power, "floor log3")
    return L


def exact_certificates() -> None:
    for seed, h, expected in [
        (30_877_535_909_344_329, 56, (15_629_112_661_806_311_935, 41, 40)),
        (1_023_186_548_584_017_913, 60, (873_957_452_025_164_307_455, 44, 43)),
    ]:
        root, odd, carry = affine(seed, h)
        L = floor_log3(root)
        require((root, odd, L) == expected, f"K-path tuple changed for {seed}")
        require(carry > 0 and 3**odd > root and seed < 2**h, "K-path inequalities")
        print(f"K-path seed={seed} h={h} root={root} odd={odd} L={L} carry={carry}")

    root = 873_957_452_025_164_307_455
    require(3**43 <= root < 3**44, "root logarithm bracket")
    digits = {}
    for h in (68, 100, 300, 1900):
        b = sum(comb(h, j) for j in range(44))
        digits[h] = len(str(b))
    require(digits == {68: 21, 100: 30, 300: 53, 1900: 89}, "binomial digits")
    require(2**44 - 1 > 33_220, "minimum K-count boundary")

    least = [
        (1, 795), (2, 889), (3, 889), (4, 1915), (5, 1915), (6, 1915),
        (7, 33019), (8, 33019), (9, 213103), (10, 655961),
        (11, 7429887), (12, 7429887), (13, 173715739),
        (14, 173715739), (15, 504856617), (16, 11333377767),
        (17, 11333377767), (18, 11333377767), (19, 41308974939),
        (20, 41308974939), (21, 41308974939),
    ]
    pts = [(V, n.bit_length()) for V, n in least]
    k = len(pts)
    sx = sum(V for V, _ in pts)
    sy = sum(b for _, b in pts)
    sxx = sum(V * V for V, _ in pts)
    sxy = sum(V * b for V, b in pts)
    slope = Fraction(k * sxy - sx * sy, k * sxx - sx * sx)
    intercept = Fraction(sy, k) - slope * Fraction(sx, k)
    require(Fraction(155, 100) <= slope <= Fraction(165, 100), "seed-cost slope")
    print(f"seed_fit slope={slope} intercept={intercept} (exact Fractions)")
    print(f"pigeonhole_digits={digits} floor_log3_root=43")


def saturation() -> None:
    for N in (96, 128):
        for delta in (1, 3, 5):
            seed = (1 << N) - delta
            rows = anchors(seed)
            fp = first_pd(rows)
            # FACT A becomes an exact list statement: the first suffix record is
            # the earliest row attaining the maximum absolute anchor score.
            maximum = max(int(r["score"]) for r in rows)
            earliest = next(r for r in rows if int(r["score"]) == maximum)
            require(fp is earliest, f"FACT A failed at saturation seed {seed}")
            # Independent run-sequence identity from adjacent absolute rows.
            for left, right in zip(rows, rows[1:]):
                gap = int(right["r"]) - int(left["r"]) - int(left["d"])
                require(gap >= 1, "run gap")
            print(
                f"saturation N={N} delta={delta} anchors={len(rows)} "
                f"first_pd=({fp['r']},{fp['d']},{fp['Q']}) "
                f"record_post_tape={int(fp['r']) >= seed.bit_length()}"
            )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--census-limit", type=int, default=3_000_000)
    parser.add_argument("--skip-census", action="store_true")
    parser.add_argument("--accept-bad-census", action="store_true")
    parser.add_argument("--require-page-census", action="store_true")
    args = parser.parse_args()

    check_named_orbits()
    exact_certificates()
    saturation()
    if not args.skip_census:
        got = census(args.census_limit)
        expected_prefix = {
            3: 2452, 4: 11662, 5: 25016, 6: 30899, 7: 25602,
            8: 14726, 9: 5995, 10: 1657, 11: 249, 12: 25,
        }
        expected_fpt = 17 if args.accept_bad_census else 16
        require(got["fpt"] == expected_fpt, f"FPT count: {got['fpt']}")
        require(got["fpt_witness"] == 7, f"FPT witness count: {got['fpt_witness']}")
        census_candidates = {
            "actual_prefix_at_V0": got["actual_prefix_v0"],
            "actual_prefix_at_max_positive_threshold": got["actual_prefix_at_max"],
            "all_positive_seed_threshold_pairs": got["prefix_lengths_pairs"],
            "non_FPT_positive_seed_threshold_pairs": got["prefix_lengths_nonfpt_pairs"],
        }
        page_census_matches = [name for name, value in census_candidates.items() if value == expected_prefix]
        if args.require_page_census:
            require(page_census_matches, f"page census matches no standard inventory: {census_candidates}")
        require(not got["dl_u_violations"], f"DL-U violations: {got['dl_u_violations'][:3]}")
        require(
            (775_835, 1, 3) in got["fpt_prefix_violations"],
            f"pinned record-post-tape counterexample disappeared: {got['fpt_prefix_violations'][:3]}",
        )
        expected_least = {
            1: 795, 2: 889, 3: 889, 4: 1915, 5: 1915, 6: 1915,
            7: 33019, 8: 33019, 9: 213103, 10: 655961,
        }
        require({k: got["least"][k] for k in expected_least} == expected_least, "least witnesses below census ceiling")
        print(
            f"census odd=[1,{args.census_limit}) fpt={got['fpt']} "
            f"fpt_witness={got['fpt_witness']} pair_prefix={got['prefix_lengths_pairs']} "
            f"nonfpt_pair_prefix={got['prefix_lengths_nonfpt_pairs']} "
            f"pairs={got['witness_pairs']} least_1_10={expected_least}"
        )
        print(
            "FINDING page_prefix_census_matches="
            f"{page_census_matches} actual_V0={got['actual_prefix_v0']} "
            f"actual_at_max={got['actual_prefix_at_max']}"
        )
        print(f"FINDING FPT_actual_prefix_violations={got['fpt_prefix_violations']}")
        placement = dict(got["placement_at_second_post_v0"])
        placement_without_fpt = {k: v for k, v in placement.items() if k != 2}
        require(placement.get(2) == 7, f"record-post placement bin changed: {placement}")
        require(
            placement_without_fpt == expected_prefix,
            f"page table no longer equals truncated second-post placement: {placement}",
        )
        print(
            "DIAGNOSIS second_post_placement_V0="
            f"{placement} page_equals_placement_without_length2="
            f"{placement_without_fpt == expected_prefix}"
        )
    print("RESULT PASS: forward-absolute WELDLOT reproduction")


if __name__ == "__main__":
    main()
