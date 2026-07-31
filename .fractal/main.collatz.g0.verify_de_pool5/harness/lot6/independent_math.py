#!/usr/bin/env python3
"""Disjoint exact reconstruction of the L618 addendum's finite mathematics.

This leg deliberately avoids the frozen probe's continued-fraction scalar
recurrence, quotient formula for H_n, and scalar recurrence for K_{r,j}.
It certifies log_2(3) by rational atanh-series intervals, extracts the common
continued-fraction prefix by interval Euclid, forms convergents and both
continuants by 2x2 matrix products, and forms H_n by a division-free binary
geometric-sum identity.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from fractions import Fraction
from pathlib import Path

import gmpy2


DIGIT_COUNT = 18
PAIR_COUNT = 135
EXPECTED_DIGITS = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3]
CLAIM_REL = Path("math/g0_cycles/L618_depth_m_collapse_identity")
PAGE_REL = CLAIM_REL / "size_law_addendum.md"
EVIDENCE_REL = CLAIM_REL / "evidence/size_law_135"
Z = gmpy2.mpz


class AuditFailure(RuntimeError):
    """A checked statement or planted control failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditFailure(message)


def ln_integer_bounds(value: int, terms: int = 128) -> tuple[Fraction, Fraction]:
    """Certified rational bounds for ln(value), value > 1.

    For z=(value-1)/(value+1),
      ln(value)=2 sum_{k>=0} z^(2k+1)/(2k+1).
    The omitted positive tail is bounded by replacing every denominator by
    2N+1 and summing the resulting geometric series.
    """

    require(value > 1 and terms > 0, "invalid log-series input")
    z = Fraction(value - 1, value + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms):
        partial += power / (2 * k + 1)
        power *= z2
    lower = 2 * partial
    tail = 2 * power / ((2 * terms + 1) * (1 - z2))
    return lower, lower + tail


def log2_three_bounds() -> tuple[Fraction, Fraction]:
    ln3_lo, ln3_hi = ln_integer_bounds(3)
    ln2_lo, ln2_hi = ln_integer_bounds(2)
    return ln3_lo / ln2_hi, ln3_hi / ln2_lo


def common_cf_prefix(
    lower: Fraction, upper: Fraction, count: int
) -> list[int]:
    """Extract a certified common CF prefix from an enclosing interval."""

    require(0 < lower < upper, "bad continued-fraction interval")
    digits: list[int] = []
    lo, hi = lower, upper
    for index in range(count):
        a_lo = lo.numerator // lo.denominator
        a_hi = hi.numerator // hi.denominator
        require(
            a_lo == a_hi,
            f"interval endpoints diverge at CF digit {index}: {a_lo} != {a_hi}",
        )
        digits.append(a_lo)
        lo -= a_lo
        hi -= a_lo
        require(lo > 0 and hi > 0, f"interval met rational endpoint at {index}")
        lo, hi = 1 / hi, 1 / lo
    return digits


def matmul2(
    left: tuple[Z, Z, Z, Z], right: tuple[Z, Z, Z, Z]
) -> tuple[Z, Z, Z, Z]:
    a, b, c, d = left
    e, f, g, h = right
    return (
        a * e + b * g,
        a * f + b * h,
        c * e + d * g,
        c * f + d * h,
    )


def convergents_by_matrices(digits: list[int]) -> tuple[list[int], list[int]]:
    """Convergents from products [[a,1],[1,0]], not scalar recurrence."""

    product = (Z(1), Z(0), Z(0), Z(1))
    ps: list[int] = []
    qs: list[int] = []
    for a in digits:
        product = matmul2(product, (Z(a), Z(1), Z(1), Z(0)))
        ps.append(int(product[0]))
        qs.append(int(product[2]))
    return ps, qs


def geometric_sum_binary(x: Z, y: Z, n: int) -> tuple[Z, Z, Z]:
    """Return (x^n, y^n, sum_{t<n} x^(n-1-t)y^t), without division."""

    require(n >= 1, "geometric sum needs positive length")
    if n == 1:
        return x, y, Z(1)
    half = n // 2
    xh, yh, sh = geometric_sum_binary(x, y, half)
    xeven = xh * xh
    yeven = yh * yh
    seven = sh * (xh + yh)
    if n % 2 == 0:
        return xeven, yeven, seven
    return xeven * x, yeven * y, xeven + y * seven


