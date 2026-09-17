#!/usr/bin/env python3
"""Exact checks for the candidate level-free H4 lemma."""

from __future__ import annotations

import argparse
import json
import platform
from itertools import product
from pathlib import Path


CF = [
    1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4,
    3, 1, 1, 15, 1, 9, 2, 5, 7, 1, 1, 4, 8,
]


def convergents() -> tuple[list[int], list[int]]:
    ps, qs = [], []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return ps, qs


PS, QS = convergents()


def standard_word(j: int) -> tuple[int, ...]:
    a, b = (1,), (2,)
    if j == 0:
        return a
    if j == 1:
        return b
    for n in range(2, j + 1):
        a, b = b, b * CF[n] + a
    return b


def coeff_a_mod(n: int, modulus: int) -> int:
    total = 0
    for t in range(CF[n]):
        total += (
            pow(3, (CF[n] - 1 - t) * QS[n - 1] + QS[n - 2], modulus)
            * pow(2, t * PS[n - 1], modulus)
        )
    return total % modulus


def coeff_b_mod(n: int, modulus: int) -> int:
    return pow(2, CF[n] * PS[n - 1], modulus)


def continuant_mod(r: int, j: int, modulus: int) -> int:
    km2, km1 = 0, 1
    for n in range(r + 2, j + 1):
        km2, km1 = (
            km1,
            (
                coeff_a_mod(n, modulus) * km1
                + coeff_b_mod(n, modulus) * km2
            )
            % modulus,
        )
    return km1


def v2_bounded(residue: int, exponent_bound: int) -> int:
    residue %= 1 << exponent_bound
    if residue == 0:
        return exponent_bound
    return (residue & -residue).bit_length() - 1


def shape_inventory(r: int, j: int) -> dict:
    word = standard_word(j)
    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    b = PS[r + 1] + PS[r] - 2
    first = [
        (s, d)
        for s in range(1, len(word))
        for d in (1, -1)
        if heights[s] - (1 if d == -1 else 0) == b
    ]
    second = [
        (s, d)
        for s in range(1, len(word))
        for d in (1, -1)
        if heights[s] - (1 if d == -1 else 0) == b + PS[r]
    ]
    sigma = -1 if r % 2 == 0 else 1
    return {
        "r": r,
        "j": j,
        "first": [list(x) for x in first],
        "first_expected": [[QS[r + 1] + QS[r] - 1, sigma]],
        "second": [list(x) for x in second],
        "second_expected": [[QS[r + 1] + 2 * QS[r] - 1, sigma]],
    }


def valuation_row(r: int, j: int, mutation: str) -> dict:
    pr, qr = PS[r], QS[r]
    exponent_bound = 2 * pr + 1
    modulus = 1 << exponent_bound
    k = continuant_mod(r, j, modulus)
    e = QS[j] - QS[r + 1]
    q1 = e - qr
    q2 = e - 2 * qr
    sigma = -1 if r % 2 == 0 else 1
    second_sign = -sigma if mutation == "wrong_sign" else sigma
    dr = (pow(2, pr, modulus) - pow(3, qr, modulus)) % modulus
    x = (sigma * (k + dr * pow(3, q1, modulus))) % modulus
    y = (
        x
        + second_sign
        * dr
        * pow(2, pr, modulus)
        * pow(3, q2, modulus)
    ) % modulus
    return {
        "r": r,
        "j": j,
        "parity": "even" if r % 2 == 0 else "odd",
        "N_r": PS[r + 1] - 3 * pr - 21,
        "K_congruence": (
            k - pow(3, QS[j] - QS[r + 1], modulus)
        ) % modulus
        == 0,
        "Q1": q1,
        "Q2": q2,
        "v2_X": v2_bounded(x, exponent_bound),
        "v2_Y": v2_bounded(y, exponent_bound),
        "expected": [pr, 2 * pr],
    }


def last_floor(r: int, j: int) -> int:
    m = j - r
    nu = 0 if m % 2 else QS[r]
    # A rigorous definition-first lower bound: deleting the last nu+1
    # letters loses at most twice their count.
    return (
        PS[j]
        - 2 * (nu + 1)
        - 1
        - (PS[r + 1] + PS[r] - 2)
    )


