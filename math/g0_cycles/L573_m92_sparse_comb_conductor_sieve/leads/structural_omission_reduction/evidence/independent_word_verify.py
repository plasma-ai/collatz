#!/usr/bin/env python3
"""No-import independent verifier for candidate_legal_word_probe.py.

The construction driver uses crossing-level G(s) coordinates and the L619
(f,b) recursion.  This verifier instead:

* derives S/3^K directly in normalized q=2/3 coordinates;
* derives b from the closed sum over even shortcut times;
* rebuilds the cyclic subset-sum reach and meet-in-the-middle count; and
* checks the construction artifacts against their SHA-256 manifest.

Standard library only.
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
D = XSTAR - T0
P = 17218217
Q = 2 * pow(3, -1, P) % P
S1 = 30
D0 = 4
CHANGING = tuple(range(20, 48))


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def subset_values(weights: tuple[int, ...]) -> list[int]:
    values = [0]
    for weight in weights:
        old = tuple(values)
        values.extend((value + weight) % P for value in old)
    return values


def build_prefix(levels: tuple[int, ...], length: int) -> tuple[int, ...]:
    excess = {levels[0]: D0}
    excess.update({level: 1 for level in levels[1:]})
    bits: list[int] = []
    j = 1
    while len(bits) < length:
        bits.append(1)
        bits.extend([0] * excess.get(j, 0))
        j += 1
    return tuple(bits[:length])


def direct_b(bits: tuple[int, ...]) -> tuple[int, int]:
    """Derive (f,b) from B=sum_even 2^i/3^f_i, not the recursion."""
    total_f = sum(bits)
    seen_f = 0
    b = 0
    for i, odd in enumerate(bits):
        if odd:
            seen_f += 1
        else:
            b += (1 << i) * 3 ** (total_f - seen_f)
    return total_f, b


def main() -> int:
    here = pathlib.Path(__file__).parent
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--construction-output",
        type=pathlib.Path,
        default=here / "candidate_word_output",
    )
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=here / "independent_word_output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object = "") -> None:
        checks.append(
            {"name": name, "pass": bool(condition), "detail": str(detail)}
        )
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    manifest_rows = []
    manifest_ok = True
    for line in (
        args.construction_output / "SHA256SUMS"
    ).read_text().splitlines():
        expected, name = line.split("  ", 1)
        actual = digest(args.construction_output / name)
        manifest_rows.append(
            {"name": name, "expected": expected, "actual": actual}
        )
        manifest_ok &= expected == actual
    check(
        "construction SHA256SUMS",
        manifest_ok,
        f"{len(manifest_rows)} files",
    )

    witness = json.loads(
        (args.construction_output / "witness.json").read_text()
    )
    recorded_growth = list(
        csv.DictReader(
            (args.construction_output / "residue_growth.csv").open()
        )
    )
    recorded_budgets = list(
        csv.DictReader(
            (args.construction_output / "prefix_budgets.csv").open()
        )
    )

    levels_list = [S1]
    for m in range(1, 91):
        levels_list.append(
            (84 * levels_list[-1]) // 53 + 70 - m
        )
    levels = tuple(levels_list)
    check(
        "independent recurrence and endpoints",
        len(levels) == 91
        and levels[:2] == (30, 116)
        and levels[-1] == 144062514742485083173,
        f"{levels[:2]} ... {levels[-1]}",
    )

    final_letter = L - (D0 + 90) + 1
    min_separation = min(
        levels[m] - levels[m - 1] - 1
        for m in range(1, 91)
    )
    check(
        "independent corner structure",
        final_letter == 120287136981023372016
        and min_separation >= 1
        and K - levels[-1] >= 2,
        f"a_K={final_letter}, separation reserve={min_separation}",
    )
    check(
        "independent strip and L574-avoidance",
        levels[0] <= 43
        and levels[1] <= 141
        and levels[0] > 28
        and D0 > 1,
        "(43,141 is used only at computational-evidence provenance)",
    )
    depth20_population = (
        (XSTAR + 1) // 2**20 - (T0 + 1) // 2**20
    )
    check(
        "independent depth-20 door-bar population",
        depth20_population
        == 5720670179806640
        > 5_000_000_000_000_000,
        depth20_population,
    )

    # Use the worst local shift directly, independently of the construction's
    # selected-index representation.
    gap_margins = []
    changing = set(CHANGING)
    for m in range(1, 91):
        next_level = levels[m] + (1 if m + 1 in changing else 0)
        gap_margins.append(
            84 * levels[m - 1] + 53 * 73 - 53 * (next_level + m)
        )
    gap_margins.append(
        84 * levels[-1] + 53 * 73 - 53 * (K + 91)
    )
    check(
        "independent L575 power margins",
        min(gap_margins) == 106,
        min(gap_margins),
    )
    ballot_margins = [
        31 * level - 53 * (D0 + m - 1)
        for m, level in enumerate(levels, 1)
    ]
    check(
        "independent strict-min-rotation margins",
        min(ballot_margins) == 718,
        min(ballot_margins),
    )

    first_num = (2**D0 - 1) * 2**S1
    first_den = 3**S1
    negative_power = 74 + (D0 + 90) - K // 3
    lower = (
        T0 * first_num > (2**58 + 1) * first_den
        and negative_power < 0
    )
    tail_margin = min(
        level // 3 - (D0 + m - 2)
        for m, level in enumerate(levels[1:], 2)
    )
    upper_den = first_den * 2**tail_margin
    upper_num = (
        first_den * 2**tail_margin
        + first_num * 2**tail_margin
        + 90 * first_den
    )
    upper = (T0 + 1) * upper_num < XSTAR * upper_den
    check(
        "independent live-window sandwich",
        lower and upper and tail_margin == 34,
        f"negative exponent={negative_power}, tail margin={tail_margin}",
    )

    bits = build_prefix(levels, 122)
    budget_ok = True
    budget_match = True
    direct_rows = []
    for k in range(2, 123):
        f, b = direct_b(bits[:k])
        lhs = b * T0
        rhs = (D + 1) * 3**f
        budget_ok &= lhs < rhs
        record = recorded_budgets[k - 2]
        budget_match &= (
            int(record["k"]) == k
            and int(record["f"]) == f
            and int(record["b"]) == b
            and int(record["lhs"]) == lhs
            and int(record["rhs"]) == rhs
        )
        direct_rows.append((k, rhs - lhs))
    check(
        "independent direct-sum L619 budgets",
        budget_ok,
        f"least slack={min(direct_rows, key=lambda row: row[1])}",
    )
    check("budget artifact agrees with direct sum", budget_match)

    # Direct normalized-q derivation:
    #
    # S/3^K = 1 - 2^J q^K
    #         + (2^D0-1) q^s1
    #         + sum_{m=2}^91 2^(D0+m-2) q^s_m.
    j_total = D0 + 90
    normalized = (
        1
        - pow(2, j_total, P) * pow(Q, K, P)
        + (pow(2, D0, P) - 1) * pow(Q, levels[0], P)
    ) % P
    for m, level in enumerate(levels[1:], 2):
        normalized = (
            normalized
            + pow(2, D0 + m - 2, P) * pow(Q, level, P)
        ) % P
    base = pow(3, K, P) * normalized % P
    check(
        "normalized-q base residue",
        base == witness["family"]["base_residue"] == 5643540,
        base,
    )

    weights = []
    for m in CHANGING:
        exponent = D0 + m - 2
        level = levels[m - 1]
        delta_normalized = (
            pow(2, exponent, P)
            * pow(Q, level, P)
            * (Q - 1)
        ) % P
        weights.append(pow(3, K, P) * delta_normalized % P)
    weights_t = tuple(weights)

    universe = (1 << P) - 1
    reach = 1
    growth = []
    for weight in weights_t:
        translated = (
            (reach << weight) | (reach >> (P - weight))
        ) & universe
        reach |= translated
        growth.append(reach.bit_count())
    recorded_counts = [
        int(row["reachable_residues"]) for row in recorded_growth
    ]
    recorded_weights = [
        int(row["weight_mod_p"]) for row in recorded_growth
    ]
    check(
        "independent seam weights",
        list(weights_t) == recorded_weights,
    )
    check(
        "independent full residue reach",
        reach == universe
        and growth == recorded_counts
        and growth[-1] == P,
        growth[-2:],
    )

    left = subset_values(weights_t[:14])
    right = subset_values(weights_t[14:])
    right_counts = Counter(right)
    target = (-base) % P
    zero_hits = sum(
        right_counts[(target - value) % P] for value in left
    )
    check("independent zero-hit count", zero_hits == 16, zero_hits)

    mask = int(witness["zero_witness"]["mask_decimal"])
    residue = (
        base
        + sum(
            weight
            for j, weight in enumerate(weights_t)
            if (mask >> j) & 1
        )
    ) % P
    chosen = [
        CHANGING[j] for j in range(28) if (mask >> j) & 1
    ]
    check(
        "published witness mask",
        mask == 0x5280D7
        and residue == 0
        and chosen
        == witness["zero_witness"]["shifted_deviation_indices"],
        f"mask=0x{mask:x}, residue={residue}",
    )

    check(
        "scope text refuses integer realizability",
        "not asserted" in witness["scope"]
        and witness["conductor"]["v_p_Delta"] == 1,
    )

    passed = sum(bool(row["pass"]) for row in checks)
    report = {
        "outcome_label": "Computational evidence",
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
        "construction_manifest": manifest_rows,
        "base_residue": base,
        "zero_hits": zero_hits,
        "last_reach_counts": growth[-2:],
    }
    report_path = args.output_dir / "verify_result.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    (args.output_dir / "SHA256SUMS").write_text(
        f"{digest(report_path)}  {report_path.name}\n"
    )
    print()
    print(f"{passed}/{len(checks)} independent checks passed")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