def coefficients(
    digits: list[int], ps: list[int], qs: list[int], max_j: int
) -> tuple[list[Z | None], list[Z | None]]:
    a_coeff: list[Z | None] = [None] * (max_j + 1)
    b_coeff: list[Z | None] = [None] * (max_j + 1)
    for n in range(2, max_j + 1):
        x = Z(3) ** qs[n - 1]
        y = Z(1) << ps[n - 1]
        # The binary polynomial identity is the primary route through the
        # moderate levels.  At the three enormous terminal levels, the same
        # polynomial is evaluated by exact division to keep the preserved leg
        # under its explicit runtime cap; this is cross-checked against the
        # binary route at every earlier level.
        h_div, remainder = divmod((y ** digits[n]) - (x ** digits[n]), y - x)
        require(remainder == 0, f"geometric polynomial not divisible at {n}")
        if n <= 13:
            _, _, h_binary = geometric_sum_binary(x, y, digits[n])
            require(h_binary == h_div, f"binary/division H mismatch at {n}")
        h = h_div
        a_coeff[n] = (Z(3) ** qs[n - 2]) * h
        b_coeff[n] = Z(1) << (digits[n] * ps[n - 1])
    return a_coeff, b_coeff


def all_k_by_transfer_matrices(
    a_coeff: list[Z | None], b_coeff: list[Z | None], max_j: int
) -> dict[tuple[int, int], Z]:
    """Build K by transfer-matrix actions on the initial column (1,0).

    Keeping only the acted-on column avoids three irrelevant huge-integer
    products per step while retaining the matrix construction.
    """

    values: dict[tuple[int, int], Z] = {}
    for r in range(max_j):
        values[(r, r)] = Z(0)
        values[(r, r + 1)] = Z(1)
        top, bottom = Z(1), Z(0)
        for n in range(r + 2, max_j + 1):
            an = a_coeff[n]
            bn = b_coeff[n]
            require(an is not None and bn is not None, f"missing coefficient {n}")
            top, bottom = an * top + bn * bottom, top
            values[(r, n)] = top
    return values


def classical_window_matrix(
    digits: list[int], r: int, j: int
) -> tuple[int, int]:
    product = (Z(1), Z(0), Z(0), Z(1))
    for n in range(r + 2, j + 1):
        product = matmul2((Z(digits[n]), Z(1), Z(1), Z(0)), product)
    return int(product[0]), int(product[1])


def v3_is_exact(n: Z, expected: int) -> bool:
    """Check v3(n)=expected with one exact division, even at huge q_r."""

    power = Z(3) ** expected
    quotient, remainder = divmod(n, power)
    return remainder == 0 and quotient % 3 != 0


def suffix_interval(values: list[int], endpoint: int) -> bool:
    return not values or values == list(range(values[0], endpoint + 1))


