#!/usr/bin/env python3
"""Exact near-critical thread census under both mandatory-visit quantifiers.

At each of (84,53) and (233,147), the finite family is defined without an
outcome predicate:

* h=6;
* 1 <= endpoint head B <= 1023;
* B lies on the plus, twin, or merged principal sheet;
* every compatible carry quotient j with 0 < jD-B < 2^(A-6).

The unique height-A state represented by (B,j) is the designated state and
the thread seed is twice that state.  The driver walks every actual shortcut
orbit to 1 and counts (a) zero reads at the designated state and (b) zero
reads at every actual visit to the height-A window.  These quantifiers differ
at (84,53), so the battery detects their accidental collapse.

The decisive refutation family is simpler and unconditional: N_A=3*2^A.
It has exactly one height-A visit m_A=3*2^(A-1), on the twin principal sheet,
and no read.  The driver pins that complete row at both near-critical rungs.
"""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from pathlib import Path

from keyhole_common import (
    KEYHOLE,
    RUNG_FACTORS,
    V,
    Verdict,
    classify_head,
    compatible_js,
    conductor,
    endpoint_state,
    height_visits,
    local_components,
    product,
    reads_of_state,
    state_base,
    state_from_head,
    trajectory,
)


HEAD_MAX = 1023
RUNGS = ((84, 53), (233, 147))

EXPECTED = {
    (84, 53): {
        "threads": 408,
        "sheet_plus": 360,
        "sheet_twin": 48,
        "sheet_merged": 0,
        "designated_zero": 120,
        "designated_read": 288,
        "all_visit_zero": 117,
        "visits": 453,
        "reading_visits": 310,
        "terminating": 408,
    },
    (233, 147): {
        "threads": 40,
        "sheet_plus": 40,
        "sheet_twin": 0,
        "sheet_merged": 0,
        "designated_zero": 11,
        "designated_read": 29,
        "all_visit_zero": 11,
        "visits": 40,
        "reading_visits": 29,
        "terminating": 40,
    },
}


def checked_parts(A: int, K: int) -> list[dict[str, int]]:
    D = conductor(A, K)
    factors = RUNG_FACTORS[(A, K)]
    if product(factors) != D:
        raise AssertionError("conductor factorization mismatch")
    parts = local_components(factors)
    order = math.lcm(*(part["order"] for part in parts))
    if pow(2, order, D) != 1:
        raise AssertionError("global subgroup order check failed")
    return parts


def visit_row(n: int, A: int, D: int, mutation: str) -> dict[str, object]:
    direct_mutation = "threshold_half" if mutation == "threshold_half" else "none"
    return {
        "value": str(n),
        "residue": str(n - (1 << A)),
        "base": str(state_base(n, A, D)),
        "reads": list(reads_of_state(n, A, D, mutation=direct_mutation)),
    }


def thread_row(
    A: int,
    K: int,
    B: int,
    j: int,
    sheet: str,
    mutation: str,
) -> dict[str, object]:
    D = conductor(A, K)
    m = state_from_head(A, D, V, B, j)
    seed = 2 * m
    direct_mutation = "threshold_half" if mutation == "threshold_half" else "none"
    designated_reads = reads_of_state(m, A, D, mutation=direct_mutation)
    values = trajectory(seed)
    visits = height_visits(values, A)
    rows = [visit_row(n, A, D, mutation) for n in visits]
    actual_zero = all(not row["reads"] for row in rows)
    if mutation == "collapse_quantifier":
        actual_zero = not designated_reads
    return {
        "B": B,
        "j": j,
        "sheet": sheet,
        "m": str(m),
        "seed": str(seed),
        "base": str(state_base(m, A, D)),
        "endpoint_head": endpoint_state(m, A, D, V),
        "designated_reads": list(designated_reads),
        "steps_to_one": len(values) - 1,
        "peak": str(max(values)),
        "visits": rows,
        "all_visit_zero": actual_zero,
    }


def census(A: int, K: int, mutation: str) -> tuple[dict[str, int], list[dict[str, object]]]:
    D = conductor(A, K)
    parts = checked_parts(A, K)
    counters: Counter[str] = Counter(
        {
            "threads": 0,
            "sheet_plus": 0,
            "sheet_twin": 0,
            "sheet_merged": 0,
            "designated_zero": 0,
            "designated_read": 0,
            "all_visit_zero": 0,
            "visits": 0,
            "reading_visits": 0,
            "terminating": 0,
        }
    )
    rows: list[dict[str, object]] = []
    for B in range(1, HEAD_MAX + 1):
        sheet = classify_head(B, D, parts)
        if sheet not in KEYHOLE:
            continue
        for j in compatible_js(A, D, V, B):
            row = thread_row(A, K, B, j, sheet, mutation)
            rows.append(row)
            counters["threads"] += 1
            counters[f"sheet_{sheet}"] += 1
            has_designated_read = bool(row["designated_reads"])
            counters["designated_read" if has_designated_read else "designated_zero"] += 1
            counters["all_visit_zero"] += bool(row["all_visit_zero"])
            visits = row["visits"]
            counters["visits"] += len(visits)  # type: ignore[arg-type]
            counters["reading_visits"] += sum(
                bool(visit["reads"]) for visit in visits  # type: ignore[union-attr]
            )
            counters["terminating"] += 1  # trajectory() returned only after reaching 1
    return dict(counters), rows


