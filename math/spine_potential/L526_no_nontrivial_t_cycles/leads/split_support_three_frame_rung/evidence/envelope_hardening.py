#!/usr/bin/env python3
"""Exact finite audit for the hardened N/H/X corridor envelope.

The accompanying REPORT.md gives the algebraic derivation.  This script checks
the rational CF input, every level comparison through j=20, the constant
arithmetic in the covering argument, and all 979,308 fixed-cut base rows at
j=7,8, including the frame selected by the hardened envelope.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import signal
from collections import Counter
from fractions import Fraction
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, 1]


def atanh_interval(denominator: int, terms: int) -> tuple[Fraction, Fraction]:
    """Bounds 2*atanh(1/denominator) by an exact positive-tail estimate."""
    x = Fraction(1, denominator)
    lo = 2 * sum((x ** (2 * k + 1)) / (2 * k + 1) for k in range(terms))
    tail = (
        2
        * x ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - x * x))
    )
    return lo, lo + tail


def alpha_interval(terms: int = 80) -> tuple[Fraction, Fraction]:
    # ln 2 = 2 atanh(1/3), ln(3/2) = 2 atanh(1/5),
    # so log_2 3 = 1 + ln(3/2)/ln 2.
    l2_lo, l2_hi = atanh_interval(3, terms)
    l32_lo, l32_hi = atanh_interval(5, terms)
    return 1 + l32_lo / l2_hi, 1 + l32_hi / l2_lo


def interval_cf(lo: Fraction, hi: Fraction, count: int) -> list[int]:
    out = []
    for _ in range(count):
        a = lo.numerator // lo.denominator
        b = hi.numerator // hi.denominator
        assert a == b
        out.append(a)
        lo0, hi0 = lo - a, hi - a
        assert 0 < lo0 <= hi0
        lo, hi = 1 / hi0, 1 / lo0
    return out


def convergents(digits: list[int]) -> list[tuple[int, int]]:
    out = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in digits:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


CONV = convergents(CF)
WORDS: list[tuple[int, ...]] = [(1,), (2,)]
for j in range(2, 9):
    WORDS.append(WORDS[j - 1] * CF[j] + WORDS[j - 2])


def rho(word: tuple[int, ...] | list[int]) -> int:
    value, two_power = 0, 1
    for letter in word:
        value = 3 * value + two_power
        two_power <<= letter
    return value


def valid(word: tuple[int, ...], seams: tuple[int, ...], signs: tuple[int, ...]) -> bool:
    delta: dict[int, int] = {}
    for seam, sign in zip(seams, signs):
        delta[seam - 1] = delta.get(seam - 1, 0) + sign
        delta[seam] = delta.get(seam, 0) - sign
    return all(word[i] + change > 0 for i, change in delta.items())


def moved(word: tuple[int, ...], seams: tuple[int, ...], signs: tuple[int, ...]) -> list[int]:
    result = list(word)
    for seam, sign in zip(seams, signs):
        result[seam - 1] += sign
        result[seam] -= sign
    return result


def strip(value: int) -> tuple[int, int, int]:
    v2 = v3 = 0
    while value % 2 == 0:
        value //= 2
        v2 += 1
    while value % 3 == 0:
        value //= 3
        v3 += 1
    return value, v2, v3


def term_value(term: tuple[int, int, int]) -> int:
    coefficient, v2, v3 = term
    return coefficient * (1 << v2) * 3**v3


def normalized_frame(
    j: int,
    early: tuple[int, int, int],
    late: tuple[int, int, int],
    shifts: tuple[int, int],
) -> int:
    p, _q = CONV[j]
    pp, _qp = CONV[j - 1]
    U = (1 << pp) - 3**_qp
    raw = [((-1) ** j, p + pp - 2, 0)]
    raw.extend(
        [
            (early[0] * U, early[1] + shifts[0] * p, early[2] - shifts[0] * _q),
            (late[0] * U, late[1] + shifts[1] * p, late[2] - shifts[1] * _q),
        ]
    )
    min2 = min(v2 for _, v2, _ in raw)
    min3 = min(v3 for _, _, v3 in raw)
    return sum(c * (1 << (v2 - min2)) * 3 ** (v3 - min3) for c, v2, v3 in raw)


def min_power3_exponent_at_least(n: int) -> int:
    assert n >= 1
    exponent, value = 0, 1
    while value < n:
        value *= 3
        exponent += 1
    return exponent


def power3_strictly_exceeds(exponent: int, n: int) -> bool:
    return exponent >= 0 and exponent >= min_power3_exponent_at_least(n + 1)


def table() -> list[dict[str, int | bool | str]]:
    rows = []
    for j in range(7, 21):
        p, q = CONV[j]
        _pp, qp = CONV[j - 1]
        qnext = CONV[j + 1][1]
        margin = q - 2 * qp

        # Cond+(j): 3^(10(q-q')-120) >= qnext^32.
        cond_exponent = 10 * (q - qp) - 120
        cond_needed = min_power3_exponent_at_least(qnext**32)
        cond_plus = cond_exponent >= cond_needed

        # Hardened corridor: margin >= 3 log_3(qnext)+15, equivalently
        # 3^(margin-15) >= qnext^3.
        corridor_exponent = margin - 15
        corridor_needed = min_power3_exponent_at_least(qnext**3)
        corridor = corridor_exponent >= corridor_needed
        rows.append(
            {
                "j": j,
                "a_j": CF[j],
                "p_j": p,
                "q_j": q,
                "q_prev": qp,
                "q_next": qnext,
                "q_minus_2qprev": margin,
                "CondPlus_lhs_exponent": cond_exponent,
                "CondPlus_rhs_ceil_log3": cond_needed,
                "CondPlus": cond_plus,
                "corridor_lhs_exponent": corridor_exponent,
                "corridor_rhs_ceil_log3": corridor_needed,
                "corridor": corridor,
                "conductor_side_from_cf_alternation": "Delta>0" if j % 2 else "Delta<0",
            }
        )
    return rows


def term_data(j: int, r: int, t: int, signs: tuple[int, int, int], heights: list[int]):
    _p, q = CONV[j]
    word = WORDS[j]
    d0, d1, dt = signs
    a = 2 if d0 > 0 else -1
    b = 2 if d1 > 0 else -1
    raw = 3 * a + (1 << word[r]) * b
    pair_c, pair_v2, pair_v3 = strip(raw)
    assert pair_v3 == 0
    pair = (pair_c, heights[r] - 1 + pair_v2, q - r - 2)
    single = (
        1 if dt > 0 else -1,
        heights[t] if dt > 0 else heights[t] - 1,
        q - t - 1,
    )
    located = [(r, "pair", pair), (t, "single", single)]
    located.sort(key=lambda item: item[0])
    return located[0], located[1]


def base_region_census(j: int) -> dict:
    p, q = CONV[j]
    pp, qp = CONV[j - 1]
    qnext = CONV[j + 1][1]
    word = WORDS[j]
    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    assert len(word) == q and sum(word) == p
    assert tuple(word[:qp]) == WORDS[j - 1]
    assert heights[qp] == pp

    # The mechanical-prefix formula and its factor-balance consequence are
    # checked exhaustively at both exact bases.
    intercept = p - q - (1 if j % 2 else 0)
    assert all(heights[s] == (p * s + intercept) // q for s in range(q + 1))
    for left in range(q + 1):
        for right in range(left, q + 1):
            length = right - left
            height = heights[right] - heights[left]
            # |height - p*length/q| < 1, in integer form.
            assert abs(q * height - p * length) < q

    D = (1 << p) - 3**q
    M = abs(D)
    U = (1 << pp) - 3**qp
    base = rho(word)
    assert base * U - rho(WORDS[j - 1]) * D == (-1) ** j * (1 << (p + pp - 2))

    counts = Counter()
    examples = []
    direct_checks = 0
    for r in range(1, q - 2):
        for t in range(1, q):
            if t in (r - 1, r, r + 1, r + 2):
                continue
            seams = (r, r + 1, t)
            for signs in itertools.product((1, -1), repeat=3):
                if not valid(word, seams, signs):
                    continue
                counts["valid"] += 1
                (early_site, early_kind, early), (late_site, late_kind, late) = term_data(
                    j, r, t, signs, heights
                )
                gap = late_site - early_site
                assert early[1] < late[1] and early[2] > late[2]
                assert abs(early[0]) in (1, 5, 7)
                assert abs(late[0]) in (1, 5, 7)

                # Literal defect identity; all rows are cheap enough at j=7,8.
                defect = term_value(early) + term_value(late)
                assert rho(moved(word, seams, signs)) - base == defect
                direct_checks += 1

                regions = []
                if power3_strictly_exceeds(early_site - qp + 1, 116 * qnext):
                    regions.append(("N", (0, 0)))
                if early[1] <= pp - 2:
                    if power3_strictly_exceeds(q - qp - gap, 148 * qnext):
                        regions.append(("H1", (1, 1)))
                else:
                    if power3_strictly_exceeds(q - late_site, 596 * qnext):
                        regions.append(("H2", (1, 1)))
                if power3_strictly_exceeds(gap - qp, 412 * qnext):
                    regions.append(("X", (1, 0)))

                assert regions, (j, r, t, signs, early, late)
                for name, _ in regions:
                    counts[f"region_{name}"] += 1

                # Select one promised frame and check its actual normalized
                # integer, not merely the envelope inequality.
                selected_name, selected_shifts = regions[0]
                normalized = normalized_frame(j, early, late, selected_shifts)
                assert 0 < abs(normalized) < M
                counts[f"selected_{selected_name}"] += 1
                if len(examples) < 8:
                    examples.append(
                        {
                            "r": r,
                            "t": t,
                            "signs": list(signs),
                            "early_site": early_site,
                            "early_kind": early_kind,
                            "late_site": late_site,
                            "late_kind": late_kind,
                            "regions": [name for name, _ in regions],
                            "selected_frame": selected_name,
                            "normalized_abs": abs(normalized),
                        }
                    )
    return {
        "j": j,
        "p": p,
        "q": q,
        "direct_identity_checks": direct_checks,
        "counts": dict(counts),
        "examples": examples,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=300)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("alarm")))
    signal.alarm(args.timeout_seconds)
    args.out.mkdir(parents=True, exist_ok=True)

    alpha_lo, alpha_hi = alpha_interval()
    extracted = interval_cf(alpha_lo, alpha_hi, len(CF))
    assert extracted == CF

    rows = table()
    assert all(row["CondPlus"] for row in rows)
    a1 = [row["j"] for row in rows if row["a_j"] == 1]
    negative_margin = [row["j"] for row in rows if row["q_minus_2qprev"] < 0]
    corridor_failures = [row["j"] for row in rows if not row["corridor"]]
    assert a1 == negative_margin == corridor_failures == [12, 13, 15, 18, 19]

    # Exact constant inequalities used in the two-completion coverage proof.
    constants = {
        "N_sum_factor": "29/3",
        "H1_sum_factor": 37,
        "H2_sum_factor": 149,
        "X_sum_factor": 103,
        "N_region_multiplier": 116,
        "H1_region_multiplier": 148,
        "H2_region_multiplier": 596,
        "X_region_multiplier": 412,
        "H1_cover_check": {
            "3^15": 3**15,
            "148*412": 148 * 412,
            "holds": 3**15 > 148 * 412,
        },
        "H2_cover_check": {
            "3^16": 3**16,
            "596*116*412": 596 * 116 * 412,
            "holds": 3**16 > 596 * 116 * 412,
        },
    }
    assert constants["H1_cover_check"]["holds"]
    assert constants["H2_cover_check"]["holds"]

    base_rows = [base_region_census(j) for j in (7, 8)]
    assert [row["counts"]["valid"] for row in base_rows] == [168_555, 810_753]
    assert sum(row["counts"]["valid"] for row in base_rows) == 979_308

    with (args.out / "corridor_table.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    result = {
        "arithmetic": "Python arbitrary-precision integers and Fraction; no float",
        "cf_certificate": {
            "method": "exact atanh-series rational interval",
            "terms_per_series": 80,
            "digits": extracted,
            "interval_width_numerator_bits": (alpha_hi - alpha_lo).numerator.bit_length(),
            "interval_width_denominator_bits": (alpha_hi - alpha_lo).denominator.bit_length(),
        },
        "hardened_corridor": "q_j - 2 q_{j-1} >= 3 log_3(q_{j+1}) + 15",
        "exact_test": "3^(q_j-2q_{j-1}-15) >= q_{j+1}^3",
        "table": rows,
        "a_j_equals_1_levels": a1,
        "negative_margin_levels": negative_margin,
        "corridor_failure_levels": corridor_failures,
        "constants": constants,
        "base_region_census": base_rows,
    }
    (args.out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "cf_prefix_verified": extracted == CF,
                "levels": [rows[0]["j"], rows[-1]["j"]],
                "CondPlus_all": all(row["CondPlus"] for row in rows),
                "corridor_failure_levels": corridor_failures,
                "base_valid_counts": [row["counts"]["valid"] for row in base_rows],
                "base_total": sum(row["counts"]["valid"] for row in base_rows),
                "constant_checks": {
                    "H1": constants["H1_cover_check"],
                    "H2": constants["H2_cover_check"],
                },
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
