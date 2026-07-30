#!/usr/bin/env python3
"""Exact normal-form and selected-frame audit for every cyclic base row."""
from __future__ import annotations

import argparse
import itertools
import json
import math
import signal
from collections import Counter
from fractions import Fraction
from pathlib import Path

import cyclic_wrap_census as cyc

FULL_CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, 1]


def strip_int(value: int) -> tuple[int, int, int]:
    assert value
    v2 = v3 = 0
    while value % 2 == 0:
        value //= 2
        v2 += 1
    while value % 3 == 0:
        value //= 3
        v3 += 1
    return value, v2, v3


def scale_term(term: tuple[int, int, int], scale: int) -> tuple[int, int, int]:
    coefficient, v2, v3 = term
    stripped, add2, add3 = strip_int(coefficient * scale)
    return stripped, v2 + add2, v3 + add3


def single_term(heights, q: int, site: int, sign: int) -> tuple[int, int, int]:
    return (
        1 if sign > 0 else -1,
        heights[site] if sign > 0 else heights[site] - 1,
        q - site - 1,
    )


def pair_term(word, heights, q: int, start: int, signs: tuple[int, int]) -> tuple[int, int, int]:
    d0, d1 = signs
    a = 2 if d0 > 0 else -1
    b = 2 if d1 > 0 else -1
    raw = 3 * a + (1 << word[start]) * b
    coefficient, add2, add3 = strip_int(raw)
    assert add3 == 0
    return coefficient, heights[start] - 1 + add2, q - start - 2


def lcm_denominators(*values: Fraction) -> int:
    result = 1
    for value in values:
        result = math.lcm(result, value.denominator)
    return result


def normal_form(j, r, singleton, signs, heights):
    """Return multiplier, head coefficient, and two (site, kind, term) rows."""
    word = cyc.WORDS[j]
    q = len(word)
    r1 = (r + 1) % q
    d_r, d_r1, d_t = signs
    seams = (r, r1, singleton)
    assert len(set(seams)) == 3

    if 0 not in seams:
        # Ordinary fixed-cut (including the extra r=q-2 edge row).
        pair = pair_term(word, heights, q, r, (d_r, d_r1))
        single = single_term(heights, q, singleton, d_t)
        return 1, 1, [(r, "pair", pair), (singleton, "single", single)]

    if singleton == 0:
        # Seam zero is the singleton.  The two internal pair terms still
        # coalesce; clear the possible factor 1/2.
        s = Fraction(1, 2) if d_t > 0 else Fraction(2)
        L = lcm_denominators(s, 1 - s)
        head = int(L * s)
        boundary = scale_term((1, 0, q - 1), int(L * (1 - s)))
        pair = scale_term(pair_term(word, heights, q, r, (d_r, d_r1)), head)
        return L, head, [(0, "single0", boundary), (r, "pair", pair)]

    if r == 0:
        # Pair (0,1): group the seam-zero tail rescaling with seam 1.
        d0, d1 = d_r, d_r1
        s = Fraction(1, 2) if d0 > 0 else Fraction(2)
        pair_coefficient = 3 * (1 - s) + s * (1 << word[0]) * (Fraction(2) ** d1 - 1)
        L = lcm_denominators(s, pair_coefficient)
        head = int(L * s)
        pair = scale_term((1, 0, q - 2), int(L * pair_coefficient))
        single = scale_term(single_term(heights, q, singleton, d_t), head)
        return L, head, [(0, "pair01", pair), (singleton, "single", single)]

    assert r == q - 1 and r1 == 0
    # Pair (q-1,0): multiply by 3, replace 3^q by 2^p, and coalesce
    # against the q-1 seam term.
    d_last, d0 = d_r, d_r1
    s = Fraction(1, 2) if d0 > 0 else Fraction(2)
    pair_coefficient = (
        (1 - s) * (1 << word[q - 1])
        + 3 * s * (Fraction(2) ** d_last - 1)
    )
    L = lcm_denominators(s, pair_coefficient)
    head = int(3 * L * s)
    pair = scale_term((1, heights[q - 1], 0), int(L * pair_coefficient))
    single = scale_term(single_term(heights, q, singleton, d_t), head)
    return 3 * L, head, [(singleton, "single", single), (q - 1, "pair_last0", pair)]