def find_row(rows: list[dict[str, object]], B: int, j: int) -> dict[str, object]:
    matches = [row for row in rows if row["B"] == B and row["j"] == j]
    if len(matches) != 1:
        raise AssertionError(f"expected one row at {(B,j)}, found {len(matches)}")
    return matches[0]


def boundary_ray(A: int, K: int, mutation: str) -> dict[str, object]:
    D = conductor(A, K)
    m = 3 * (1 << (A - 1))
    seed = 2 * m
    base = state_base(m, A, D)
    values = trajectory(seed)
    visits = height_visits(values, A)
    direct_mutation = "threshold_half" if mutation == "threshold_half" else "none"
    read_rows = [list(reads_of_state(n, A, D, mutation=direct_mutation)) for n in visits]
    twin_certificate = ((-base) * pow(1 << (A - 1), -1, D)) % D
    return {
        "A": A,
        "K": K,
        "D": str(D),
        "m": str(m),
        "seed": str(seed),
        "base": str(base),
        "twin_certificate": twin_certificate,
        "only_tape_eligible_endpoint": A - 1,
        "endpoint_state": str(endpoint_state(m, A, D, A - 1)),
        "designated_reads": list(reads_of_state(m, A, D, mutation=direct_mutation)),
        "steps_to_one": len(values) - 1,
        "visits": [str(n) for n in visits],
        "visit_reads": read_rows,
    }


def write_outputs(out: Path, payload: dict[str, object]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "mandatory_visit_census.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    lines = [
        "near-critical mandatory-visit census",
        f"family: 1 <= B <= {HEAD_MAX}, h=6, principal sheets, all compatible j",
    ]
    for rung in payload["rungs"]:  # type: ignore[index]
        lines.append(f"({rung['A']},{rung['K']}): {rung['counts']}")
    (out / "mandatory_visit_census.txt").write_text("\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("mandatory_visit_output"),
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "threshold_half", "collapse_quantifier"),
        default="none",
    )
    args = parser.parse_args()
    verdict = Verdict()
    payload_rows = []

    all_rows: dict[tuple[int, int], list[dict[str, object]]] = {}
    for A, K in RUNGS:
        counts, rows = census(A, K, args.mutation)
        all_rows[(A, K)] = rows
        verdict.check(
            f"({A},{K}) exact thread census under both quantifiers",
            counts == EXPECTED[(A, K)],
            counts,
        )

        boundary = boundary_ray(A, K, args.mutation)
        verdict.check(
            f"({A},{K}) fully resolved universal boundary-ray witness",
            boundary["twin_certificate"] == 1
            and int(boundary["endpoint_state"]) == conductor(A, K) - 1
            and boundary["designated_reads"] == []
            and boundary["steps_to_one"] == A + 5
            and boundary["visits"] == [boundary["m"]]
            and boundary["visit_reads"] == [[]],
            boundary,
        )

        payload_rows.append(
            {
                "A": A,
                "K": K,
                "counts": counts,
                "boundary_ray": boundary,
                "threads": rows,
            }
        )

    # Fully resolved rows guard against aggregate-preserving bugs.
    row84_plus = find_row(all_rows[(84, 53)], 18, 1)
    row84_twin = find_row(all_rows[(84, 53)], 714, 1)
    row84_quant = find_row(all_rows[(84, 53)], 648, 1)
    row233_plus = find_row(all_rows[(233, 147)], 6, 1)
    verdict.check(
        "(84,53) plus and twin zero-read witness pins",
        row84_plus["sheet"] == "plus"
        and row84_plus["designated_reads"] == []
        and row84_plus["all_visit_zero"] is True
        and row84_twin["sheet"] == "twin"
        and row84_twin["designated_reads"] == []
        and row84_twin["all_visit_zero"] is True,
        {"plus": row84_plus, "twin": row84_twin},
    )
    verdict.check(
        "(84,53) designated/all-visits quantifiers genuinely differ",
        row84_quant["designated_reads"] == []
        and row84_quant["all_visit_zero"] is False
        and [visit["reads"] for visit in row84_quant["visits"]] == [[], [75]],
        row84_quant,
    )
    verdict.check(
        "(233,147) plus zero-read witness pin",
        row233_plus["sheet"] == "plus"
        and row233_plus["designated_reads"] == []
        and row233_plus["all_visit_zero"] is True,
        row233_plus,
    )

    payload: dict[str, object] = {
        "mutation": args.mutation,
        "family": {
            "h": V,
            "B_window": [1, HEAD_MAX],
            "sheets": sorted(KEYHOLE),
            "carry_quotients": "all parity-compatible j with 0<jD-B<2^(A-6)",
            "seed": "2*m(A,B,j)",
        },
        "rungs": payload_rows,
        "pins": {
            "84_plus_zero": row84_plus,
            "84_twin_zero": row84_twin,
            "84_quantifier_split": row84_quant,
            "233_plus_zero": row233_plus,
        },
        "check_count": verdict.checks,
        "failures": verdict.failures,
    }
    write_outputs(args.out, payload)
    return verdict.exit_code()


if __name__ == "__main__":
    raise SystemExit(main())