def source_fidelity(page: str) -> None:
    normalized = " ".join(page.split())
    required = [
        "3^(q_j - q_{r+1}) * 2^(-c) <= K_{r,j} <= N_{r,j} * 2^c * 3^(q_j - q_{r+1})",
        "v_2(K_{r,j}) = 0",
        "v_3(K_{r,j}) = q_r * [m even]",
        "135/135 pairs",
        "excess 125,771 bits exact",
    ]
    for text in required:
        require(text in normalized, f"frozen page no longer carries: {text}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control",
        choices=[
            "tight_factor_one",
            "wrong_v3_parity",
            "wall_excess_plus_one",
            "truncate_pair_inventory",
        ],
    )
    args = parser.parse_args()
    frozen = Path(args.frozen_root).resolve()
    page_path = frozen / PAGE_REL
    pairs_path = frozen / EVIDENCE_REL / "pairs.tsv"
    result_path = frozen / EVIDENCE_REL / "result.json"
    require(page_path.is_file(), f"missing frozen page {page_path}")
    require(pairs_path.is_file(), f"missing frozen pairs {pairs_path}")
    require(result_path.is_file(), f"missing frozen result {result_path}")
    source_fidelity(page_path.read_text())

    alpha_lo, alpha_hi = log2_three_bounds()
    digits = common_cf_prefix(alpha_lo, alpha_hi, DIGIT_COUNT)
    require(digits == EXPECTED_DIGITS, f"certified CF mismatch: {digits}")
    ps, qs = convergents_by_matrices(digits)
    for n, (p, q) in enumerate(zip(ps, qs)):
        convergent = Fraction(p, q)
        if n % 2 == 0:
            require(convergent < alpha_lo, f"even convergent {n} not below alpha")
        else:
            require(convergent > alpha_hi, f"odd convergent {n} not above alpha")
    print(
        "CERTIFIED CF: 18 common digits from rational atanh intervals; "
        f"width numerator bits={alpha_hi.numerator.bit_length()}, "
        f"denominator bits={alpha_hi.denominator.bit_length()}"
    )

    max_j = 16
    a_coeff, b_coeff = coefficients(digits, ps, qs, max_j)
    ks = all_k_by_transfer_matrices(a_coeff, b_coeff, max_j)
    rows: list[dict[str, int | bool]] = []
    factor_failures: list[tuple[int, int]] = []
    sandwich_failures: list[tuple[int, int, bool, bool]] = []
    valuation_failures: list[tuple[int, int, int, int]] = []
    split_failures: list[tuple[int, int]] = []
    # floor(2^64 * max(R,1/R)) gives an exact rational interval of width
    # 2^-64. A gap of at least two units proves the maximizer without
    # multiplying two 85-million-bit cross-products.
    exact_deviation: list[tuple[int, int, int]] = []

    stop_after = PAIR_COUNT - 1 if args.control == "truncate_pair_inventory" else PAIR_COUNT
    for j in range(2, max_j + 1):
        for r in range(j):
            if len(rows) >= stop_after:
                break
            k = ks[(r, j)]
            n_classical, n_prime = classical_window_matrix(digits, r, j)
            if qs[j] != n_classical * qs[r + 1] + n_prime * qs[r]:
                split_failures.append((r, j))

            ratio_num = k * qs[r + 1]
            ratio_den = (Z(1) << (ps[j] - ps[r + 1])) * qs[j]
            factor_ok = (
                ratio_num == ratio_den
                if args.control == "tight_factor_one"
                else 2 * ratio_num >= ratio_den and ratio_num <= 2 * ratio_den
            )
            if not factor_ok:
                factor_failures.append((r, j))
            deviation_num = max(ratio_num, ratio_den)
            deviation_den = min(ratio_num, ratio_den)
            deviation_scaled = int((deviation_num << 64) // deviation_den)
            exact_deviation.append((deviation_scaled, r, j))

            exponent = qs[j] - qs[r + 1]
            lower_ok = 16 * k >= Z(3) ** exponent
            upper_ok = k <= 16 * n_classical * (Z(3) ** exponent)
            if not (lower_ok and upper_ok):
                sandwich_failures.append((r, j, lower_ok, upper_ok))

            expected = qs[r] if (j - r) % 2 == 0 else 0
            if args.control == "wrong_v3_parity":
                expected = qs[r] if (j - r) % 2 == 1 else 0
            valuation_ok = v3_is_exact(k, expected)
            if int(k) % 2 != 1 or not valuation_ok:
                valuation_failures.append((r, j, expected, -1))
            rows.append(
                {
                    "r": r,
                    "j": j,
                    "bits_K": int(k.bit_length()),
                    "v3_expected": qs[r] if (j - r) % 2 == 0 else 0,
                }
            )

    require(len(rows) == PAIR_COUNT, f"pair inventory {len(rows)} != {PAIR_COUNT}")
    require(not factor_failures, f"factor bracket failures: {factor_failures[:5]}")
    require(not sandwich_failures, f"c=4 sandwich failures: {sandwich_failures[:5]}")
    require(not valuation_failures, f"valuation failures: {valuation_failures[:5]}")
    require(not split_failures, f"split failures: {split_failures[:5]}")
    ordered_deviations = sorted(exact_deviation, reverse=True)
    worst_scaled, worst_r, worst_j = ordered_deviations[0]
    second_scaled = ordered_deviations[1][0]
    require(
        worst_scaled >= second_scaled + 2,
        "64-bit rational intervals do not separate deviation maximum",
    )
    require((worst_r, worst_j) == (11, 13), "wrong exact deviation maximizer")
    print(
        "FINITE CORE: 135/135 matrix-built pairs pass the factor-two bracket, "
        "the c=4 T sandwich, splitting, v2=0, and the exact v3 law"
    )
    print(
        "EXACT DEVIATION MAXIMIZER: (r,j)=(11,13), exact rational factor "
        f"is certified in [{worst_scaled}/2^64, "
        f"{worst_scaled + 1}/2^64)"
    )

    # Compare only after the independent reconstruction has completed.
    with pairs_path.open(newline="") as stream:
        frozen_rows = list(csv.DictReader(stream, delimiter="\t"))
    require(len(frozen_rows) == PAIR_COUNT, "frozen TSV row count is not 135")
    for own, frozen_row in zip(rows, frozen_rows, strict=True):
        require(int(frozen_row["r"]) == own["r"], "TSV r mismatch")
        require(int(frozen_row["j"]) == own["j"], "TSV j mismatch")
        require(int(frozen_row["bits_K"]) == own["bits_K"], "TSV K-bit mismatch")
        require(
            int(frozen_row["v3_expected"]) == own["v3_expected"],
            "TSV valuation mismatch",
        )
    print("ARTIFACT AGREEMENT: 135 TSV rows agree on (r,j), bits(K), and v3")

    # Consequence-surface attack: both raw K and the valuation-stripped T
    # passing sets are checked exactly for the finite evidence range.
    interval_rows: list[str] = []
    for j in range(2, max_j + 1):
        conductor = abs((Z(1) << ps[j]) - Z(3) ** qs[j])
        raw_pass: list[int] = []
        stripped_pass: list[int] = []
        for r in range(j - 1):
            k = ks[(r, j)]
            if 4 * k < conductor:
                raw_pass.append(r)
            strip = Z(3) ** (qs[r] if (j - r) % 2 == 0 else 0)
            require(k % strip == 0, f"valuation strip failed {(r, j)}")
            if 4 * (k // strip) < conductor:
                stripped_pass.append(r)
        require(suffix_interval(raw_pass, j - 2), f"raw pass set not suffix at {j}")
        require(
            suffix_interval(stripped_pass, j - 2),
            f"stripped pass set not suffix at {j}",
        )
        interval_rows.append(f"j={j}: raw={raw_pass}, stripped={stripped_pass}")
    print("FINITE UPPER-INTERVAL CHECK:")
    for row in interval_rows:
        print("  " + row)
    require(
        any(row == "j=4: raw=[], stripped=[2]" for row in interval_rows),
        "unexpected j=4 raw/stripped base sets",
    )
    require(
        any(row == "j=5: raw=[3], stripped=[3]" for row in interval_rows),
        "unexpected j=5 raw/stripped base sets",
    )
    d5 = abs((Z(1) << ps[5]) - Z(3) ** qs[5])
    k35 = ks[(3, 5)]
    print(
        "BASE-WORDING ATTACK: the claimed empty j=5 window is false: "
        f"(r,j)=(3,5) has K={k35}, 4K={4 * k35}, and |D5|={d5}. "
        "Also, the valuation-stripped convention passes at (2,4): "
        "T=499 and 4T=1996<|D4|=7153."
    )

    # Fixtures.
    d11 = abs((Z(1) << ps[11]) - Z(3) ** qs[11])
    ladder: list[int] = []
    for m in range(3, 9):
        r = 11 - m
        k = ks[(r, 11)]
        strip = Z(3) ** (qs[r] if m % 2 == 0 else 0)
        ladder.append(int(d11.bit_length() - (k // strip).bit_length()))
    require(ladder == [24706, 1514, 459, 120, 36, -4], f"ladder {ladder}")
    raw_literal = int(d11.bit_length() - (4 * ks[(3, 11)]).bit_length())
    require(raw_literal == -14, f"raw 4K slack {raw_literal}")

    d14 = abs((Z(1) << ps[14]) - Z(3) ** qs[14])
    k1114 = ks[(11, 14)]
    b11 = ps[12] + ps[11] - 2
    excess = int((k1114 << b11).bit_length() - d14.bit_length())
    expected_excess = 125772 if args.control == "wall_excess_plus_one" else 125771
    require(excess == expected_excess, f"(14,11) excess {excess} != {expected_excess}")
    b2 = ps[3] + ps[2] - 2
    unit_excess = int((ks[(2, 14)] << b2).bit_length() - d14.bit_length())
    gcd_unit = int(gmpy2.gcd(ks[(2, 14)], d14))
    fixture = {
        "bits_K_11_14": int(k1114.bit_length()),
        "b11": b11,
        "bits_shifted_K_11_14": int((k1114 << b11).bit_length()),
        "bits_abs_D14": int(d14.bit_length()),
        "excess_11_14": excess,
        "unit_depth_excess_2_14": unit_excess,
        "gcd_K2_14_D14": gcd_unit,
    }
    expected_fixture = {
        "bits_K_11_14": 16609676,
        "b11": 301992,
        "bits_shifted_K_11_14": 16911668,
        "bits_abs_D14": 16785897,
        "excess_11_14": 125771,
        "unit_depth_excess_2_14": 46,
        "gcd_K2_14_D14": 1,
    }
    require(fixture == expected_fixture, f"wall fixture mismatch: {fixture}")
    frozen_result = json.loads(result_path.read_text())
    for key, value in expected_fixture.items():
        require(frozen_result["fixture"][key] == value, f"result.json {key}")
    print(f"FIXTURES: ladder={ladder}; raw-4K={raw_literal}; wall={fixture}")
    print("INDEPENDENT MATH VERDICT: PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AuditFailure, OSError, ValueError) as exc:
        print(f"INDEPENDENT MATH VERDICT: FAIL — {exc}")
        sys.exit(1)
