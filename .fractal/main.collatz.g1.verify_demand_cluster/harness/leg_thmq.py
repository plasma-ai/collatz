#!/usr/bin/env python3
"""Exact disjoint attack on THEOREM Q and its corollary.

The author's proof counts windows by a three-case classification.  The main
reproduction here builds the word from exact power comparisons and directly
censuses substrings.  Separate exact checks audit Q1--Q3 and the summation
constant.  No floating point or external package is used.
"""

from __future__ import annotations

from fractions import Fraction


CHECKS = 0
FAILURES = 0


def check(name: str, condition: bool, detail: object = "") -> None:
    global CHECKS, FAILURES
    CHECKS += 1
    if not condition:
        FAILURES += 1
    print(("PASS " if condition else "FAIL ") + name +
          (f" -- {detail}" if detail != "" else ""))


def ceil_ratio(num: int, den: int) -> int:
    return (num + den - 1) // den


def base_recovery(j: int) -> int:
    """D_j: least d with 3^d >= 2^(j+d), exact."""
    lo, hi = 1, max(2, ceil_ratio(12 * j, 7) + 1)
    while 3**hi < 2**(j + hi):
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if 3**mid >= 2**(j + mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def least_recovery(a: int, b: int, initial_hi: int) -> int:
    """Least d>=1 with 3^(a+d)>=2^(b+d), by exact binary search."""
    lo, hi = 1, max(1, initial_hi)
    while 3**(a + hi) < 2**(b + hi):
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if 3**(a + mid) >= 2**(b + mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def build_word(max_stage: int) -> tuple[
    bytes,
    dict[int, list[int]],
    dict[int, int],
    dict[int, int],
    dict[int, list[tuple[int, bool, int]]],
]:
    word = bytearray([1])
    a = b = 1  # P=3^a/2^b after the initial 1.
    t3, t2 = 3, 2
    choices: dict[int, list[int]] = {}
    stage_start = {4: len(word)}
    stage_end: dict[int, int] = {}
    cycle_rows: dict[int, list[tuple[int, bool, int]]] = {}
    for j in range(4, max_stage + 1):
        if j not in stage_start:
            stage_start[j] = len(word)
        ds: list[int] = []
        rows: list[tuple[int, bool, int]] = []
        d_upper = base_recovery(j)
        for _ in range(j):
            # Arc membership is tested at the cycle-start coordinate, before
            # the zero run, by an exact power comparison.
            below_cut = t3 * 3**(d_upper - 1) < (t2 << (d_upper - 1 + j))
            word.extend(b"\x00" * j)
            b += j
            t2 <<= j
            d = max(1, d_upper - 2)
            while t3 * 3**d < (t2 << d):
                d += 1
            while d > 1 and t3 * 3**(d - 1) >= (t2 << (d - 1)):
                d -= 1
            # exact minimality
            if not (t3 * 3**d >= (t2 << d)):
                raise AssertionError((j, a, b, d))
            if d > 1 and t3 * 3**(d - 1) >= (t2 << (d - 1)):
                raise AssertionError(("nonminimal", j, a, b, d))
            word.extend(b"\x01" * d)
            a += d
            b += d
            t3 *= 3**d
            t2 <<= d
            ds.append(d)
            rows.append((d, below_cut, len(word)))
            # recovery band 1 <= P < 3/2
            if not (t3 >= t2 and 2 * t3 < 3 * t2):
                raise AssertionError(("band", j, a, b))
        choices[j] = ds
        cycle_rows[j] = rows
        stage_end[j] = len(word)
        stage_start[j + 1] = len(word)
    return bytes(word), choices, stage_start, stage_end, cycle_rows


def factor_count(word: bytes, k: int) -> int:
    return len({word[i:i + k] for i in range(len(word) - k + 1)})


def choice_windows(seq: list[int], m: int) -> int:
    return len({tuple(seq[i:i + m]) for i in range(len(seq) - m + 1)})


def shortcut_prefix(seed: int, length: int) -> bytes:
    x = seed
    out = bytearray()
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return bytes(out)


def main() -> int:
    max_stage = 96
    word, choices, starts, ends, cycles = build_word(max_stage)

    endpoint_ok = True
    q1_rows = []
    for j in range(4, max_stage + 1):
        d_j = base_recovery(j)
        values = set(choices[j])
        endpoint_ok &= values <= {d_j - 1, d_j}
        # Exact arc coding: d=D iff P_start*(3/2)^(D-1)<2^j.
        arc_ok = True
        for d, below_cut, _ in cycles[j]:
            arc_ok &= (d == d_j) == below_cut
        endpoint_ok &= arc_ok
        if j in (4, 20, 50, 80, 96):
            q1_rows.append({"j": j, "D_j": d_j, "values": sorted(values),
                            "arc_code_exact": arc_ok})
    check(
        "Q1 recovery values and the two-arc cut agree by exact powers",
        endpoint_ok,
        q1_rows,
    )

    q2_ok = True
    q2_max: dict[int, int] = {}
    for m in (1, 2, 3, 4, 5, 8, 12):
        counts = []
        for j in range(max(4, m), max_stage + 1):
            d_j = base_recovery(j)
            binary = [d - (d_j - 1) for d in choices[j]]
            counts.append(choice_windows(binary, m))
        q2_max[m] = max(counts)
        q2_ok &= q2_max[m] <= 2 * m
    check("Q2 direct coding-word counts obey the 2m bound", q2_ok, q2_max)

    # Q3 cycle-length floor, checked in exact integer form
    # 3*(j+D_j-1) >= 8j-3.
    floor_rows = []
    floor_ok = True
    for j in range(4, 10_001):
        d_j = base_recovery(j)
        ok = 3 * (j + d_j - 1) >= 8 * j - 3
        floor_ok &= ok
        if j in (4, 8, 64, 1000, 10_000):
            floor_rows.append({"j": j, "D_j": d_j,
                               "slack": 3 * (j + d_j - 1) - (8 * j - 3)})
    check("Q3's (8/3)j-1 cycle-length floor is exact", floor_ok, floor_rows)

    # The height bound follows algebraically from the per-cycle geometric
    # increment <=2^j, P<3/2, and
    # S <= sum_{t<=j} t2^t <= j2^(j+1).  Check the displayed loose envelope
    # 3/2*(1+j2^(j+1)) <= j2^(j+3) as an integer inequality.
    height_algebra_ok = all(
        3 * (1 + j * (1 << (j + 1))) <= j * (1 << (j + 4))
        for j in range(4, 10_001)
    )
    check(
        "Q3 height envelope follows from the exact geometric carry budget",
        height_algebra_ok,
        {"inequality": "3(1+j*2^(j+1)) <= j*2^(j+4)", "j_range": "4..10000"},
    )

    # Actual stage starts independently dominate the summed floor.
    start_floor_ok = True
    start_rows = []
    lower = 1
    for j in range(4, max_stage + 1):
        if j > 4:
            jp = j - 1
            lower += jp * (Fraction(8, 3) * jp - 1)
        ok = Fraction(starts[j], 1) >= lower
        start_floor_ok &= ok
        if j in (4, 20, 50, 80, 96):
            start_rows.append({"j": j, "actual": starts[j],
                               "floor": str(lower), "ok": ok})
    check("actual stage starts satisfy the summed Q3 lower floor",
          start_floor_ok, start_rows)

    # Structurally disjoint reproduction: direct substrings on a prefix through
    # stage 80, then through stage 96.  Agreement confirms that the sampled
    # factor inventory has stabilized rather than ending at a prefix boundary.
    ks = [8, 12, 16, 24, 32, 48, 64]
    prefix80 = word[:ends[80]]
    p80 = {k: factor_count(prefix80, k) for k in ks}
    p96 = {k: factor_count(word, k) for k in ks}
    check(
        "direct window census is stable from stage 80 to stage 96",
        p80 == p96,
        {"stage80": p80, "stage96": p96},
    )
    check(
        "direct window census satisfies p_w(K)<=25K^2 on the sweep",
        all(p96[k] <= 25 * k * k for k in ks),
        {"p": p96, "ratios_num_over_K2": {k: (p96[k], k * k) for k in ks}},
    )

    # Audit the author's classification sum without trusting its prose
    # approximations.
    raw_bound_rows = []
    raw_ok = True
    for k in range(8, 2001):
        # Seven times the classification bound, kept integral.
        total7 = 7 * (2 * k + 2 + k * (k - 1))
        for j in range(4, k):
            m_j = ceil_ratio(3 * k, 8 * j - 3) + 2
            total7 += (38 * j + 14) * 2 * m_j
        raw_ok &= total7 < 175 * k * k
        if k in (8, 16, 64, 256, 2000):
            raw_bound_rows.append(
                {"K": k, "7*bound": total7, "7*(25K^2)": 175 * k * k}
            )
    check("the exact three-case numerical sum is below 25K^2", raw_ok,
          raw_bound_rows)

    # Uniform certificate for every K>=8:
    # total <= (1096/49)K^2+13K+2, and the gap to 25K^2 is
    # (129K^2-637K-98)/49.  It is positive at K=8 and its forward
    # difference 129(2K+1)-637 is then positive.
    base_gap = 129 * 8 * 8 - 637 * 8 - 98
    first_difference = 129 * (2 * 8 + 1) - 637
    check(
        "the 25K^2 summation constant has a uniform exact certificate",
        base_gap > 0 and first_difference > 0,
        {
            "upper_bound": "(1096/49)K^2+13K+2",
            "49*gap_at_K8": base_gap,
            "first_forward_difference": first_difference,
        },
    )

    # Corollary coefficient audit.  The intermediate decimal 1.04 is rounded
    # DOWN: (26/25)^3 < 9/8.  This displayed inequality is false.  The final
    # 3.05 coefficient is nevertheless repairable directly because
    # (225/8)^(1/3) < 61/20.
    one_point_zero_four_false = 8 * 26**3 < 9 * 25**3
    three_point_zero_five_safe = 225 * 20**3 < 8 * 61**3
    check(
        "FAILING INPUT detects the false 1.04 coefficient in the filed proof",
        one_point_zero_four_false,
        {
            "failing_input": "the exact decimal 1.04=26/25",
            "fact": "(26/25)^3 < 9/8, hence 1.04 < (9/8)^(1/3)",
            "repair": "use the direct 3.05 comparison",
        },
    )
    check(
        "the final 3.05 coefficient is independently safe after repair",
        three_point_zero_five_safe,
        {
            "exact_comparison": "225*20^3 < 8*61^3",
            "left": 225 * 20**3,
            "right": 8 * 61**3,
        },
    )

    # A genuinely failing numerical mutation for the direct-census leg.
    k = 64
    check(
        "wrong 0.7K^2 census bound is rejected",
        10 * p96[k] > 7 * k * k,
        {
            "failing_input": "K=64, replace 25 by 0.7",
            "p(64)": p96[k],
            "0.7K^2_num_over_10": 7 * k * k,
        },
    )

    # Standing boundary family: replacing the staged word by any of these
    # integer-orbit controls makes the word-identity check fail.
    greedy_prefix = word[:256]
    boundary_rows = []
    for exponent in (12, 16):
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            control = shortcut_prefix(seed, 256)
            boundary_rows.append(
                {"seed": f"2^{exponent}-{delta}",
                 "differs_from_greedy": control != greedy_prefix}
            )
    check(
        "standing boundary controls are rejected as substitutions for the witness",
        all(row["differs_from_greedy"] for row in boundary_rows),
        {
            "rows": boundary_rows,
            "failing_input": "replace the greedy witness by the 2^16-3 orbit word",
        },
    )

    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