def synthetic_exhaustive_audit() -> int:
    """Falsify the lemma on 11,661 small artificial continuant ladders.

    These ladders are not claims about log_2(3).  They exercise the purely
    recurrence-theoretic proof on both 1/2 letter patterns and many
    continuations, using direct words and exact residues.
    """

    def local_convergents(digits: list[int]) -> tuple[list[int], list[int]]:
        ps, qs = [], []
        pm2, pm1, qm2, qm1 = 0, 1, 1, 0
        for digit in digits:
            p, q = digit * pm1 + pm2, digit * qm1 + qm2
            ps.append(p)
            qs.append(q)
            pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        return ps, qs

    def local_word(digits: list[int], j: int) -> tuple[int, ...]:
        left, right = (1,), (2,)
        for n in range(2, j + 1):
            left, right = right, right * digits[n] + left
        return right

    def local_k(
        digits: list[int],
        ps: list[int],
        qs: list[int],
        r: int,
        j: int,
        modulus: int,
    ) -> int:
        km2, km1 = 0, 1
        for n in range(r + 2, j + 1):
            coeff_a = sum(
                pow(
                    3,
                    (digits[n] - 1 - t) * qs[n - 1] + qs[n - 2],
                    modulus,
                )
                * pow(2, t * ps[n - 1], modulus)
                for t in range(digits[n])
            ) % modulus
            coeff_b = pow(2, digits[n] * ps[n - 1], modulus)
            km2, km1 = km1, (coeff_a * km1 + coeff_b * km2) % modulus
        return km1

    checked = 0
    r = 5  # odd parity; the anchored main rows separately include even r.
    for front in product((1, 2, 3), repeat=4):
        for renewal_digit in (4, 5):
            for continuation in product((1, 2, 3), repeat=3):
                digits = [1, 1, *front, renewal_digit, *continuation]
                ps, qs = local_convergents(digits)
                if ps[r + 1] - 3 * ps[r] - 21 < 0:
                    continue
                for j in range(r + 2, len(digits)):
                    if j == r + 2 and digits[j] == 1:
                        continue
                    word = local_word(digits, j)
                    if len(word) > 20_000:
                        continue
                    heights = [0]
                    for letter in word:
                        heights.append(heights[-1] + letter)
                    b = ps[r + 1] + ps[r] - 2
                    sigma = 1
                    first = [
                        (s, d)
                        for s in range(1, len(word))
                        for d in (1, -1)
                        if heights[s] - (1 if d == -1 else 0) == b
                    ]
                    second = [
                        (s, d)
                        for s in range(1, len(word))
                        for d in (1, -1)
                        if heights[s] - (1 if d == -1 else 0)
                        == b + ps[r]
                    ]
                    assert first == [(qs[r + 1] + qs[r] - 1, sigma)]
                    assert second == [
                        (qs[r + 1] + 2 * qs[r] - 1, sigma)
                    ]

                    exponent_bound = 2 * ps[r] + 1
                    modulus = 1 << exponent_bound
                    k = local_k(digits, ps, qs, r, j, modulus)
                    dr = (
                        pow(2, ps[r], modulus)
                        - pow(3, qs[r], modulus)
                    ) % modulus
                    q1 = qs[j] - qs[r + 1] - qs[r]
                    q2 = qs[j] - qs[r + 1] - 2 * qs[r]
                    x = (k + dr * pow(3, q1, modulus)) % modulus
                    y = (
                        x
                        + dr
                        * pow(2, ps[r], modulus)
                        * pow(3, q2, modulus)
                    ) % modulus
                    assert v2_bounded(x, exponent_bound) == ps[r]
                    assert v2_bounded(y, exponent_bound) == 2 * ps[r]

                    m = j - r
                    nu = 0 if m % 2 else qs[r]
                    tau = qs[j] - 1 - nu
                    assert heights[tau] - 1 - b > 2 * ps[r]
                    checked += 1
    return checked


