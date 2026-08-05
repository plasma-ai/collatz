#!/usr/bin/env python3
"""Independent-formula verifier for the 2.7 corner-prime obstruction.

This script deliberately does not import the construction driver.  It derives
the carry residue in normalized q=2/3 coordinates rather than through G(s),
rebuilds the 28-shift reach bitset, recounts zero hits, checks the published
witness, and validates the construction driver's artifact manifest.

Usage:
    python independent_verify.py [--instrument-output DIR] [--output-dir DIR]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import sys
from collections import Counter


K = 205632218873398596256
A = 325919355854421968365
L = A - K
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
P = 17218217
Q = 2 * pow(3, -1, P) % P
D0 = 28
CHANGING = tuple(range(20, 48))


def digest(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def subset_values(weights: tuple[int, ...]) -> list[int]:
    values = [0]
    for w in weights:
        old = tuple(values)
        values.extend((x + w) % P for x in old)
    return values


def main() -> int:
    here = pathlib.Path(__file__).parent
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--instrument-output",
        type=pathlib.Path,
        default=here / "instrument_output",
    )
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=here / "output" / "independent",
    )
    ns = parser.parse_args()
    ns.output_dir.mkdir(parents=True, exist_ok=True)

    checks = []

    def ck(name: str, condition: bool, detail: object = "") -> None:
        checks.append({"name": name, "pass": bool(condition), "detail": str(detail)})
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    # Check the first run's recorded bytes before deriving anything.
    manifest_ok = True
    manifest_rows = []
    for line in (ns.instrument_output / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        actual = digest(ns.instrument_output / name)
        manifest_rows.append({"name": name, "expected": expected, "actual": actual})
        manifest_ok &= expected == actual
    ck("construction artifact SHA256SUMS", manifest_ok, f"{len(manifest_rows)} files")

    witness = json.loads((ns.instrument_output / "witness.json").read_text())
    growth_recorded = list(
        csv.DictReader((ns.instrument_output / "residue_growth.csv").open())
    )
    delta_mod_p = (pow(2, A, P) - pow(3, K, P)) % P
    delta_mod_p2 = (pow(2, A, P * P) - pow(3, K, P * P)) % (P * P)
    ck(
        "independent conductor valuation v_p(Delta)=1",
        delta_mod_p == 0
        and delta_mod_p2 != 0
        and witness["conductor"]["Delta_mod_p2"] == delta_mod_p2,
        delta_mod_p2,
    )

    # Rebuild block positions without using the construction module.
    places = [73]
    for j in range(1, 91):
        places.append((84 * places[-1]) // 53 + 70 - j)
    ck(
        "position recurrence and endpoints",
        len(places) == 91
        and places[0] == 73
        and places[-1] == 187089317496498582670,
    )

    # Independent structural and inequality audit.
    final_a = L - 117
    structural = (
        final_a >= 2
        and D0 + 90 + (final_a - 1) == L
        and all(places[j + 1] - places[j] >= 2 for j in range(90))
        and K - places[-1] >= 2
    )
    ck("weight A, 92 isolated blocks, positive final letter", structural, final_a)

    cap_min = min(
        [
            84 * places[j - 1]
            + 53 * 73
            - 53 * (places[j] + (1 if j + 1 in CHANGING else 0) + j)
            for j in range(1, 91)
        ]
        + [84 * places[-1] + 53 * 73 - 53 * (K + 91)]
    )
    ck("independent L575 sufficient-cap margins", cap_min == 109, cap_min)

    ballot_min = min(
        31 * places[j - 1] - 53 * (D0 + j - 1) for j in range(1, 92)
    )
    ck("independent strict-min-rotation margins", ballot_min == 779, ballot_min)

    frac_num = (2**D0 - 1) * 2**73
    frac_den = 3**73
    lower = (
        T0 * frac_num > (2**58 + 1) * frac_den
        and 74 + (D0 + 90) - K // 3 < 0
    )
    tail_margin = min(
        places[j - 1] // 3 - (D0 + j - 2) for j in range(2, 92)
    )
    upper = (
        tail_margin == 33
        and (T0 + 1) * frac_den
        + (T0 + 1) * frac_num
        + 90 * 2**41 * frac_den
        < XSTAR * frac_den
    )
    ck("independent live-window sandwich", lower and upper, tail_margin)

    # Normalize S by 3^K.  If u_1,...,u_J are the crossing levels, then
    #
    #   S/3^K = 1 + sum 2^(ell-1) q^u_ell - 2^J q^K.
    #
    # This is algebraically separate from the construction driver's G(s)
    # implementation.
    fixed_levels = [places[0]] * D0 + places[1:]
    j_total = len(fixed_levels)
    normalized = 1 - pow(2, j_total, P) * pow(Q, K, P)
    for ell, u in enumerate(fixed_levels):
        normalized = (normalized + pow(2, ell, P) * pow(Q, u, P)) % P
    base = pow(3, K, P) * normalized % P

    weights = []
    for block in CHANGING:
        # block m>=2 occurs at crossing-level index D0+m-1 (one-indexed),
        # hence coefficient exponent D0+m-2.
        exponent = D0 + block - 2
        s = places[block - 1]
        delta_normalized = pow(2, exponent, P) * pow(Q, s, P) * (Q - 1)
        weights.append(pow(3, K, P) * delta_normalized % P)
    weights_t = tuple(weights)
    ck(
        "normalized-q base agrees with construction output",
        base == witness["family"]["base_residue"] == 3359537,
        base,
    )

    # Rebuild the exact subset reach.  The rotation expression is written in
    # a different form from the construction script.
    universe = (1 << P) - 1
    reach = 1
    growth = []
    for shift in weights_t:
        translated = ((reach << shift) | (reach >> (P - shift))) & universe
        reach |= translated
        growth.append(reach.bit_count())
    recorded_counts = [int(row["reachable_residues"]) for row in growth_recorded]
    recorded_weights = [int(row["weight_mod_p"]) for row in growth_recorded]
    ck("independent residue-growth vector", growth == recorded_counts)
    ck("independent seam-weight vector", list(weights_t) == recorded_weights)
    ck(
        "independent full-residue saturation",
        reach == universe and growth[-2:] == [17212735, 17218217],
        growth[-2:],
    )

    # Independent meet-in-the-middle recount.
    left = subset_values(weights_t[:14])
    right = subset_values(weights_t[14:])
    right_mult = Counter(right)
    target = -base % P
    hit_count = sum(right_mult[(target - x) % P] for x in left)
    ck("independent zero-residue count", hit_count == 12, hit_count)

    mask = int(witness["zero_witness"]["mask_decimal"])
    residue = base
    chosen = []
    for j, w in enumerate(weights_t):
        if (mask >> j) & 1:
            residue = (residue + w) % P
            chosen.append(CHANGING[j])
    ck(
        "published witness mask",
        residue == 0
        and chosen == witness["zero_witness"]["shifted_deviation_indices"],
        f"0x{mask:x}",
    )

    # The bar consequence uses one exact-t=73 word as a descendant of every
    # all-odd prefix h<=72.
    ck(
        "all 71 all-odd bar depths have a zero-residue descendant",
        hit_count > 0 and places[0] == 73 and len(range(2, 73)) == 71,
    )

    passed = sum(bool(row["pass"]) for row in checks)
    report = {
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
        "construction_manifest": manifest_rows,
        "base_residue": base,
        "zero_hits": hit_count,
        "last_reach_counts": growth[-2:],
    }
    report_path = ns.output_dir / "verify_result.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    (ns.output_dir / "SHA256SUMS").write_text(
        f"{digest(report_path)}  {report_path.name}\n"
    )
    print()
    print(f"{passed}/{len(checks)} independent-formula checks passed")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
