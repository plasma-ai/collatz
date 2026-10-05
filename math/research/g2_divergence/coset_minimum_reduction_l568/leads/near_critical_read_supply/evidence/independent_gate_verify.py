#!/usr/bin/env python3
"""Shared-nothing replay of the load-bearing 137.3 gate certificates."""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from pathlib import Path


def shortcut(n: int) -> int:
    if n & 1:
        return (3 * n + 1) >> 1
    return n >> 1


def gate(m: int, A: int) -> bool:
    return (1 << A) <= m < 3 * (1 << (A - 1)) and m % 3 == 2


def base(m: int, A: int, D: int) -> int:
    residue = m - (1 << A)
    return (-(D * residue % (1 << A))) % D


def carry_reads(m: int, A: int, D: int) -> tuple[int, ...]:
    b = base(m, A, D)
    ans: list[int] = []
    for h in range(A + 1):
        if h >= 6 and b & 1 and 64 * b < D:
            if ((m >> (h - 6)) & 127) == 64:
                ans.append(h)
        b = (b + (b & 1) * D) >> 1
    return tuple(ans)


def head_after(m: int, A: int, D: int, steps: int) -> int:
    b = base(m, A, D)
    for _ in range(steps):
        b = (b + (b & 1) * D) >> 1
    return b


def orbit_length(n: int, cap: int = 1_000_000) -> int:
    steps = 0
    while n != 1 and steps < cap:
        n = shortcut(n)
        steps += 1
    if n != 1:
        raise AssertionError("trajectory cap exhausted")
    return steps


class Audit:
    def __init__(self) -> None:
        self.n = 0
        self.bad: list[str] = []
        self.log: list[str] = []

    def check(self, label: str, condition: bool, shown: object) -> None:
        self.n += 1
        if not condition:
            self.bad.append(label)
        self.log.append(f"[{'ok' if condition else 'FAIL'}] {label}: {shown}")


def direct_dictionary(audit: Audit) -> dict[str, object]:
    compared = 0
    for A in range(3, 19):
        threshold = 1 << A
        from_orbit = {
            shortcut(n)
            for n in range(1, threshold, 2)
            if shortcut(n) >= threshold
        }
        from_formula = {
            m
            for m in range(threshold, 3 * (1 << (A - 1)))
            if m % 3 == 2
        }
        compared += len(from_orbit) + len(from_formula)
        audit.check(f"D{A} direct=formula", from_orbit == from_formula, (len(from_orbit), len(from_formula)))
    return {"A": [3, 18], "compared_cells": compared}


def independent_census(audit: Audit) -> dict[str, object]:
    A, D = 19, 7153
    H: set[int] = set()
    value = 1
    while value not in H:
        H.add(value)
        value = 2 * value % D
    audit.check("C order closes at 1", value == 1 and len(H) == 1705, len(H))

    sheet = Counter()
    read_hist = Counter()
    endpoints = Counter()
    lo, hi = 1 << A, 3 * (1 << (A - 1))
    for m in range(lo, hi):
        if m % 3 != 2:
            continue
        b = base(m, A, D)
        if b == 0 or math.gcd(b, D) != 1:
            label = "nonunit"
        elif b in H:
            label = "plus"
        elif (-b) % D in H:
            label = "twin"
        else:
            label = "other"
        sheet[label] += 1
        if label in {"plus", "twin"}:
            rs = carry_reads(m, A, D)
            read_hist[len(rs)] += 1
            endpoints.update(rs)

    expected_sheet = {"nonunit": 4082, "other": 41646, "plus": 21062, "twin": 20592}
    expected_reads = {0: 39412, 1: 2242}
    expected_endpoints = {7: 4, 8: 8, 9: 17, 10: 47, 11: 72, 12: 153, 13: 204, 14: 351, 15: 280, 16: 150, 17: 301, 19: 655}
    audit.check("C sheet census", dict(sorted(sheet.items())) == expected_sheet, dict(sorted(sheet.items())))
    audit.check("C read histogram", dict(sorted(read_hist.items())) == expected_reads, dict(sorted(read_hist.items())))
    audit.check("C endpoint histogram", dict(sorted(endpoints.items())) == expected_endpoints, dict(sorted(endpoints.items())))
    return {
        "sheet_counts": dict(sorted(sheet.items())),
        "read_histogram": dict(sorted(read_hist.items())),
        "endpoint_histogram": dict(sorted(endpoints.items())),
    }


