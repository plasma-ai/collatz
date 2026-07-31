#!/usr/bin/env python3
"""Exact weighted-SVP probe for the fourteen L568 calibration rows.

Run with the pinned scratch environment documented in FORMULATION.md.  The
parent process enforces both per-row and overall wall-clock limits by spawning
one worker process per row.  A global short-vector verdict exits 1 by design:
the exit code means the proposed absence heuristic was falsified, not that the
driver malfunctioned.  JSON fields, not that exit code, carry the evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
FORMULATION = HERE / "FORMULATION.md"
OUTPUT = HERE / "svp_verdict.json"

# Twelve evidence-table rows with M < 2^S, followed by the displayed
# period-20 residual row at r=0 and r=1.  M is independently recomputed.
ROW_SPECS = [
    ("order_table_7153_r0", "1122222", 7153, 0),
    ("order_table_46075_r0", "122222", 46075, 0),
    ("order_table_84095_r0", "11222222", 84095, 0),
    ("order_table_588665_r0", "12122222", 588665, 0),
    ("order_table_57646027_r0", "11122222222122", 57646027, 0),
    ("order_table_88519643_r0", "11122222222", 88519643, 0),
    ("order_table_328331719_r0", "11122122222222", 328331719, 0),
    ("order_table_2840238085_r0", "122212222222", 2840238085, 0),
    ("order_table_14201190425_r0", "112222222222", 14201190425, 0),
    ("order_table_52910671703_r0", "112222222222212", 52910671703, 0),
    ("order_table_342842572777_r0", "111122222222222", 342842572777, 0),
    ("order_table_3227550973883_r0", "111222222222222", 3227550973883, 0),
    (
        "period20_100739194820401_r0",
        "12122212222221222122",
        100739194820401,
        0,
    ),
    (
        "period20_100739194820401_r1",
        "12122212222221222122",
        100739194820401,
        1,
    ),
]


def affine_numerator(pattern: tuple[int, ...]) -> int:
    c = 0
    s = 0
    for d in pattern:
        s += 1 + d
        c = 3**d * c + 2**s
    return c


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)


def row_geometry(spec: tuple[str, str, int, int]) -> dict[str, Any]:
    name, pattern_s, expected_m, r = spec
    pattern = tuple(int(c) for c in pattern_s)
    length = len(pattern)
    delta = sum(pattern)
    s_total = length + delta
    f = 3**delta - 2**s_total
    assert f > 0, (name, "not supercritical")
    c = affine_numerator(pattern)
    g = gcd(c, f)
    m = f // g
    assert m == expected_m, (name, m, expected_m)
    q = m * 3**r
    assert q < 2**s_total, (name, "row excluded by q < 2^S fence")
    starts = []
    s = 0
    for d in pattern:
        starts.append(s)
        s += 1 + d
    exponents = starts + [s_total + x for x in starts]
    widths = [2**d for d in pattern] * 2
    n_modulus = 2 ** (2 * s_total)
    u = (-q) % n_modulus
    residues = [(u * 2**e) % n_modulus for e in exponents]
    return {
        "name": name,
        "pattern": pattern_s,
        "L": length,
        "Delta": delta,
        "S": s_total,
        "F": f,
        "C": c,
        "G": g,
        "M": m,
        "r": r,
        "q": q,
        "N": n_modulus,
        "u": u,
        "exponents": exponents,
        "widths": widths,
        "residues": residues,
        "dimension": 2 * length + 1,
    }


def make_weighted_basis(row: dict[str, Any]):
    from fpylll import IntegerMatrix

    m = 2 * row["L"]
    dim = m + 1
    basis = IntegerMatrix(dim, dim)
    for i, (width, residue) in enumerate(zip(row["widths"], row["residues"])):
        weight = 4 * row["q"] // width
        assert weight * width == 4 * row["q"]
        basis[i, i] = weight
        basis[i, m] = 8 * residue
    basis[m, m] = 8 * row["N"]
    return basis


def normalize_sign(vector: list[int]) -> list[int]:
    for value in vector:
        if value:
            return vector if value > 0 else [-x for x in vector]
    return vector


def decode_and_check(row: dict[str, Any], weighted: list[int]) -> dict[str, Any]:
    weighted = normalize_sign([int(x) for x in weighted])
    m = 2 * row["L"]
    assert len(weighted) == m + 1
    x: list[int] = []
    for i, width in enumerate(row["widths"]):
        weight = 4 * row["q"] // width
        assert weighted[i] % weight == 0, (row["name"], i, weighted[i], weight)
        x.append(weighted[i] // weight)
    assert weighted[m] % 8 == 0, (row["name"], weighted[m])
    nu = weighted[m] // 8
    congruence_sum = sum(a * v for a, v in zip(x, row["residues"]))
    assert (congruence_sum - nu) % row["N"] == 0
    nonzero = any(x) or nu != 0
    in_box = (
        nonzero
        and all(abs(a) <= width - 1 for a, width in zip(x, row["widths"]))
        and abs(nu) <= row["q"] // 2
    )
    squared_norm = sum(z * z for z in weighted)
    radius = 4 * row["q"]
    absence_cutoff_squared = row["dimension"] * radius * radius
    if in_box:
        status = "short-vector-found"
    elif squared_norm >= absence_cutoff_squared:
        status = "no-short-vector-at-naive-density-threshold"
    else:
        status = "unresolvable-from-rows"
    delta_word = sum(a * 2**e for a, e in zip(x, row["exponents"]))
    return {
        "status": status,
        "weighted_shortest_vector": weighted,
        "shortest_squared_norm": squared_norm,
        "cube_radius_R": radius,
        "absence_cutoff_squared": absence_cutoff_squared,
        "shortest_norm_squared_over_R_squared": squared_norm / (radius * radius),
        "x": x,
        "nu": nu,
        "nonzero": nonzero,
        "in_naive_box": in_box,
        "max_digit_coordinate_ratio": max(
            abs(a) / width for a, width in zip(x, row["widths"])
        ),
        "nu_over_q": nu / row["q"],
        "delta_word": delta_word,
        "congruence_quotient": (congruence_sum - nu) // row["N"],
    }


def worker(row_index: int) -> int:
    import fpylll
    from fpylll import BKZ, LLL, SVP
    from fpylll.fplll.bkz_param import Strategy, dump_strategies_json

    start = time.monotonic()
    row = row_geometry(ROW_SPECS[row_index])
    basis = make_weighted_basis(row)
    # The 0.6.4 macOS wheel embeds a CI-only default-strategy pathname.
    # Preprocessing is disabled below, so an unpruned local table is sufficient
    # to satisfy the loader without changing the proved enumeration.
    strategy_path = HERE / "unpruned_strategies.json"
    if not strategy_path.exists():
        dump_strategies_json(str(strategy_path), [Strategy(i) for i in range(82)])
    BKZ.DEFAULT_STRATEGY = str(strategy_path).encode()
    # fplll's proved modes guarantee LLL reduction and the returned shortest
    # vector respectively.  The certificate is independently checked above.
    LLL.reduction(
        basis,
        delta=0.99,
        eta=0.501,
        method="proved",
        float_type="mpfr",
        precision=256,
    )
    shortest = SVP.shortest_vector(basis, method="proved", preprocess=False)
    result = {
        "row_index": row_index,
        **{k: v for k, v in row.items() if k not in {"residues"}},
        "fpylll_version": fpylll.__version__,
        "lll": {
            "method": "proved",
            "delta": 0.99,
            "eta": 0.501,
            "float_type": "mpfr",
            "precision_bits": 256,
        },
        "svp": {"method": "proved", "preprocess": False},
        **decode_and_check(row, list(shortest)),
        "elapsed_seconds": time.monotonic() - start,
    }
    path = HERE / f"row_{row_index + 1:02d}_{row['name']}.json"
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True), flush=True)
    return 0


def write_global(results: list[dict[str, Any]], args: argparse.Namespace) -> dict[str, Any]:
    statuses = [x.get("status") for x in results]
    if "short-vector-found" in statuses:
        verdict = "short-vector-found"
    elif len(results) == len(ROW_SPECS) and all(
        x == "no-short-vector-at-naive-density-threshold" for x in statuses
    ):
        verdict = "no-short-vector-at-naive-density-threshold"
    else:
        verdict = "unresolvable-from-rows"
    result = {
        "probe": "fourteen-row-u-twisted-corner-weighted-svp",
        "formulation_sha256": hashlib.sha256(FORMULATION.read_bytes()).hexdigest(),
        "dependency_versions": {"fpylll": "0.6.4", "cysignals": "1.12.5"},
        "bounds": {
            "per_row_timeout_seconds": args.per_row_timeout,
            "overall_timeout_seconds": args.overall_timeout,
        },
        "rows_expected": len(ROW_SPECS),
        "rows_completed": sum(x.get("status") != "timeout" for x in results),
        "rows": results,
        "verdict": verdict,
        "verdict_fields": {
            "no-short-vector-at-naive-density-threshold": verdict
            == "no-short-vector-at-naive-density-threshold",
            "short-vector-found": verdict == "short-vector-found",
            "unresolvable-from-rows": verdict == "unresolvable-from-rows",
        },
    }
    assert sum(bool(v) for v in result["verdict_fields"].values()) == 1
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def parent(args: argparse.Namespace) -> int:
    start = time.monotonic()
    results: list[dict[str, Any]] = []
    for index, spec in enumerate(ROW_SPECS):
        elapsed = time.monotonic() - start
        remaining = args.overall_timeout - elapsed
        if remaining <= 0:
            results.append(
                {
                    "row_index": index,
                    "name": spec[0],
                    "status": "timeout",
                    "timeout_kind": "overall",
                }
            )
            write_global(results, args)
            continue
        timeout = min(args.per_row_timeout, remaining)
        cmd = [sys.executable, str(Path(__file__).resolve()), "--worker-row", str(index)]
        try:
            proc = subprocess.run(
                cmd,
                cwd=ROOT,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                timeout=timeout,
            )
            if proc.returncode != 0:
                entry = {
                    "row_index": index,
                    "name": spec[0],
                    "status": "worker-error",
                    "returncode": proc.returncode,
                    "output": proc.stdout,
                }
            else:
                lines = [line for line in proc.stdout.splitlines() if line.strip()]
                entry = json.loads(lines[-1])
                entry["worker_output"] = proc.stdout
        except subprocess.TimeoutExpired as exc:
            entry = {
                "row_index": index,
                "name": spec[0],
                "status": "timeout",
                "timeout_kind": "per-row",
                "timeout_seconds": timeout,
                "partial_output": (exc.stdout or "")
                if isinstance(exc.stdout, str)
                else (exc.stdout or b"").decode(errors="replace"),
            }
        results.append(entry)
        global_result = write_global(results, args)
        print(
            f"ROW {index + 1:02d}/{len(ROW_SPECS)} {spec[0]}: "
            f"{entry['status']}",
            flush=True,
        )
    global_result = write_global(results, args)
    print(json.dumps({"final_verdict": global_result["verdict"]}, sort_keys=True))
    return 1 if global_result["verdict"] == "short-vector-found" else 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker-row", type=int)
    parser.add_argument("--per-row-timeout", type=float, default=120.0)
    parser.add_argument("--overall-timeout", type=float, default=1500.0)
    args = parser.parse_args()
    if args.per_row_timeout <= 0 or args.overall_timeout <= 0:
        parser.error("timeouts must be positive")
    return args


def main() -> int:
    args = parse_args()
    if args.worker_row is not None:
        if not 0 <= args.worker_row < len(ROW_SPECS):
            raise SystemExit("worker row out of range")
        return worker(args.worker_row)
    return parent(args)


if __name__ == "__main__":
    raise SystemExit(main())