def exact_adjacent_exception_certificate() -> dict:
    """Certify that the actual (r,j)=(13,15) selector reaches and fails H4."""
    r, j = 13, 15
    n_r = PS[r + 1] - 3 * PS[r] - 21
    m = j - r
    lhs = (1 << n_r) * QS[r + 1] ** 4
    rhs = (
        QS[j] * (QS[j] + QS[j + 1]) * 9 ** (m - 2)
    ) ** 4
    w2 = lhs > rhs
    g = QS[j] > 1 << (m + 1)

    # At depth two with a_j=1, K_{r,j}=A_j=3^q_r.  The pinned A is
    # accompanied by both exact neighboring inequalities, so this is a
    # minimality certificate rather than a numerical estimate.
    b = PS[r + 1] + PS[r] - 2
    conductor = abs((1 << PS[j]) - 3 ** QS[j])
    k = 3 ** QS[r]
    threshold_a = 190_555

    def threshold_predicate(a: int) -> bool:
        return (
            3 ** (a + 1) * conductor
            > (1 << (b + 5)) * k
        )

    threshold_minimal = (
        threshold_predicate(threshold_a)
        and not threshold_predicate(threshold_a - 1)
    )
    tau = QS[r + 1] - 1
    last_letter = 1  # s_14 has even index.
    e_tau = PS[r + 1] - last_letter
    floor = e_tau - 1 - b
    tie_active = threshold_a + 2 <= tau <= QS[j] - 1
    return {
        "r": r,
        "j": j,
        "a_j": CF[j],
        "N_r": n_r,
        "W2": w2,
        "G": g,
        "W2_lhs_bits": lhs.bit_length(),
        "W2_rhs_bits": rhs.bit_length(),
        "A": threshold_a,
        "A_minimal_exact": threshold_minimal,
        "three_A": 3 * threshold_a,
        "q_j_minus_2": QS[j] - 2,
        "tau": tau,
        "tie_slice_active": tie_active,
        "exact_last_term_floor": floor,
        "expected_floor": -PS[r],
        "H4_height_condition": floor > 0,
        "certified_selector_exception": (
            w2
            and g
            and threshold_minimal
            and tie_active
            and floor == -PS[r]
            and floor < 0
        ),
    }


def low_slice_parity_audit(mutation: str) -> dict:
    """Exhaust a small W1, m=2, a_j=1 model of the repaired parity branch."""
    digits = [1, 1, 1, 2, 10, 1]
    ps, qs = [], []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for digit in digits:
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    words = {0: (1,), 1: (2,)}
    for n in range(2, len(digits)):
        words[n] = words[n - 1] * digits[n] + words[n - 2]

    r, j = 3, 5
    word = words[j]
    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    b = ps[r + 1] + ps[r] - 2
    tau = qs[j] - 1 - qs[r]
    valid_rows = 0
    equal_first_pair_rows = 0
    equal_first_pair_letter_valid = 0
    unique_minimum_violations = 0
    validity_floor = -1 if mutation == "accept_invalid_tie" else 1
    for s1 in range(1, tau):
        for s2 in range(s1 + 1, tau):
            for d1 in (-1, 1):
                for d2 in (-1, 1):
                    for d3 in (-1, 1):
                        moved = list(word)
                        for seam, direction in (
                            (s1, d1),
                            (s2, d2),
                            (tau, d3),
                        ):
                            moved[seam - 1] += direction
                            moved[seam] -= direction
                        letter_valid = min(moved) >= validity_floor
                        u1 = heights[s1] - (1 if d1 == -1 else 0)
                        u2 = heights[s2] - (1 if d2 == -1 else 0)
                        u3 = heights[tau] - (1 if d3 == -1 else 0)
                        if letter_valid:
                            valid_rows += 1
                            if not (u1 < u2 and u3 < b):
                                unique_minimum_violations += 1
                        if u1 == u2:
                            equal_first_pair_rows += 1
                            if letter_valid:
                                equal_first_pair_letter_valid += 1
    return {
        "digits": digits,
        "r": r,
        "j": j,
        "N_r": ps[r + 1] - 3 * ps[r] - 21,
        "b": b,
        "tau": tau,
        "E_tau": heights[tau],
        "E_tau_lt_b": heights[tau] < b,
        "letter_valid_rows": valid_rows,
        "equal_first_pair_rows": equal_first_pair_rows,
        "equal_first_pair_letter_valid_rows": equal_first_pair_letter_valid,
        "unique_minimum_violations": unique_minimum_violations,
        "all_valid_rows_have_unique_low_minimum": (
            equal_first_pair_letter_valid == 0
            and unique_minimum_violations == 0
        ),
    }


