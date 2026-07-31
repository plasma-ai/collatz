#!/usr/bin/env python3
"""Exact, disjoint rational brackets for the lot-6 corner numbers."""

from __future__ import annotations

import argparse
import ast
import re
from fractions import Fraction
from pathlib import Path


def neg_log1m(t: Fraction, terms: int = 430) -> tuple[Fraction, Fraction]:
    """Bounds -log(1-t) by its positive Taylor series and a geometric tail."""
    if not 0 < t < 1:
        raise ValueError(t)
    power = t
    total = Fraction(0)
    for n in range(1, terms + 1):
        total += power / n
        power *= t
    tail = power / ((terms + 1) * (1 - t))
    return total, total + tail


def assignments(path: Path) -> dict[str, int]:
    tree = ast.parse(path.read_text())
    out: dict[str, int] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                value = ast.literal_eval(node.value)
            except Exception:
                continue
            if isinstance(value, int):
                out[node.targets[0].id] = value
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", type=Path, required=True)
    ap.add_argument("--addendum", type=Path, required=True)
    args = ap.parse_args()
    page = args.page.read_text()
    vals = assignments(args.addendum)
    k = vals["K_C"]
    a = vals["A_C"]
    xstar = vals["XSTAR"]

    m = re.search(
        re.escape(r"- \(\Delta>2^{A-") + r"(\d+)" + re.escape(r"}\)"), page
    )
    if not m:
        print("NUMERIC_FAIL cannot parse displayed Delta bracket")
        return 1
    b = int(m.group(1))
    hm = re.search(r"H\(1261/2000\)<([0-9.]+)", page)
    if not hm:
        print("NUMERIC_FAIL cannot parse entropy threshold")
        return 1
    h_threshold = Fraction(hm.group(1))

    ln2_lo, ln2_hi = neg_log1m(Fraction(1, 2))
    ln32_lo, ln32_hi = neg_log1m(Fraction(1, 3))
    ln3_lo, ln3_hi = ln2_lo + ln32_lo, ln2_hi + ln32_hi
    lam_lo, lam_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo
    d_lo, d_hi = a - k * lam_hi, a - k * lam_lo
    if not 0 < d_lo < d_hi:
        print("NUMERIC_FAIL corner is not bracketed above log2(3)")
        return 1
    x_lo, x_hi = d_lo * ln2_lo, d_hi * ln2_hi
    if not 0 < x_lo < x_hi < 1:
        print("NUMERIC_FAIL exponential gap bracket")
        return 1

    # e^x - 1 is between x and x/(1-x), while e^x < 1/(1-x).
    delta_lower_cert = x_lo * (1 << b) > 1 / (1 - x_hi)
    delta_upper_counter = x_hi / (1 - x_hi) * (1 << b) < 1
    if not delta_lower_cert:
        relation = "false" if delta_upper_counter else "not-certified"
        print(f"NUMERIC_FAIL displayed Delta > 2^(A-{b}) is {relation}")
        return 1

    if not (x_lo * (1 << 74) > 1 and x_hi / (1 - x_hi) * (1 << 73) < 1):
        print("NUMERIC_FAIL Theta bracket 2^73 < Theta < 2^74")
        return 1

    q = Fraction(1261, 2000)
    nq_lo, nq_hi = neg_log1m(1 - q)
    n739_lo, n739_hi = neg_log1m(Fraction(261, 1000))
    n1q_lo, n1q_hi = ln2_lo + n739_lo, ln2_hi + n739_hi
    entropy_lo = (q * nq_lo + (1 - q) * n1q_lo) / ln2_hi
    entropy_hi = (q * nq_hi + (1 - q) * n1q_hi) / ln2_lo
    if not entropy_hi < h_threshold:
        relation = "false" if entropy_lo > h_threshold else "not-certified"
        print(
            f"NUMERIC_FAIL H(1261/2000) < {float(h_threshold)} is {relation}; "
            f"lower~{float(entropy_lo):.12f} upper~{float(entropy_hi):.12f}"
        )
        return 1
    if not (2 * k > a and k * 2000 > 1261 * a):
        print("NUMERIC_FAIL entropy monotonicity application")
        return 1
    margin = a * (1 - h_threshold) - b
    if margin <= Fraction(16_166, 10_000) * 10**19:
        print("NUMERIC_FAIL printed count margin")
        return 1

    c_star = (a - 74) // 74
    normalized = page.replace(r"\,", "")
    if str(c_star) not in normalized:
        print("NUMERIC_FAIL displayed c* mismatch", c_star)
        return 1

    # Exact counterexample to the purported c*+1 maximality/control.
    # X* < (15/16)2^74, and the 11 extra binary powers are overwhelmed by
    # just 120 copies of 15/16 (c*+1 is vastly larger than 120).
    c1 = c_star + 1
    if not xstar < 15 * (1 << 70):
        print("NUMERIC_FAIL tight X* rational upper bound")
        return 1
    if 74 * c1 != (a - 74) + 11:
        print("NUMERIC_FAIL c* remainder arithmetic")
        return 1
    if not (c1 >= 120 and 15**120 * (1 << 11) < 16**120):
        print("NUMERIC_FAIL elementary c*+1 comparison")
        return 1

    print(
        "NUMERIC_PASS "
        f"Delta>2^(A-{b}); H in ({float(entropy_lo):.15f},"
        f"{float(entropy_hi):.15f}) < {float(h_threshold):.6f}; "
        f"margin>{float(margin):.6e} bits"
    )
    print(
        "REFUTATION c_star_plus_actual: exact chain proves "
        "Delta > 2^(A-74) > (X*)^(c*+1); the built-in c-star-plus "
        "control only breaks the coarse 74*c <= A-74 proof template"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
