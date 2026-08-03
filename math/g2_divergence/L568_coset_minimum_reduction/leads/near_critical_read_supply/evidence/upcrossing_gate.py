#!/usr/bin/env python3
"""Exact certificate for the dyadic-upcrossing gate.

The driver has two jobs.

1. Verify the elementary upcrossing dictionary and the explicit terminating
   nonvacuity witnesses for a bounded but exhaustive range of heights.
2. Exhaustively census the gate against the L568 rung-scale read coordinate at
   (A,K)=(19,12), v=6.  This is a finite certificate only; in particular it
   does not infer anything about a divergent orbit's selected residues.

All arithmetic is integral and stdlib-only.  The output directory is an
argument so a verifier can rerun without touching the attack's artifacts.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter
from pathlib import Path


V = 6


def T(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def trajectory_to_one(n: int, cap: int = 10_000_000) -> list[int]:
    out = [n]
    while n != 1 and len(out) <= cap:
        n = T(n)
        out.append(n)
    if n != 1:
        raise AssertionError(f"trajectory did not reach 1 inside cap: {out[0]}")
    return out


def is_upcross_landing(m: int, A: int) -> bool:
    """Whether m has an odd predecessor n<2^A with T(n)=m>=2^A."""
    lo = 1 << A
    return lo <= m < 3 * (1 << (A - 1)) and m % 3 == 2


def upcross_predecessor(m: int) -> int:
    if m % 3 != 2:
        raise ValueError("not an odd-branch image")
    return (2 * m - 1) // 3


def explicit_terminating_landing(A: int) -> int:
    """A positive-offset terminating upcrossing landing at every A>=3.

    Odd A: m=11*2^(A-3), then halving to 11.
    Even A: m=10*2^(A-3), then halving to 10.

    Both 10 and 11 have short verified tails to 1.  Unlike m=2^A, these
    witnesses have 0 < m-2^A < 2^(A-1), so they really exercise the generic
    offset coordinate.
    """
    if A < 3:
        raise ValueError("construction starts at A=3")
    coefficient = 11 if A % 2 else 10
    return coefficient * (1 << (A - 3))


def subgroup_two(D: int) -> set[int]:
    out: set[int] = set()
    x = 1
    while x not in out:
        out.add(x)
        x = (2 * x) % D
    if x != 1:
        raise AssertionError("doubling orbit did not close at 1")
    return out


def state_base(R: int, A: int, D: int) -> int:
    X = (D * R) % (1 << A)
    return (-X) % D


def sheet_of_base(b: int, D: int, H: set[int]) -> str:
    if b == 0 or math.gcd(b, D) != 1:
        return "nonunit"
    plus = b in H
    twin = (-b) % D in H
    if plus and twin:
        return "merged"
    if plus:
        return "plus"
    if twin:
        return "twin"
    return "other"


def reads_of_state(m: int, A: int, D: int, v: int = V) -> tuple[int, ...]:
    R = m - (1 << A)
    B = state_base(R, A, D)
    mask = (1 << (v + 1)) - 1
    target = 1 << v
    reads: list[int] = []
    for h in range(A + 1):
        if (
            h >= v
            and B % 2 == 1
            and (B << v) < D
            and ((m >> (h - v)) & mask) == target
        ):
            reads.append(h)
        B = (B + (B % 2) * D) // 2
    return tuple(reads)


class Checks:
    def __init__(self) -> None:
        self.count = 0
        self.failures: list[str] = []
        self.lines: list[str] = []

    def check(self, name: str, got: object, want: object) -> None:
        self.count += 1
        ok = got == want
        if not ok:
            self.failures.append(name)
        self.lines.append(f"[{'ok' if ok else 'FAIL'}] {name}: got={got!r} want={want!r}")


def integer_set_digest(values: set[int]) -> str:
    encoded = ",".join(str(value) for value in sorted(values)).encode()
    return hashlib.sha256(encoded).hexdigest()


def certify_dictionary(checks: Checks) -> dict[str, object]:
    # Exhaustively compare the closed state condition with direct odd
    # predecessors, including both sides of the strict upper boundary.
    cells = 0
    mismatches = 0
    rows: list[dict[str, object]] = []
    for A in range(3, 17):
        lo = 1 << A
        direct = {T(n) for n in range(1, lo, 2) if T(n) >= lo}
        closed = {m for m in range(lo, 3 * (1 << (A - 1))) if m % 3 == 2}
        cells += len(direct) + len(closed)
        mismatches += len(direct ^ closed)
        checks.check(f"U{A} direct/closed upcross set", direct == closed, True)
        checks.check(f"U{A} gate cardinality", len(closed), ((1 << (A - 1)) + 2) // 3)
        rows.append(
            {
                "A": A,
                "count": len(closed),
                "sha256": integer_set_digest(closed),
            }
        )

        m = explicit_terminating_landing(A)
        n = upcross_predecessor(m)
        tr = trajectory_to_one(n)
        checks.check(f"U{A} explicit landing satisfies gate", is_upcross_landing(m, A), True)
        checks.check(f"U{A} explicit predecessor is odd below threshold", (n % 2, n < lo, T(n)), (1, True, m))
        checks.check(f"U{A} explicit witness reaches 1", tr[-1], 1)

        # This is a generic-offset state, not the excluded R=0 endpoint.
        R = m - lo
        checks.check(f"U{A} explicit witness positive generic offset", 0 < R < (1 << (A - 1)), True)

        ray = 3 * (1 << (A - 1))
        checks.check(f"U{A} boundary ray excluded strictly", is_upcross_landing(ray, A), False)

    return {
        "heights": [3, 16],
        "comparison_cells": cells,
        "mismatches": mismatches,
        "rows": rows,
    }


def certify_terminating_zero_read_family(checks: Checks) -> dict[str, object]:
    """Finite replay of a uniform proof used in THEOREM.md.

    For A>=9 the explicit terminating landing has exactly one tape-eligible
    low endpoint.  Its endpoint carry is D-x with x odd, hence even, for
    every odd D.  The proof is symbolic; this loop is only a sampled replay.
    """
    cells = 0
    failures: list[tuple[int, int, tuple[int, ...]]] = []
    for A in range(9, 25):
        m = explicit_terminating_landing(A)
        for D in range(3, 258, 2):
            cells += 1
            reads = reads_of_state(m, A, D)
            if reads:
                failures.append((A, D, reads))
    checks.check("Z sampled terminating upcross family has no v=6 reads", failures, [])

    # The coherent near-upper ray is induced by the 2-adic fixed point -1:
    # n_A=2^A-1 and T(n_A)=3*2^(A-1)-1.  Its tape contains no 0^6 1 block.
    ghost_cells = 0
    ghost_failures: list[tuple[int, int, tuple[int, ...]]] = []
    for A in range(8, 25):
        n = (1 << A) - 1
        m = 3 * (1 << (A - 1)) - 1
        checks.check(f"G{A} coherent -1 residue is an upcross", (T(n), is_upcross_landing(m, A)), (m, True))
        for D in range(3, 130, 2):
            ghost_cells += 1
            reads = reads_of_state(m, A, D)
            if reads:
                ghost_failures.append((A, D, reads))
    checks.check("G sampled coherent -1 upcross family has no v=6 reads", ghost_failures, [])
    return {
        "terminating_sample": {"A": [9, 24], "odd_D": [3, 257], "cells": cells},
        "coherent_minus_one_sample": {"A": [8, 24], "odd_D": [3, 129], "cells": ghost_cells},
    }


def census_base_rung(checks: Checks) -> dict[str, object]:
    A, K, v = 19, 12, V
    D = abs((1 << A) - 3**K)
    H = subgroup_two(D)
    gate_count = 0
    sheets: Counter[str] = Counter()
    reading_states: Counter[str] = Counter()
    read_endpoint_mass: Counter[str] = Counter()
    read_hist: Counter[int] = Counter()
    endpoint_hist: Counter[int] = Counter()
    zero_pins: dict[str, dict[str, object]] = {}
    read_pins: dict[str, dict[str, object]] = {}

    lo = 1 << A
    hi = 3 * (1 << (A - 1))
    for m in range(lo, hi):
        if m % 3 != 2:
            continue
        gate_count += 1
        R = m - lo
        b = state_base(R, A, D)
        sheet = sheet_of_base(b, D, H)
        sheets[sheet] += 1
        reads = reads_of_state(m, A, D, v)
        if sheet in {"plus", "twin", "merged"}:
            read_hist[len(reads)] += 1
            if reads:
                reading_states[sheet] += 1
                read_endpoint_mass[sheet] += len(reads)
                endpoint_hist.update(reads)
                read_pins.setdefault(
                    sheet,
                    {"m": m, "R": R, "b": b, "reads": list(reads), "predecessor": upcross_predecessor(m)},
                )
            else:
                zero_pins.setdefault(
                    sheet,
                    {"m": m, "R": R, "b": b, "reads": [], "predecessor": upcross_predecessor(m)},
                )

    # Independent cardinality: integers in [lo,hi) congruent to 2 mod 3.
    first = lo + ((2 - lo) % 3)
    independent_gate_count = 0 if first >= hi else (hi - 1 - first) // 3 + 1
    checks.check("C1 conductor", D, 7153)
    checks.check("C2 ord_D(2)", len(H), 1705)
    checks.check("C3 gate count by scan/closed count", gate_count, independent_gate_count)
    checks.check("C4 gate partition", sum(sheets.values()), gate_count)
    checks.check(
        "C5 keyhole read histogram total",
        sum(read_hist.values()),
        sheets["plus"] + sheets["twin"] + sheets["merged"],
    )
    checks.check("C6 explicit plus zero-read pin exists", "plus" in zero_pins, True)
    checks.check("C7 explicit twin zero-read pin exists", "twin" in zero_pins, True)
    checks.check("C8 explicit plus read pin exists", "plus" in read_pins, True)
    checks.check("C9 explicit twin read pin exists", "twin" in read_pins, True)
    checks.check("C10 exact gate count", gate_count, 87382)
    checks.check(
        "C11 exact sheet partition",
        dict(sorted(sheets.items())),
        {"nonunit": 4082, "other": 41646, "plus": 21062, "twin": 20592},
    )
    checks.check(
        "C12 exact principal read histogram",
        dict(sorted(read_hist.items())),
        {0: 39412, 1: 2242},
    )
    checks.check(
        "C13 exact reading states by sheet",
        dict(sorted(reading_states.items())),
        {"plus": 1229, "twin": 1013},
    )
    checks.check(
        "C14 exact endpoint histogram",
        dict(sorted(endpoint_hist.items())),
        {7: 4, 8: 8, 9: 17, 10: 47, 11: 72, 12: 153, 13: 204, 14: 351, 15: 280, 16: 150, 17: 301, 19: 655},
    )

    # Recheck pins from first principles and verify their odd predecessor.
    for kind, pins in (("zero", zero_pins), ("read", read_pins)):
        for sheet, pin in pins.items():
            m = int(pin["m"])
            n = int(pin["predecessor"])
            checks.check(f"C-pin {kind}/{sheet} gate", is_upcross_landing(m, A), True)
            checks.check(f"C-pin {kind}/{sheet} predecessor", (n % 2, n < lo, T(n)), (1, True, m))
            checks.check(f"C-pin {kind}/{sheet} direct reads", list(reads_of_state(m, A, D, v)), pin["reads"])

    return {
        "rung": [A, K],
        "D": D,
        "v": v,
        "gate_states": gate_count,
        "sheet_counts": dict(sorted(sheets.items())),
        "reading_state_counts": dict(sorted(reading_states.items())),
        "read_endpoint_mass": dict(sorted(read_endpoint_mass.items())),
        "keyhole_read_histogram": {str(k): v for k, v in sorted(read_hist.items())},
        "read_endpoint_histogram": {str(k): count for k, count in sorted(endpoint_hist.items())},
        "zero_read_pins": zero_pins,
        "read_pins": read_pins,
    }


def certify_near_critical_pins(checks: Checks) -> dict[str, object]:
    """Exact principal-sheet read/zero pins at the near-critical rung (84,53)."""
    A, K, v = 84, 53, V
    D = 3**K - (1 << A)
    checks.check("N1 positive conductor", D > 0, True)
    checks.check("N2 near-critical inequality", 127 * D < (1 << A), True)

    # A terminating, generic-offset, twin-sheet, zero-read upcrossing.
    zero_m = explicit_terminating_landing(A)
    zero_n = upcross_predecessor(zero_m)
    zero_b = state_base(zero_m - (1 << A), A, D)
    twin_exponent = 237888980740158652780
    checks.check("N3 zero pin upcross", is_upcross_landing(zero_m, A), True)
    checks.check("N4 zero pin no reads", reads_of_state(zero_m, A, D, v), ())
    checks.check("N5 zero pin twin exponent certificate", (-zero_b) % D, pow(2, twin_exponent, D))
    zero_tr = trajectory_to_one(zero_n)
    checks.check("N6 zero pin terminating steps", len(zero_tr) - 1, 87)

    # Two independently resolved reading pins, one on each principal sheet.
    read_specs = {
        "plus": {
            "m": 25385135938253138803737152,
            "B": 1,
            "j": 4,
            "sheet_exponent": 6,
            "reads": (6, 35, 57),
            "steps": 317,
        },
        "twin": {
            "m": 22374903516170496857582912,
            "B": 401083000670626941219,
            "j": 6,
            "sheet_exponent": 299,
            "reads": (6,),
            "steps": 358,
        },
    }
    zero_low_specs = {
        "plus": {
            "m": 19342813113834066795300032,
            "B": 38407155963971166382390,
            "j": 5,
            "sheet_exponent": 85,
            "steps": 388,
            "failure_mode": "endpoint head is even",
        },
        "twin": {
            "m": 19416613870764430478268608,
            "B": 40432553845953101497875,
            "j": 4,
            "sheet_exponent": 11,
            "steps": 288,
            "failure_mode": "endpoint head is odd but 64*B >= D",
        },
    }
    read_rows: dict[str, object] = {}
    for sheet, spec in read_specs.items():
        m = int(spec["m"])
        n = upcross_predecessor(m)
        R = m - (1 << A)
        h = (R & -R).bit_length() - 1
        B = int(spec["B"])
        b = state_base(R, A, D)
        checks.check(f"N-{sheet} upcross", is_upcross_landing(m, A), True)
        checks.check(f"N-{sheet} lowest endpoint", h, 6)
        checks.check(f"N-{sheet} endpoint head", endpoint_head(m, A, D, h), B)
        checks.check(f"N-{sheet} reads", reads_of_state(m, A, D, v), spec["reads"])
        if sheet == "plus":
            checks.check(f"N-{sheet} exponent certificate", b, pow(2, int(spec["sheet_exponent"]), D))
        else:
            checks.check(f"N-{sheet} exponent certificate", (-b) % D, pow(2, int(spec["sheet_exponent"]), D))
        tr = trajectory_to_one(n)
        checks.check(f"N-{sheet} terminating steps", len(tr) - 1, spec["steps"])
        read_rows[sheet] = {
            "m": m,
            "predecessor": n,
            "R": R,
            "base": b,
            "B": B,
            "j": int(spec["j"]),
            "reads": list(spec["reads"]),
            "steps_to_one_from_predecessor": len(tr) - 1,
            "sheet_exponent": int(spec["sheet_exponent"]),
        }

    zero_low_rows: dict[str, object] = {}
    for sheet, spec in zero_low_specs.items():
        m = int(spec["m"])
        n = upcross_predecessor(m)
        R = m - (1 << A)
        h = (R & -R).bit_length() - 1
        B = int(spec["B"])
        b = state_base(R, A, D)
        checks.check(f"N-zero-low-{sheet} upcross", is_upcross_landing(m, A), True)
        checks.check(f"N-zero-low-{sheet} lowest endpoint", h, 6)
        checks.check(f"N-zero-low-{sheet} endpoint head", endpoint_head(m, A, D, h), B)
        checks.check(f"N-zero-low-{sheet} no reads", reads_of_state(m, A, D, v), ())
        if sheet == "plus":
            checks.check(f"N-zero-low-{sheet} exponent certificate", b, pow(2, int(spec["sheet_exponent"]), D))
        else:
            checks.check(f"N-zero-low-{sheet} exponent certificate", (-b) % D, pow(2, int(spec["sheet_exponent"]), D))
        tr = trajectory_to_one(n)
        checks.check(f"N-zero-low-{sheet} terminating steps", len(tr) - 1, spec["steps"])
        zero_low_rows[sheet] = {
            "m": m,
            "predecessor": n,
            "R": R,
            "base": b,
            "B": B,
            "j": int(spec["j"]),
            "reads": [],
            "steps_to_one_from_predecessor": len(tr) - 1,
            "sheet_exponent": int(spec["sheet_exponent"]),
            "failure_mode": spec["failure_mode"],
        }

    return {
        "rung": [A, K],
        "D": D,
        "near_critical": True,
        "zero_twin_pin": {
            "m": zero_m,
            "predecessor": zero_n,
            "R": zero_m - (1 << A),
            "base": zero_b,
            "reads": [],
            "steps_to_one_from_predecessor": len(zero_tr) - 1,
            "twin_exponent": twin_exponent,
        },
        "read_pins": read_rows,
        "lowest_endpoint_zero_pins": zero_low_rows,
    }


def endpoint_head(m: int, A: int, D: int, h: int) -> int:
    R = m - (1 << A)
    B = state_base(R, A, D)
    for _ in range(h):
        B = (B + (B % 2) * D) // 2
    return B


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
        help="directory for log and JSON certificate",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    checks = Checks()
    dictionary = certify_dictionary(checks)
    zero_families = certify_terminating_zero_read_family(checks)
    census = census_base_rung(checks)
    near_critical = certify_near_critical_pins(checks)
    verdict = "PASS" if not checks.failures else "FAIL"
    summary = {
        "verdict": verdict,
        "checks": checks.count,
        "failures": checks.failures,
        "dictionary": dictionary,
        "zero_read_families": zero_families,
        "census": census,
        "near_critical_pins": near_critical,
    }
    lines = checks.lines + [
        f"VERDICT: {verdict} ({checks.count} checks, {len(checks.failures)} failures)",
        "SCOPE: finite dictionary through A=16, sampled uniform families, exhaustive (19,12) census, and exact (84,53) pins; no divergent-orbit conclusion.",
    ]
    (args.output_dir / "upcrossing_gate.log").write_text("\n".join(lines) + "\n")
    (args.output_dir / "upcrossing_gate.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print("\n".join(lines))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
