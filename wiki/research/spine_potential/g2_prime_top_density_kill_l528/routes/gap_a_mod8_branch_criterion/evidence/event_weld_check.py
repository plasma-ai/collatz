#!/usr/bin/env python3
"""Exact finite checks for the coordinate weld (W1)-(W4).

The proofs are on the route page (the weld subsection).  This driver checks the object-level identities,
reconstructs the four P5 CRT rows without importing their table, and compares
the sibling depth-two run law with GAP A's (RUN2) convention.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


class CheckFailure(RuntimeError):
    pass


def check(ok: bool, message: str) -> None:
    if not ok:
        raise CheckFailure(message)


def v2(n: int) -> int:
    check(n != 0, "v2(0) is outside this finite check")
    n = abs(n)
    return (n & -n).bit_length() - 1


def a2(x: int) -> int:
    check(x % 16 == 11, f"{x} is not the common depth-two/gap-one face")
    return (9 * x + 5) // 8


def literal_depth_two_blocks(x: int) -> int:
    count = 0
    while x % 16 == 11:
        count += 1
        x = a2(x)
    return count


def reconstruct_p5_rows() -> dict[str, int]:
    rows: dict[str, int] = {}
    for d in (2, 3):
        for dnext in (2, 3):
            modulus = 48 if dnext == 2 else 96
            good = []
            for u in range(1, modulus, 2):
                lhs = 1 + pow(3, d) * u
                if v2(lhs) != dnext + 1:
                    continue
                # A current return image has the automatic mod-3 class recorded
                # by P5; it is indexed by the current depth, not the target.
                wanted_mod3 = 2 if d == 2 else 1
                if u % 3 == wanted_mod3:
                    good.append(u)
            check(len(good) == 1, f"P5 row {(d, dnext)} has {good}")
            rows[f"{d}->{dnext}"] = good[0]
    return rows


def run_checks(max_x: int, mutation: str | None) -> dict[str, object]:
    object_rows = 0
    f_coordinate_rows = 0
    run_rows = 0
    run_examples: list[dict[str, int]] = []

    for X in range(11, max_x, 16):
        z = X + 1
        Y = X + 5
        if mutation == "shift_z_plus_3":
            check(z + 3 == Y, "mutated coordinate identity failed")
        else:
            check(z + 4 == Y, "z+4 != X+5")
        us = z // 4
        check(us & 1 == 1, "sibling depth-two mantissa is not odd")
        check(a2(X) == (9 * z + 4) // 8 - 1, "block maps do not weld")
        object_rows += 1

        q = v2(3 * X - 1)
        if q >= 4 and q % 2 == 0:
            r = (q - 4) // 2
            uf = (3 * X - 1) >> q
            check(3 * us - 1 == (1 << (2 * r + 2)) * uf,
                  "mantissa conversion failed")
            check(uf % 3 == 2, "GAP A return mantissa lost its mod-3 invariant")
            f_coordinate_rows += 1

        nu = v2(Y)
        if nu >= 4 and nu % 3 == 1:
            sibling = literal_depth_two_blocks(X)
            sibling_formula = nu // 3
            corner_zero_resets = (nu - 4) // 3
            check(sibling == sibling_formula, "sibling run law mismatch")
            if mutation == "erase_clock_shift":
                check(sibling == corner_zero_resets,
                      "mutated no-shift convention failed")
            else:
                check(sibling == corner_zero_resets + 1,
                      "the two clocks are not separated by one block")
            if len(run_examples) < 12:
                run_examples.append({
                    "X": X,
                    "v2_X_plus_5": nu,
                    "sibling_blocks": sibling,
                    "corner_zero_resets": corner_zero_resets,
                })
            run_rows += 1

    p5 = reconstruct_p5_rows()
    expected = {"2->2": 47, "2->3": 23, "3->2": 37, "3->3": 61}
    check(p5 == expected, f"reconstructed P5 table differs: {p5}")

    p5_mod8 = {key: value % 8 for key, value in p5.items()}
    check(p5_mod8 == {"2->2": 7, "2->3": 7, "3->2": 5, "3->3": 5},
          "P5 mod-8 shadow changed")
    f_mod8 = {"r_even": 7, "r_odd": 5}
    check(p5_mod8["2->2"] == f_mod8["r_even"], "even mod-8 cell mismatch")
    check(p5_mod8["3->2"] == f_mod8["r_odd"], "odd mod-8 cell mismatch")

    # Both outgoing rows at fixed current d have the same reduction mod 24.
    p5_mod24 = {
        "d2": p5["2->2"] % 24,
        "d3": p5["3->2"] % 24,
    }
    check(p5["2->3"] % 24 == p5_mod24["d2"], "d=2 rows split mod 24")
    check(p5["3->3"] % 24 == p5_mod24["d3"], "d=3 rows split mod 24")
    f_mod24 = {"r_even": 23, "r_odd": 5}
    check(p5_mod24["d2"] == f_mod24["r_even"], "even CRT cells should match")
    if mutation == "force_odd_crt_match":
        check(p5_mod24["d3"] == f_mod24["r_odd"],
              "mutated odd CRT match failed")
    else:
        check(p5_mod24["d3"] == 13 and f_mod24["r_odd"] == 5,
              "the exact odd-cell CRT discrepancy was not reproduced")

    return {
        "status": "PASS",
        "scope": {
            "odd_anchors_X_below": max_x,
            "object_level_rows": object_rows,
            "return_mantissa_rows": f_coordinate_rows,
            "run_law_rows": run_rows,
        },
        "coordinate": "sibling z=x+1, common x=X, so z+4=X+5=Y",
        "mantissa_relation": "3*((X+1)/4)-1 = 2^(2r+2)*u_F",
        "p5_crt_rows": p5,
        "p5_mod8": p5_mod8,
        "p5_mod24_by_current_depth": p5_mod24,
        "gap_a_F_mod8": f_mod8,
        "gap_a_F_mod24": f_mod24,
        "crt_reading": (
            "mod-8 shadows agree; mod-24 agrees for d=2/r-even and differs "
            "13 versus 5 for d=3/r-odd because the mod-3 mantissas differ"
        ),
        "run_clock_relation": "sibling depth-two blocks = GAP-A zero resets + 1",
        "run_examples": run_examples,
    }


def mutation_teeth(output: Path, max_x: int) -> list[dict[str, object]]:
    teeth = []
    directory = output.parent / f"{output.stem}.mutations"
    directory.mkdir(parents=True, exist_ok=True)
    for name in ("shift_z_plus_3", "erase_clock_shift", "force_odd_crt_match"):
        report = directory / f"{name}.json"
        log = directory / f"{name}.log"
        cmd = [sys.executable, str(Path(__file__).resolve()), "--output", str(report),
               "--max-x", str(max_x), "--mutation", name]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        log.write_text(proc.stdout + proc.stderr)
        check(proc.returncode != 0, f"mutation {name} survived")
        teeth.append({"mutation": name, "exit_code": proc.returncode,
                      "report": str(report), "log": str(log)})
    return teeth


def parse_args() -> argparse.Namespace:
    default = Path(__file__).with_suffix(".json")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=default)
    parser.add_argument("--max-x", type=int, default=2_000_000)
    parser.add_argument("--mutation", choices=(
        "shift_z_plus_3", "erase_clock_shift", "force_odd_crt_match"))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        report = run_checks(args.max_x, args.mutation)
        if args.mutation is None:
            report["mutation_teeth"] = mutation_teeth(args.output, args.max_x)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(
            "A5 WELD PASS: "
            f"{report['scope']['object_level_rows']} object rows; "
            f"{report['scope']['run_law_rows']} run rows; CRT shadow checked; "
            f"{len(report.get('mutation_teeth', []))} mutation teeth red."
        )
        return 0
    except CheckFailure as exc:
        args.output.write_text(json.dumps({"status": "FAIL", "error": str(exc),
                                           "mutation": args.mutation}, indent=2) + "\n")
        print(f"A5 WELD FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
