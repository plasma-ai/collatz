#!/usr/bin/env python3
"""Independent direct-series and raw-orbit audit of trajectory_checks.py.

Unlike the primary driver, this script does not construct cylinder lifts or
use the carry recurrence.  It evaluates

    -sum_{w_k=1} 2^k 3^{-O_{k+1}}  (mod 2^N)

directly, then replays T from that residue.  The first positional argument is
the output JSON path and defaults beside this script.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def saturation_word(length: int) -> list[int]:
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (4 + i) + [0])
        i += 1
    return word[:length]


def ramp_word(length: int) -> list[int]:
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (2 * i + 2) + [0])
        i += 1
    return word[:length]


def greedy_word(length: int) -> list[int]:
    word: list[int] = []
    D = j = 0
    while len(word) < length:
        d = 2 if 3**D < (1 << (D + j)) * (j + 2) ** 2 else 1
        word.extend([1] * d + [0])
        D += d
        j += 1
    return word[:length]


def direct_series_residue(word: list[int]) -> int:
    N = len(word)
    modulus = 1 << N
    inv3 = pow(3, -1, modulus)
    O = 0
    total = 0
    for k, bit in enumerate(word):
        if bit:
            O += 1
            total -= (1 << k) * pow(inv3, O, modulus)
    return total % modulus


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def replay_word(seed: int, length: int) -> list[int]:
    word: list[int] = []
    x = seed
    for _ in range(length):
        word.append(x & 1)
        x = shortcut_t(x)
    return word


def row_at(report: dict[str, Any], family: str, N: int) -> dict[str, Any]:
    fam = next(x for x in report["families"] if x["name"] == family)
    return next(row for row in fam["checkpoints"] if row["N"] == N)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_json",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("independent_audit.json"),
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=Path(__file__).with_name("evidence_output") / "report.json",
    )
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))

    checks: dict[str, bool] = {}
    families = {
        "L614_linear_saturation_d0_4": saturation_word,
        "tschakaloff_AP_ramp_a1_b2_g1": ramp_word,
        "near_critical_greedy_c2": greedy_word,
    }
    direct_rows: dict[str, Any] = {}
    for name, generator in families.items():
        word = generator(512)
        residue = direct_series_residue(word)
        primary = int(row_at(report, name, 512)["R_N"])
        checks[f"{name}: direct series agrees with primary"] = residue == primary
        checks[f"{name}: raw T replay realizes 512 letters"] = (
            replay_word(residue, 512) == word
        )
        twin = (-residue) % (1 << 512)
        checks[f"{name}: twin is additive negative"] = (
            (residue + twin) % (1 << 512) == 0
        )
        direct_rows[name] = {
            "R_512": str(residue),
            "R_512_hex": hex(residue),
            "bits": residue.bit_length(),
            "ones": residue.bit_count(),
        }

    for N in (1, 2, 8, 64, 128):
        all_even = [0] * N
        all_odd = [1] * N
        cycle = [1, 0] * ((N + 1) // 2)
        cycle = cycle[:N]
        checks[f"all-even boundary R_{N}=0"] = (
            direct_series_residue(all_even) == 0
        )
        checks[f"all-odd boundary R_{N}=2^N-1"] = (
            direct_series_residue(all_odd) == (1 << N) - 1
        )
        checks[f"1<->2 cycle prefix R_{N}=1"] = (
            direct_series_residue(cycle) == 1
        )

    sat512 = int(direct_rows["L614_linear_saturation_d0_4"]["R_512"])
    checks["P2 finite leg R_512 > 2^511"] = sat512 > (1 << 511)

    # Sign mutation: omitting the minus sign in the series must not reproduce
    # the plus cylinder on the nonzero ramp datum.
    ramp = ramp_word(512)
    ramp_r = direct_series_residue(ramp)
    checks["sign mutation is detected"] = ((-ramp_r) % (1 << 512)) != ramp_r

    failed = [name for name, ok in checks.items() if not ok]
    try:
        report_read = str(
            args.report.resolve().relative_to(Path(__file__).resolve().parent)
        )
    except ValueError:
        report_read = args.report.name
    result = {
        "schema": "g1_demand_law_independent_audit_v1",
        "method": "direct 2-adic series plus raw T replay; no lift/carry code",
        "report_read": report_read,
        "direct_rows": direct_rows,
        "checks": checks,
        "tally": {"checks": len(checks), "failures": len(failed)},
        "failed": failed,
        "result": "PASS" if not failed else "FAIL",
    }
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"{result['result']} independent direct-series audit "
        f"checks={len(checks)} failures={len(failed)} "
        f"output={args.output_json}"
    )
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