def independent_near_pins(audit: Audit) -> dict[str, object]:
    A, K = 84, 53
    D = 3**K - (1 << A)
    pins = {
        "zero_twin": (24178516392292583494123520, (), 87),
        "zero_low_plus": (19342813113834066795300032, (), 388),
        "zero_low_twin": (19416613870764430478268608, (), 288),
        "read_plus": (25385135938253138803737152, (6, 35, 57), 317),
        "read_twin": (22374903516170496857582912, (6,), 358),
    }
    expected_heads = {
        "zero_low_plus": 38407155963971166382390,
        "zero_low_twin": 40432553845953101497875,
        "read_plus": 1,
        "read_twin": 401083000670626941219,
    }
    rows: dict[str, object] = {}
    for label, (m, wanted_reads, wanted_steps) in pins.items():
        n = (2 * m - 1) // 3
        got_reads = carry_reads(m, A, D)
        audit.check(f"N {label} gate/predecessor", gate(m, A) and shortcut(n) == m and n < (1 << A), (m, n))
        audit.check(f"N {label} reads", got_reads == wanted_reads, got_reads)
        if label in expected_heads:
            residue = m - (1 << A)
            h = (residue & -residue).bit_length() - 1
            audit.check(f"N {label} lowest endpoint/head", h == 6 and head_after(m, A, D, h) == expected_heads[label], (h, head_after(m, A, D, h)))
        got_steps = orbit_length(n)
        audit.check(f"N {label} trajectory", got_steps == wanted_steps, got_steps)
        rows[label] = {"m": m, "n": n, "base": base(m, A, D), "reads": list(got_reads), "steps": got_steps}

    zero_b = int(rows["zero_twin"]["base"])  # type: ignore[index]
    plus_b = int(rows["read_plus"]["base"])  # type: ignore[index]
    twin_b = int(rows["read_twin"]["base"])  # type: ignore[index]
    zero_low_plus_b = int(rows["zero_low_plus"]["base"])  # type: ignore[index]
    zero_low_twin_b = int(rows["zero_low_twin"]["base"])  # type: ignore[index]
    audit.check("N near-critical", 127 * D < (1 << A), (127 * D, 1 << A))
    audit.check("N zero twin exponent", (-zero_b) % D == pow(2, 237888980740158652780, D), zero_b)
    audit.check("N read plus exponent", plus_b == pow(2, 6, D), plus_b)
    audit.check("N read twin exponent", (-twin_b) % D == pow(2, 299, D), twin_b)
    audit.check("N zero-low plus exponent", zero_low_plus_b == pow(2, 85, D), zero_low_plus_b)
    audit.check("N zero-low twin exponent", (-zero_low_twin_b) % D == pow(2, 11, D), zero_low_twin_b)
    return {"A": A, "K": K, "D": D, "pins": rows}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).with_name("output"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    audit = Audit()
    payload = {
        "dictionary": direct_dictionary(audit),
        "census": independent_census(audit),
        "near_critical": independent_near_pins(audit),
    }
    verdict = "PASS" if not audit.bad else "FAIL"
    payload.update({"verdict": verdict, "checks": audit.n, "failures": audit.bad})
    audit.log.extend(
        [
            f"VERDICT: {verdict} ({audit.n} checks, {len(audit.bad)} failures)",
            "SCOPE: shared-nothing finite replay; no global-orbit inference.",
        ]
    )
    (args.output_dir / "independent_gate_verify.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    (args.output_dir / "independent_gate_verify.log").write_text("\n".join(audit.log) + "\n")
    print("\n".join(audit.log))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
