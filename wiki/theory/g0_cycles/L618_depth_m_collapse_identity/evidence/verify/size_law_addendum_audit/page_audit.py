#!/usr/bin/env python3
"""Page-coupled arithmetic and repair-license audit for the L618 addendum."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


DIGITS = [1, 1, 1, 2, 2, 3]


def convergents() -> tuple[list[int], list[int]]:
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    ps: list[int] = []
    qs: list[int] = []
    for a in DIGITS:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return ps, qs


def coefficients(ps: list[int], qs: list[int]) -> tuple[list[int], list[int]]:
    A = [0] * len(ps)
    B = [0] * len(ps)
    for n in range(2, len(ps)):
        A[n] = sum(
            3 ** (qs[n - 2] + (DIGITS[n] - 1 - t) * qs[n - 1])
            * 2 ** (t * ps[n - 1])
            for t in range(DIGITS[n])
        )
        B[n] = 2 ** (DIGITS[n] * ps[n - 1])
    return A, B


def continuant(r: int, j: int, A: list[int], B: list[int]) -> int:
    old, cur = 0, 1
    for n in range(r + 2, j + 1):
        old, cur = cur, A[n] * cur + B[n] * old
    return cur


def require(pattern: str, text: str, label: str) -> re.Match[str]:
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        raise AssertionError(f"missing or mutated page surface: {label}")
    return match


def integer(group: str) -> int:
    return int(group.replace(",", ""))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", required=True, type=Path)
    parser.add_argument("--license", required=True, type=Path)
    args = parser.parse_args()
    page = args.page.read_text()
    normalized_page = " ".join(page.split())
    license_text = args.license.read_text()
    ps, qs = convergents()
    A, B = coefficients(ps, qs)

    k35 = continuant(3, 5, A, B)
    d5 = abs(2 ** ps[5] - 3 ** qs[5])
    match = require(
        r"K_\{3,5\}\s*=\s*([0-9,]+).*?4 K_\{3,5\}\s*=\s*([0-9,]+)\s*<\s*\|D_5\|\s*=\s*([0-9,]+)",
        page,
        "raw (3,5) base witness and direction",
    )
    printed_k, printed_4k, printed_d = map(integer, match.groups())
    if (printed_k, printed_4k, printed_d) != (k35, 4 * k35, d5):
        raise AssertionError(
            f"(3,5) witness mismatch printed={(printed_k, printed_4k, printed_d)} "
            f"actual={(k35, 4 * k35, d5)}"
        )
    if not 4 * k35 < d5:
        raise AssertionError("(3,5) repaired direction is arithmetically false")

    k24 = continuant(2, 4, A, B)
    t24, rem = divmod(k24, 3 ** qs[2])
    if rem:
        raise AssertionError("T_2,4 stripping is not exact")
    d4 = abs(2 ** ps[4] - 3 ** qs[4])
    match = require(
        r"4 T_\{2,4\}\s*=\s*([0-9,]+)\s*<\s*([0-9,]+)\s*=\s*\|D_4\|",
        page,
        "stripped (2,4) base witness and direction",
    )
    printed_4t, printed_d4 = map(integer, match.groups())
    if (printed_4t, printed_d4) != (4 * t24, d4) or not 4 * t24 < d4:
        raise AssertionError(
            f"(2,4) witness mismatch printed={(printed_4t, printed_d4)} "
            f"actual={(4 * t24, d4)}"
        )

    require(r"unique odd term\s+is\s+`A_3 A_2 = 153`", page, "odd-term repair")
    require(r"perfect matching contributes\s+`B_3 = 64`,\s*even", page, "perfect-matching repair")
    if (A[3] * A[2], B[3], continuant(0, 3, A, B)) != (153, 64, 217):
        raise AssertionError("independent matching fixture reconstruction failed")

    for surface in (
        "135/135 pairs",
        "exception lists gate the exit code",
        "manifest lists exactly the committed files",
        "arithmetic backend version rides the receipt",
    ):
        if surface not in normalized_page:
            raise AssertionError(f"missing claimed repair surface: {surface}")

    # The preceding review expressly found this sentence unquantified.  The repaired page still
    # asserts it, but neither m2/m3 nor the configuration inventory is defined.
    if "F := m2 + alpha m3" not in normalized_page or "for every configuration" not in normalized_page:
        raise AssertionError("the F-cap surface the preceding review named is absent instead of auditable")
    m2_defined = bool(re.search(r"(?:m2|m_2)\s*:=", page))
    m3_defined = bool(re.search(r"(?:m3|m_3)\s*:=", page))
    config_defined = bool(re.search(r"configuration\s+(?:means|is defined as|:=)", page, re.I))
    if m2_defined or m3_defined or config_defined:
        raise AssertionError(
            "expected residual F-cap defect no longer present; regrade the repaired definition"
        )
    if "not defined anywhere in the frozen L618 subtree" not in license_text:
        raise AssertionError("the preceding review's excerpt does not contain the cited F-cap finding")

    # Exact witness for the preceding review's dual-reading warning on O(3).
    q12, q13, q14 = 111202, 190537, 10590737
    if not (2**24 * q12 < q13 * q14 < 2**25 * q12):
        raise AssertionError("O(3) exact bracket witness failed")
    if "O(3)" not in page:
        raise AssertionError("dual-reading O(3) surface disappeared")

    print(
        "PAGE_ARITHMETIC PASS base_raw=(3,5) "
        f"4K={4*k35}<D5={d5} base_stripped=(2,4) 4T={4*t24}<D4={d4}"
    )
    print("MATCHING_REPAIR PASS odd=153 perfect=64 K_0_3=217")
    print(
        "REFUTATION F_CAP_UNDEFINED: page still quantifies every configuration "
        "but defines neither configuration nor m2/m3; the preceding review named this surface"
    )
    print(
        "O3_DUAL_READING witness: 2^24*q12 < q13*q14 < 2^25*q12, "
        "so the displayed main term misses M by strictly between 3 and 4 bits"
    )


if __name__ == "__main__":
    main()