def term_value(term):
    coefficient, v2, v3 = term
    return coefficient * (1 << v2) * 3**v3


def normalized_frame(j, head_coefficient, early, late, shifts):
    p, q = cyc.CONV[j]
    pp, qp = cyc.CONV[j - 1]
    U = (1 << pp) - 3**qp
    raw = [(head_coefficient * ((-1) ** j), p + pp - 2, 0)]
    raw.extend(
        [
            (early[0] * U, early[1] + shifts[0] * p, early[2] - shifts[0] * q),
            (late[0] * U, late[1] + shifts[1] * p, late[2] - shifts[1] * q),
        ]
    )
    min2 = min(v2 for _, v2, _ in raw)
    min3 = min(v3 for _, _, v3 in raw)
    return sum(c * (1 << (v2 - min2)) * 3 ** (v3 - min3) for c, v2, v3 in raw)


def min_power3_exponent_at_least(n):
    exponent, value = 0, 1
    while value < n:
        value *= 3
        exponent += 1
    return exponent


def p3_gt(exponent, n):
    return exponent >= 0 and exponent >= min_power3_exponent_at_least(n + 1)


def level(j: int, direct_limit: int):
    p, q = cyc.CONV[j]
    pp, qp = cyc.CONV[j - 1]
    qnext = cyc.CONV[j + 1][1]
    word = cyc.WORDS[j]
    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    D = (1 << p) - 3**q
    modulus = abs(D)
    U = (1 << pp) - 3**qp
    A = p + pp - 2
    base = cyc.rho(word)
    base0 = 3 ** (q - 1)
    inv2 = pow(2, -1, modulus)
    term_mod = [
        ((1 << heights[i]) * pow(3, q - 1 - i, modulus)) % modulus
        for i in range(q)
    ]

    assert 3 ** (q - 2 * qp - 20) >= qnext**3
    counts = Counter()
    examples = []
    direct_checks = 0
    direct_by_case = Counter()
    valid_by_case = Counter()
    minimum_per_present_case = 100
    for r in range(q):
        r1 = (r + 1) % q
        excluded = {(r - 1) % q, r, r1, (r + 2) % q}
        for singleton in range(q):
            if singleton in excluded:
                continue
            seams = (r, r1, singleton)
            for signs in itertools.product((1, -1), repeat=3):
                delta = Counter()
                for seam, sign in zip(seams, signs):
                    delta[(seam - 1) % q] += sign
                    delta[seam] -= sign
                if any(word[index] + change <= 0 for index, change in delta.items()):
                    continue
                counts["valid"] += 1

                multiplier, head, located = normal_form(j, r, singleton, signs, heights)
                located.sort(key=lambda row: row[0])
                (early_site, early_kind, early), (late_site, late_kind, late) = located
                gap = late_site - early_site
                assert 0 <= early_site < late_site <= q - 1
                assert early[1] < late[1] and early[2] > late[2]
                assert abs(head) <= 6
                for site, _kind, term in located:
                    coefficient, v2, v3 = term
                    u = v2 - heights[site]
                    d = q - site - v3
                    assert abs(coefficient) in (1, 5, 7)
                    assert -1 <= u <= 2
                    assert 0 <= d <= 2

                # Constant-time exact residue of rho(w').
                seam_signs = dict(zip(seams, signs))
                case_name = (
                    "absent"
                    if 0 not in seam_signs
                    else "singleton0"
                    if singleton == 0
                    else "pair01"
                    if r == 0
                    else "pair_last0"
                )
                valid_by_case[case_name] += 1
                d0 = seam_signs.get(0, 0)
                scale = {0: 1, 1: inv2, -1: 2}[d0]
                rho_residue = (base0 + scale * (base - base0)) % modulus
                for seam, sign in seam_signs.items():
                    if seam == 0:
                        continue
                    factor = 1 if sign > 0 else -inv2
                    rho_residue = (rho_residue + scale * term_mod[seam] * factor) % modulus

                C = head * ((-1) ** j) * (1 << A) + U * (
                    term_value(early) + term_value(late)
                )
                assert (C - multiplier * rho_residue * U) % modulus == 0
                counts[f"normal_multiplier_{multiplier}"] += 1
                counts[f"head_{head}"] += 1

                regions = []
                if p3_gt(early_site - qp, 228 * qnext):
                    regions.append(("N", (0, 0)))
                if early[1] <= pp - 2:
                    if p3_gt(q - qp - gap, 596 * qnext):
                        regions.append(("H1", (1, 1)))
                else:
                    if p3_gt(q - late_site, 8568 * qnext):
                        regions.append(("H2", (1, 1)))
                if p3_gt(gap - qp, 1412 * qnext):
                    regions.append(("X", (1, 0)))
                assert regions, (j, r, singleton, signs, located)

                selected_name, shifts = regions[0]
                normalized = normalized_frame(j, head, early, late, shifts)
                assert 0 < abs(normalized) < modulus
                counts[f"selected_{selected_name}"] += 1
                for name, _ in regions:
                    counts[f"region_{name}"] += 1

                if (
                    direct_checks < direct_limit
                    or direct_by_case[case_name] < minimum_per_present_case
                ):
                    candidate = cyc.changed_word(word, seam_signs)
                    assert cyc.rho(candidate) % modulus == rho_residue
                    assert (C - multiplier * cyc.rho(candidate) * U) % modulus == 0
                    direct_checks += 1
                    direct_by_case[case_name] += 1
                if len(examples) < 12 and 0 in seam_signs:
                    examples.append(
                        {
                            "pair_start": r,
                            "singleton": singleton,
                            "signs": list(signs),
                            "multiplier": multiplier,
                            "head": head,
                            "early": [early_site, early_kind, list(early)],
                            "late": [late_site, late_kind, list(late)],
                            "regions": [name for name, _ in regions],
                            "selected": selected_name,
                        }
                    )
    assert direct_checks >= direct_limit, (j, direct_checks, direct_limit, dict(direct_by_case))
    assert set(direct_by_case) == set(valid_by_case)
    assert all(
        direct_by_case[name] >= min(minimum_per_present_case, valid)
        for name, valid in valid_by_case.items()
    )
    return {
        "j": j,
        "p": p,
        "q": q,
        "counts": dict(counts),
        "direct_checks": direct_checks,
        "direct_checks_by_case": dict(direct_by_case),
        "valid_rows_by_case": dict(valid_by_case),
        "examples": examples,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=360)
    parser.add_argument("--direct-checks-per-level", type=int, default=1000)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("alarm")))
    signal.alarm(args.timeout_seconds)
    args.out.mkdir(parents=True, exist_ok=True)

    assert 3**13 > 596 * 1412
    assert 3**20 > 8568 * 228 * 1412
    full_conv = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for digit in FULL_CF:
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        full_conv.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    corridor_table = []
    for j in range(7, 21):
        q = full_conv[j][1]
        qp = full_conv[j - 1][1]
        qnext = full_conv[j + 1][1]
        exponent = q - 2 * qp - 20
        needed = min_power3_exponent_at_least(qnext**3)
        corridor_table.append(
            {
                "j": j,
                "a_j": FULL_CF[j],
                "margin": q - 2 * qp,
                "lhs_exponent": exponent,
                "rhs_ceil_log3": needed,
                "corridor20": exponent >= needed,
            }
        )
    failures = [row["j"] for row in corridor_table if not row["corridor20"]]
    assert failures == [12, 13, 15, 18, 19]
    rows = [level(j, args.direct_checks_per_level) for j in (7, 8)]
    expected = [171_274, 814_892]
    assert [row["counts"]["valid"] for row in rows] == expected
    result = {
        "arithmetic": "exact integers/Fraction; no float",
        "corridor": "q-2q' >= 3 log_3(qnext)+20",
        "region_multipliers": {"N": 228, "H1": 596, "H2": 8568, "X": 1412},
        "cover_checks": {
            "H1": {"3^13": 3**13, "596*1412": 596 * 1412},
            "H2": {"3^20": 3**20, "8568*228*1412": 8568 * 228 * 1412},
        },
        "corridor_table": corridor_table,
        "corridor_failure_levels": failures,
        "rows": rows,
        "total_valid": sum(row["counts"]["valid"] for row in rows),
    }
    (args.out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": expected,
                "total": result["total_valid"],
                "cover_checks": result["cover_checks"],
                "selected": [
                    {
                        key: value
                        for key, value in row["counts"].items()
                        if key.startswith("selected_")
                    }
                    for row in rows
                ],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
