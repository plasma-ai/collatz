#!/usr/bin/env python3
"""Independent two-precision audit of the two profile JSON files."""

from __future__ import annotations

import argparse
import json
import re
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
Q42 = 127_940_101_513_462_006_853
P42 = 202_780_263_237_295_321_099


def calculate(path: Path, precision: int) -> dict[str, object]:
    data = json.loads(path.read_text())
    blocks = [tuple(map(int, row)) for row in data["blocks"]]
    with localcontext() as ctx:
        ctx.prec = precision
        ln2 = Decimal(2).ln()
        delta = Decimal(3).ln() / ln2
        d = Decimal(A) - Decimal(K) * delta
        epsilon = (d * ln2).exp() - 1

        pk = pa = 0
        normalized = Decimal(0)
        drifts: list[Decimal] = []
        strict_nums: list[int] = []
        for index, (k, e) in enumerate(blocks):
            exponent = Decimal(pa) - Decimal(pk) * delta
            if exponent > -Decimal(precision * 5):
                normalized += Decimal(2) ** exponent * (
                    Decimal(1) - (Decimal(2) / 3) ** k
                )
            pk += k
            pa += k + e
            drift = Decimal(K - pk) * delta - Decimal(A - pa)
            drifts.append(drift)
            if index + 1 < len(blocks):
                # p42/q42 < log2(3) < A/K and A*Q42-K*P42=1.
                # The strict integer numerator used on the page is one below
                # q42*(remaining A)-p42*(remaining K).
                strict_nums.append(Q42 * (A - pa) - P42 * (K - pk) - 1)

        fixed_point = normalized / epsilon
        w = (fixed_point + 1).ln() / ln2
        r1_margins: list[Decimal] = []
        for k, e in blocks:
            r1_margins.append(w - k)
            base = w + Decimal(k) * delta - Decimal(k + e)
            if base < precision * 4:
                correction = (
                    Decimal(1)
                    + (Decimal(1) - Decimal(2) ** (-e)) * Decimal(2) ** (-base)
                ).ln() / ln2
            else:
                correction = Decimal(0)
            w = base + correction

        return {
            "data": data,
            "blocks": blocks,
            "sum_k": pk,
            "sum_a": pa,
            "normalized": normalized,
            "fixed_point": fixed_point,
            "min_strict_num": min(strict_nums),
            "max_prefix_drift": max(-v for v in drifts[:-1]),
            "min_r1_bits": min(r1_margins),
            "closure_w": w,
        }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", type=Path, required=True)
    ap.add_argument("--profile", type=Path, required=True)
    ap.add_argument("--profile-b", type=Path, required=True)
    args = ap.parse_args()
    page = args.page.read_text()
    dm = re.search(r"proper-prefix drift numerator\s*\n?\s*([0-9]+) over", page)
    if not dm:
        print("PROFILE_FAIL missing page drift numerator")
        return 1
    displayed_drift = int(dm.group(1))
    rm = re.search(r"minimum R1 margin numerator\s*\n?\s*([0-9]+)", page)
    if not rm:
        print("PROFILE_FAIL missing page R1 numerator")
        return 1
    displayed_r1 = int(rm.group(1))

    runs = []
    for path in (args.profile, args.profile_b):
        lo = calculate(path, 90)
        hi = calculate(path, 180)
        if lo["sum_k"] != K or lo["sum_a"] != A or len(lo["blocks"]) != 184:
            print("PROFILE_FAIL cell totals", path.name)
            return 1
        if lo["blocks"][-2:] != [(48, 30), (48, 30)]:
            print("PROFILE_FAIL terminal suffix", path.name)
            return 1
        if lo["min_strict_num"] != displayed_drift:
            print(
                f"PROFILE_FAIL drift numerator {path.name}: "
                f"computed={lo['min_strict_num']} displayed={displayed_drift}"
            )
            return 1
        n90, n180 = lo["normalized"], hi["normalized"]
        if abs(n90 - n180) > Decimal("1e-68"):
            print("PROFILE_FAIL normalized sum precision disagreement", path.name)
            return 1
        bound = Decimal(25_322_779) / Decimal(18_743_296)
        if not Decimal(1) < n180 <= bound:
            print("PROFILE_FAIL normalized range", path.name, n180)
            return 1
        x = hi["fixed_point"]
        corner = hi["data"]["corner"]
        if not Decimal(corner["t0"]) < x <= Decimal(corner["Xstar"]):
            print("PROFILE_FAIL window", path.name, x)
            return 1
        stored = hi["data"]["exploratory_decimal_only"]["normalized_S_over_3K"]
        if str(n180)[:75] != stored[:75]:
            print("PROFILE_FAIL stored normalized prefix", path.name)
            return 1
        if hi["min_r1_bits"] <= 0:
            print("PROFILE_FAIL semantic R1 k_j <= log2(y_j+1)", path.name)
            return 1
        drift = hi["max_prefix_drift"]
        if not Decimal("7.850502e19") < drift < Decimal("7.850504e19"):
            print("PROFILE_FAIL interior drift", path.name, drift)
            return 1
        runs.append(hi)
        print(
            f"PROFILE_PASS {path.name} blocks=184 normalized={n180:.30f} "
            f"fixed_point={x:.24f} drift_num={hi['min_strict_num']} "
            f"min_R1_bits={hi['min_r1_bits']:.12f} "
            f"max_prefix_drift={drift:.6e}"
        )

    a_blocks, b_blocks = runs[0]["blocks"], runs[1]["blocks"]
    if not (
        a_blocks[0] == (32, 1)
        and a_blocks[1] == (40, 1)
        and b_blocks[0] == (31, 1)
        and b_blocks[1] == (41, 1)
        and a_blocks[2:] == b_blocks[2:]
    ):
        print("PROFILE_FAIL B is not the stated one-step transfer")
        return 1

    delta = Decimal(3).ln() / Decimal(2).ln()
    max_drift = max(v["max_prefix_drift"] for v in runs)
    print(
        "PROFILE_PRICING "
        f"two_adic~{max_drift:.6e} three_adic~{(max_drift/delta):.6e} "
        f"ratio_to_73~{(max_drift/73):.6e}; scope=two_profiles_only"
    )
    print(
        "PROFILE_NAMED_DEBT R1 semantic inequalities all pass, but the committed "
        f"package never defines the normalization behind its separate R1 margin "
        f"numerator {displayed_r1}; no equality to that undefined quantity is asserted"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
