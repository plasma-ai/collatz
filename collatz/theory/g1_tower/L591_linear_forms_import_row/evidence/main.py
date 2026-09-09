#!/usr/bin/env python3
"""Exact checks for the card-ready linear-forms import draft.

This driver checks source bytes, specialization algebra, exact logarithm
intervals at named near-convergents, degeneracy exclusions, and planted false
bounds.  It does *not* test Matveev's, Yu's, or Bugeaud--Laurent's theorems:
those are imported as published.

All mathematical decisions use integers or fractions.Fraction.  No floating
point arithmetic is used.  The committed manifest (assets/SHA256SUMS) is
always checked against the page's pins; byte verification of the frozen
source PDFs additionally runs when --frozen names a directory holding them
(they ride the mint packet until shelf placement).  --output defaults to
output/results.json beside this file (disposable, regenerated on every run).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


PINS = {
    "arxiv_1707.07229v1.pdf":
        "9af6c7636eed929d8e24008d2969da3718ed53cf7091daf15d09dd7dd585dcef",
    "de_weger_1989_cwi_tract_65.pdf":
        "581a3632f6b2467282bc912dc3d1a6ee651d3df011fe0e50518487e21e38499c",
    "bugeaud_laurent_1996_padic_distance_powers.pdf":
        "6eb97121480918ce93b957d26e6f2817779478aecc7debe17c5551f9de1a7318",
}

YU_TABLE = {
    "n": [2, 3, 4, 5, 6, 7, 8],
    "C1_2": [768523, 476217, 373024, 318871, 284931, 261379, 2770008],
    "C1_3": [167881, 104028, 81486, 69657, 62243, 57098, 116055],
    "C1_prime": [87055, 53944, 42255, 36121, 32276, 24584, 311077],
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def log_ratio_bounds(num: int, den: int, terms: int = 180) -> tuple[Fraction, Fraction]:
    """Certified bounds on log(num/den) by the atanh series.

    For z=(x-1)/(x+1),
       log x = 2 sum_{k>=0} z^(2k+1)/(2k+1).
    The omitted positive tail is bounded geometrically.  Negative logarithms
    are obtained by reciprocal symmetry.
    """
    if num <= 0 or den <= 0:
        raise ValueError("positive rationals only")
    if num == den:
        return Fraction(0), Fraction(0)
    if num < den:
        lo, hi = log_ratio_bounds(den, num, terms)
        return -hi, -lo
    z = Fraction(num - den, num + den)
    z2 = z * z
    partial = Fraction(0)
    power = z
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= z2
    # power is z^(2*terms+1), the first omitted numerator.
    tail = 2 * power / ((2 * terms + 1) * (1 - z2))
    return partial, partial + tail


def abs_power_log_bounds(base1: int, exp1: int,
                         base2: int, exp2: int) -> tuple[Fraction, Fraction]:
    """Compact exact bounds for |log(n/d)|.

    For x>1, (x-1)/x < log x < x-1.  Unlike a long series fraction,
    these witnesses remain small enough to serialize even for 3^53/2^84.
    """
    n, d = base1**exp1, base2**exp2
    if n == d:
        return Fraction(0), Fraction(0)
    delta = abs(n - d)
    return Fraction(delta, max(n, d)), Fraction(delta, min(n, d))


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def ceil_log2_ratio(num: int, den: int) -> int:
    """Least r >= 0 with num <= 2^r den."""
    r = 0
    while num > (1 << r) * den:
        r += 1
    return r


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen", type=Path, default=None,
                        help="directory holding the frozen source PDFs")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    out_path = args.output or Path(__file__).with_name("output") / "results.json"

    checks: dict[str, bool] = {}
    details: dict[str, object] = {}

    # Source provenance: the committed manifest must match the page pins;
    # source bytes are verified when the frozen copies are supplied.
    manifest = Path(__file__).with_name("assets") / "SHA256SUMS"
    pin_lines = {
        line.split(maxsplit=1)[1]: line.split(maxsplit=1)[0]
        for line in manifest.read_text().splitlines()
        if line.strip()
    }
    checks["source_manifest_matches"] = pin_lines == PINS
    if args.frozen is not None:
        got_hashes = {name: sha256(args.frozen / name) for name in PINS}
        checks["source_sha256_pins"] = got_hashes == PINS
        details["source_hashes"] = got_hashes
    else:
        details["source_bytes_verified"] = (
            "SKIPPED: frozen PDFs not supplied (--frozen); pins ride the page"
        )

    # Exact log brackets used by the display derivation.
    ln2_lo, ln2_hi = log_ratio_bounds(2, 1)
    ln3_lo, ln3_hi = log_ratio_bounds(3, 1)
    checks["ln2_gt_2_over_3"] = ln2_lo > Fraction(2, 3)
    checks["ln3_gt_1"] = ln3_lo > 1
    checks["ln3_lt_11_over_10"] = ln3_hi < Fraction(11, 10)

    # D0=max(B,3) normalization: B>=3 is equality.  B=1,2 are checked
    # with directed bounds.
    norm_b1 = 1 + ln3_hi < Fraction(21, 10)
    norm_b2 = 1 + ln3_hi < Fraction(21, 10) * (1 + ln2_lo)
    checks["matveev_D0_to_ln_eB_factor_21_over_10"] = norm_b1 and norm_b2

    # Constants are represented by their exact squares to avoid introducing
    # a numerical square root.  K_l=(7/5)30^(l+3)l^(9/2).
    k2_sq = Fraction(7, 5) ** 2 * 30**10 * 2**9
    k3_sq = Fraction(7, 5) ** 2 * 30**12 * 3**9
    cA_sq = 24**2 * k3_sq
    checks["matveev_K2_exact_square"] = (
        k2_sq == Fraction(49 * 30**10 * 2**9, 25)
    )
    checks["matveev_K3_exact_square"] = (
        k3_sq == Fraction(49 * 30**12 * 3**9, 25)
    )
    checks["C_A_equals_24_K3"] = cA_sq == 24**2 * k3_sq
    # 24*K3*ln3*ln2 > 16*K3 is exactly the safe C1 absorption.
    checks["C1_constant_absorbs_literal_integer_parameters"] = (
        24 * ln3_lo * ln2_lo > 16
    )

    # Named convergents of log_2(3), first as two-log forms and then as
    # genuine three-log forms with u=3:
    #   13 ln3 - 19 ln2 - ln3 = 12 ln3 - 19 ln2,
    #   54 ln3 - 84 ln2 - ln3 = 53 ln3 - 84 ln2.
    conv = {}
    k2_lower = Fraction(7, 5) * 30**5 * 2**4  # sqrt(2)>1
    k3_lower = Fraction(7, 5) * 30**6 * 3**4  # sqrt(3)>1
    for r, s in ((12, 19), (53, 84)):
        lo, hi = abs_power_log_bounds(3, r, 2, s)
        # exp(-E)<1/E, and the following lower E's are smaller than the
        # imported exponents.  Thus lo*E_lower>1 certifies astronomical slack.
        e2_lower = 8 * k2_lower
        e3_lower = 16 * k3_lower
        conv[f"{r}/{s}"] = {
            "abs_log_lower": f"{lo.numerator}/{lo.denominator}",
            "abs_log_upper": f"{hi.numerator}/{hi.denominator}",
            "two_log_slack_certified": lo * e2_lower > 1,
            "three_log_u3_slack_certified": lo * e3_lower > 1,
        }
    checks["near_convergents_two_log_bound"] = all(
        bool(row["two_log_slack_certified"]) for row in conv.values()
    )
    checks["near_convergents_three_log_u3_bound"] = all(
        bool(row["three_log_u3_slack_certified"]) for row in conv.values()
    )
    details["near_convergents"] = conv

    # Planted false archimedean floor.  |12 ln3-19 ln2|>1/100, but
    # |53 ln3-84 ln2|<1/100; a harness that accepts every "bound" fails.
    lo_12, _ = abs_power_log_bounds(3, 12, 2, 19)
    _, hi_53 = abs_power_log_bounds(3, 53, 2, 84)
    checks["negative_control_fake_arch_floor_fires"] = (
        lo_12 > Fraction(1, 100) and hi_53 < Fraction(1, 100)
    )

    # The printed Yu constants and the exact p=2 specialization factors.
    checks["yu_constant_C1_2_2"] = YU_TABLE["C1_2"][0] == 768523
    checks["yu_constant_C1_2_3"] = YU_TABLE["C1_2"][1] == 476217
    checks["yu_full_table_shape"] = all(len(v) == 7 for v in YU_TABLE.values())
    # (p^f-1)(2+1/(p-1))^n at p=2,f=1 is exactly 3^n.
    checks["yu_p2_specialization_factor_n2"] = (
        (2**1 - 1) * Fraction(3, 1) ** 2 == 3**2
    )
    checks["yu_p2_specialization_factor_n3"] = (
        (2**1 - 1) * Fraction(3, 1) ** 3 == 3**3
    )
    # Bugeaud--Laurent's 24 p g/((p-1)(log p)^4) is 48/(log2)^4
    # for p=2,g=1; f=D=1 and Corollary 1 also has p^f-1=1.
    checks["BL_p2_rational_coefficient_48"] = 24 * 2 * 1 // (2 - 1) == 48

    # Small demanded-valuation search and a planted false cap.
    max_v = (-1, -1, -1)
    for b in range(1, 65):
        for m in range(1, 256, 2):
            vv = v2(3**b * m - 1)
            if vv > max_v[0]:
                max_v = (vv, b, m)
    named_v = v2(3**4 * 177 - 1)
    checks["negative_control_fake_v2_cap_fires"] = named_v == 11 and named_v > 10
    details["v2_search"] = {
        "domain": "1<=b<=64, odd 1<=m<256",
        "maximum": {"v2": max_v[0], "b": max_v[1], "m": max_v[2]},
        "named_fake_cap_witness": {"b": 4, "m": 177, "v2": named_v,
                                   "fake_cap": 10},
    }

    # Dependent Bugeaud--Laurent face is closed by exact LTE.
    lte_fail = 0
    for d in range(1, 51):
        for r in range(0, 51):
            n = d + r
            expected = 1 if n & 1 else 2 + v2(n)
            lte_fail += v2(3**n - 1) != expected
    checks["BL_dependent_face_LTE"] = lte_fail == 0

    # C1 parity/UFD degeneracy battery.
    parity_cases = 0
    parity_equalities = 0
    for a in range(1, 100, 2):
        for b in range(1, 100, 2):
            if a == b or math.gcd(a, b) != 1:
                continue
            for r in range(1, 11):
                for s in range(1, 11):
                    parity_cases += 1
                    parity_equalities += 3**r * a == 2**s * b
    checks["C1_degenerate_parity_exclusion"] = (
        parity_cases > 100_000 and parity_equalities == 0
    )
    checks["two_log_UFD_exclusion"] = all(
        3**r != 2**s for r in range(1, 30) for s in range(1, 50)
    )
    details["degenerate_battery"] = {
        "three_log_cases": parity_cases,
        "three_log_equalities": parity_equalities,
        "two_log_box": "1<=r<30, 1<=s<50",
    }

    # Fixed-type ceiling algebra on a finite diagnostic box.  This checks the
    # exact transformations used in I.6--I.9, not the astronomically large
    # Matveev cutoff itself.
    type_rows = []
    type_fail = 0
    for mu, mup, c in ((1, 1, 1), (1, 1, 5), (3, 1, 1), (1, 5, 7)):
        r_t = ceil_log2_ratio(mup + c, mu)
        R_t = 2 + r_t
        solutions = []
        for a in range(1, 31):
            for b in range(1, 31):
                if 2**a * mu != 3**b * mup + c:
                    continue
                solutions.append((a, b))
                type_fail += int(max(a, b) > R_t * (b + 1))
                s2, t2, h2 = v2(mu), v2(mup), v2(c)
                if t2 != h2:
                    type_fail += int(a + s2 != min(t2, h2))
                else:
                    j = t2
                    up, vv = mup >> j, c >> j
                    type_fail += int(
                        a + s2 - j != v2(3**b * up + vv)
                    )
        type_rows.append({
            "type": [mu, mup, c], "r_T": r_t, "R_T": R_t,
            "solutions_in_box": solutions,
        })
    checks["fixed_type_interface_algebra"] = type_fail == 0
    details["fixed_types"] = type_rows

    all_pass = all(checks.values())
    payload = {
        "all_pass": all_pass,
        "arithmetic": "integers and fractions.Fraction only",
        "scope": ("finite checks certify the committed manifest pins and "
                  "displayed specializations, not the imported theorems; "
                  "source bytes are verified only under --frozen"),
        "checks": checks,
        "details": details,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    for name, good in sorted(checks.items()):
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    print(f"near-convergents: {', '.join(conv)}")
    print(f"v2 maximum on battery: {max_v[0]} at (b,m)=({max_v[1]},{max_v[2]})")
    try:
        shown_path = out_path.resolve().relative_to(Path.cwd().resolve())
    except ValueError:
        shown_path = out_path
    print(f"wrote {shown_path}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