def compute(mutation: str) -> dict:
    failures: list[str] = []
    # Both depth parities, and each of the m=2, odd-m, and even-m>=4 cases.
    pairs = [(6, 8), (8, 11), (8, 12), (13, 16)]
    # Controls isolate their planted fault without repeating the expensive
    # 604k-bit odd-depth anchor.
    if mutation == "wrong_sign":
        pairs = [(6, 8)]
    elif mutation in ("exception_as_uniform", "accept_invalid_tie"):
        pairs = []
    valuations = [valuation_row(r, j, mutation) for r, j in pairs]
    for row in valuations:
        if row["N_r"] < 0:
            failures.append(f"W1 anchor failed at {(row['r'], row['j'])}")
        if not row["K_congruence"]:
            failures.append(
                f"continuant congruence failed at {(row['r'], row['j'])}"
            )
        if [row["v2_X"], row["v2_Y"]] != row["expected"]:
            failures.append(
                f"valuation formula failed at {(row['r'], row['j'])}"
            )

    shapes = (
        [shape_inventory(6, 8), shape_inventory(8, 10)]
        if mutation not in ("exception_as_uniform", "accept_invalid_tie")
        else []
    )
    for row in shapes:
        if row["first"] != row["first_expected"]:
            failures.append(
                f"first height shape failed at {(row['r'], row['j'])}"
            )
        if row["second"] != row["second_expected"]:
            failures.append(
                f"second height shape failed at {(row['r'], row['j'])}"
            )

    floors = []
    for r, j in pairs:
        value = last_floor(r, j)
        floors.append(
            {
                "r": r,
                "j": j,
                "m": j - r,
                "a_j": CF[j],
                "rigorous_lower_bound": value,
                "two_p_r": 2 * PS[r],
                "strict": value > 2 * PS[r],
            }
        )
        if value <= 2 * PS[r]:
            failures.append(f"last-floor bound failed at {(r, j)}")

    exception_r, exception_j = 13, 15
    exception_floor = last_floor(exception_r, exception_j)
    # Here m=2 and a_j=1, so tau=q_(r+1)-1.  It is the full word
    # s_(r+1) with its last letter deleted.
    last_letter = 1 if (exception_r + 1) % 2 == 0 else 2
    exception_exact_floor = (
        PS[exception_r + 1]
        - last_letter
        - 1
        - (PS[exception_r + 1] + PS[exception_r] - 2)
    )
    exception_detected = (
        CF[exception_j] == 1
        and exception_j - exception_r == 2
        and exception_exact_floor < 0
    )
    if mutation == "exception_as_uniform":
        exception_detected = False
    if not exception_detected:
        failures.append("m=2, a_j=1 exception was not detected")

    synthetic_cases = (
        synthetic_exhaustive_audit() if mutation == "none" else 0
    )
    if mutation == "none" and synthetic_cases != 11_661:
        failures.append(
            f"synthetic exhaustive census changed: {synthetic_cases}"
        )
    exact_exception = (
        exact_adjacent_exception_certificate()
        if mutation == "none"
        else None
    )
    if (
        mutation == "none"
        and not exact_exception["certified_selector_exception"]
    ):
        failures.append("exact (13,15) selector exception failed")
    low_slice = low_slice_parity_audit(mutation)
    if not low_slice["all_valid_rows_have_unique_low_minimum"]:
        failures.append("low-slice unique-minimum parity audit failed")
    if mutation == "none" and (
        low_slice["letter_valid_rows"] != 1713
        or low_slice["equal_first_pair_rows"] != 40
    ):
        failures.append("low-slice exhaustive census changed")

    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "arithmetic_model": (
            "Python unbounded integers; exact residues modulo 2^(2p_r+1)"
        ),
        "valuation_rows": valuations,
        "direct_height_shape_rows": shapes,
        "last_floor_rows": floors,
        "excluded_actual_pair": {
            "r": exception_r,
            "j": exception_j,
            "a_j": CF[exception_j],
            "N_r": PS[exception_r + 1] - 3 * PS[exception_r] - 21,
            "rigorous_lower_bound": exception_floor,
            "exact_last_term_floor": exception_exact_floor,
            "two_p_r": 2 * PS[exception_r],
            "detected": exception_detected,
        },
        "exact_actual_exception_certificate": exact_exception,
        "low_slice_parity_audit": low_slice,
        "synthetic_exhaustive_audit": {
            "domain": (
                "r=5; a_2..a_5 in {1,2,3}; a_6 in {4,5}; "
                "a_7..a_9 in {1,2,3}; W1 and automatic-case filters; "
                "q_j <= 20000"
            ),
            "cases_checked": synthetic_cases,
            "expected_cases": 11_661 if mutation == "none" else 0,
        },
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "h4_level_free_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=(
            "none",
            "wrong_sign",
            "exception_as_uniform",
            "accept_invalid_tie",
        ),
        default="none",
    )
    args = parser.parse_args()
    result = compute(args.mutation)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
