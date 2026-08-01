#!/usr/bin/env python3
"""Exact class theorem and two-rung census for lowest-endpoint reads.

For R=2^h rho with rho odd, put L=2^(A-h), x=[D rho]_L, and
B=[-x]_D.  Writing x=jD-B gives the complete coordinate.  Since D and
x are odd, B is odd exactly when j is even.  At the lowest endpoint the
tape block is automatically 0^v1, so a read occurs exactly when

    h >= v,  j is even,  and 0 < B < D/2^v.

For a fixed endpoint head B, the represented residues are precisely the j
with 0 < jD-B < L and parity opposite B.  Multiplication by D modulo L
then gives the unique odd rho.  Membership of B in +/-<2> is exactly the
keyhole sheet coordinate because the original base is 2^h B modulo D.

The proof is written in THEOREM.md; this driver validates the formula on a
finite hostile domain, evaluates its exact counts at (84,53)/(233,147), and
performs a fully scoped small-head keyhole census using checked factor data.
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
    compatible_j_count,
    compatible_js,
    conductor,
    endpoint_state,
    local_components,
    product,
    reads_of_state,
    state_base,
    state_from_head,
    trajectory,
    v2,
)


HEAD_MAX = 65535
EXPONENT_SAMPLES = 200000
RUNGS = ((84, 53), (233, 147))

EXPECTED_LEVELS = {
    (84, 53): {
        6: 947637980764525816356,
        7: 315879326921508605452,
    },
    (233, 147): {
        6: 782933359827393401844917277564447409110759290358188704743027425756,
    },
}

EXPECTED_HEAD_COUNTS = {
    (84, 53): {
        "nonunit_even": 3042,
        "nonunit_odd": 3043,
        "other_even": 27634,
        "other_odd": 27797,
        "plus_even": 1230,
        "plus_odd": 1017,
        "twin_even": 861,
        "twin_odd": 911,
    },
    (233, 147): {
        "nonunit_even": 6553,
        "nonunit_odd": 6554,
        "other_even": 26116,
        "other_odd": 26193,
        "plus_even": 88,
        "plus_odd": 16,
        "twin_even": 10,
        "twin_odd": 5,
    },
}

EXPECTED_STATE_COUNTS = {
    (84, 53): {
        "nonunit_read": 9129,
        "nonunit_zero": 12168,
        "other_read": 83391,
        "other_zero": 110536,
        "plus_read": 3051,
        "plus_zero": 4920,
        "twin_read": 2733,
        "twin_zero": 3444,
    },
    (233, 147): {
        "nonunit_read": 6554,
        "nonunit_zero": 6553,
        "other_read": 26193,
        "other_zero": 26116,
        "plus_read": 16,
        "plus_zero": 88,
        "twin_read": 5,
        "twin_zero": 10,
    },
}

EXPECTED_WITNESS_READS = {
    (84, 53): (6, 35, 57),
    (233, 147): (6, 173),
}

EXPECTED_EXPONENT_COUNTS = {
    (84, 53): {
        "plus_read_heads": 1585,
        "plus_read_states": 4755,
        "plus_samples": 200000,
        "plus_states": 747461,
        "twin_read_heads": 1553,
        "twin_read_states": 4659,
        "twin_samples": 200000,
        "twin_states": 747448,
    },
    (233, 147): {
        "plus_read_heads": 1569,
        "plus_read_states": 1569,
        "plus_samples": 200000,
        "plus_states": 215289,
        "twin_read_heads": 1590,
        "twin_read_states": 1590,
        "twin_samples": 200000,
        "twin_states": 215087,
    },
}


def odd_count(lo: int, hi: int) -> int:
    if lo > hi:
        return 0
    return (hi + 1) // 2 - lo // 2


def level_read_count(A: int, D: int, h: int, threshold_shift: int = V) -> int:
    """Count all R with v2(R)=h that read at their lowest endpoint."""
    L = 1 << (A - h)
    Q = (D - 1) // (1 << threshold_shift)
    max_j = (L + Q - 1) // D
    total = 0
    for j in range(2, max_j + 1, 2):
        # x=jD-B lies in [1,L-1], B is an odd integer in [1,Q].
        lo = max(1, j * D - (L - 1))
        total += odd_count(lo, Q)
    return total


def hostile_formula_sweep(drop_parity: bool = False) -> tuple[int, int]:
    """Exhaustive small-domain comparison of recurrence vs class formula."""
    cells = 0
    moved = 0
    for D in range(3, 128, 2):
        for A in range(7, 14):
            M = 1 << A
            for R in range(1, M):
                h = v2(R)
                B = endpoint_state(M + R, A, D, h)
                tape_ok = h >= V
                actual = tape_ok and B % 2 == 1 and (B << V) < D
                predicted = tape_ok and (drop_parity or B % 2 == 1) and (B << V) < D
                if actual != predicted:
                    moved += 1
                cells += 1
    return cells, moved


def checked_parts(A: int, K: int) -> list[dict[str, int]]:
    D = conductor(A, K)
    factors = RUNG_FACTORS[(A, K)]
    if product(factors) != D:
        raise AssertionError("conductor factor product mismatch")
    parts = local_components(factors)
    order = math.lcm(*(part["order"] for part in parts))
    if pow(2, order, D) != 1:
        raise AssertionError("global order certificate failed")
    return parts


def head_census(
    A: int, K: int, mutation: str
) -> tuple[dict[str, int], dict[str, int], dict[str, object]]:
    D = conductor(A, K)
    L = 1 << (A - V)
    parts = checked_parts(A, K)
    heads: Counter[str] = Counter()
    states: Counter[str] = Counter()
    first: dict[str, int] = {}
    j_values: set[int] = set()
    for B in range(1, HEAD_MAX + 1):
        sheet = classify_head(B, D, parts)
        parity = "odd" if B % 2 else "even"
        heads[f"{sheet}_{parity}"] += 1
        J = (L + B - 1) // D
        j_values.add(J)
        count = compatible_j_count(A, D, V, B)
        if mutation == "drop_parity":
            is_read = (B << V) < D
        else:
            threshold = V + (1 if mutation == "threshold_half" else 0)
            is_read = B % 2 == 1 and (B << threshold) < D
        states[f"{sheet}_{'read' if is_read else 'zero'}"] += count
        if sheet in KEYHOLE:
            first.setdefault(f"{sheet}_{parity}", B)
    meta: dict[str, object] = {
        "head_window": [1, HEAD_MAX],
        "J_values": sorted(j_values),
        "first_keyhole_heads": first,
        "global_order": math.lcm(*(part["order"] for part in parts)),
        "compatibility_factor": math.prod(part["order"] for part in parts)
        // math.lcm(*(part["order"] for part in parts)),
    }
    return dict(sorted(heads.items())), dict(sorted(states.items())), meta


def exponent_census(A: int, K: int, mutation: str) -> dict[str, int]:
    """Factor-free exact census on t in [0,200000), separately on +/-2^t.

    Every sampled head lies on its asserted principal sheet by construction;
    no order, factorization, or subgroup-membership test enters this leg.
    The sample is exponent-indexed and counted with multiplicity, explicitly.
    """
    D = conductor(A, K)
    counts: Counter[str] = Counter()
    head = 1
    for _ in range(EXPONENT_SAMPLES):
        for sheet, B in (("plus", head), ("twin", (-head) % D)):
            represented = compatible_j_count(A, D, V, B)
            if mutation == "drop_parity":
                reads = (B << V) < D
            else:
                shift = V + (1 if mutation == "threshold_half" else 0)
                reads = B % 2 == 1 and (B << shift) < D
            counts[f"{sheet}_samples"] += 1
            counts[f"{sheet}_states"] += represented
            counts[f"{sheet}_read_heads"] += bool(reads)
            counts[f"{sheet}_read_states"] += represented * bool(reads)
        head = (2 * head) % D
    return dict(sorted(counts.items()))


def witness_row(A: int, K: int, mutation: str) -> dict[str, object]:
    D = conductor(A, K)
    L = 1 << (A - V)
    x = 2 * D - 1
    rho = x * pow(D, -1, L) % L
    R = rho << V
    m = (1 << A) + R
    reads = reads_of_state(
        m,
        A,
        D,
        mutation="threshold_half" if mutation == "threshold_half" else "none",
    )
    values = trajectory(2 * m)
    return {
        "A": A,
        "K": K,
        "D": str(D),
        "x_prime": str(x),
        "rho": str(rho),
        "R": str(R),
        "m": str(m),
        "base": state_base(m, A, D),
        "h0": v2(R),
        "endpoint_head": endpoint_state(m, A, D, V),
        "reads": list(reads),
        "seed_2m_steps_to_one": len(values) - 1,
    }


def write_outputs(out: Path, payload: dict[str, object]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "lowest_endpoint_census.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    lines = [
        "lowest-endpoint class census (exact integer arithmetic)",
        f"small-head window: 1 <= B <= {HEAD_MAX}",
    ]
    for rung in payload["rungs"]:  # type: ignore[index]
        lines.append(
            f"({rung['A']},{rung['K']}): levels={rung['level_counts']} "
            f"keyhole_window={rung['keyhole_window_fraction']}"
        )
    (out / "lowest_endpoint_census.txt").write_text("\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("lowest_endpoint_output"),
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "drop_parity", "threshold_half"),
        default="none",
    )
    args = parser.parse_args()
    verdict = Verdict()

    cells, moved = hostile_formula_sweep(drop_parity=args.mutation == "drop_parity")
    verdict.check(
        "class formula equals recurrence on hostile finite domain",
        moved == 0,
        {"cells": cells, "moved": moved},
    )

    rows = []
    for A, K in RUNGS:
        D = conductor(A, K)
        threshold_shift = V + (1 if args.mutation == "threshold_half" else 0)
        levels = {
            h: level_read_count(A, D, h, threshold_shift)
            for h in range(V, A)
            if level_read_count(A, D, h, threshold_shift)
        }
        verdict.check(
            f"({A},{K}) exact lowest-read levels and counts",
            levels == EXPECTED_LEVELS[(A, K)],
            levels,
        )

        heads, states, meta = head_census(A, K, args.mutation)
        verdict.check(
            f"({A},{K}) fully scoped B<=65535 sheet/parity census",
            heads == EXPECTED_HEAD_COUNTS[(A, K)],
            heads,
        )
        verdict.check(
            f"({A},{K}) fully scoped B<=65535 represented-state census",
            states == EXPECTED_STATE_COUNTS[(A, K)],
            states,
        )

        exponent_counts = exponent_census(A, K, args.mutation)
        verdict.check(
            f"({A},{K}) factor-free +/-2^t exponent-window census",
            exponent_counts == EXPECTED_EXPONENT_COUNTS[(A, K)],
            exponent_counts,
        )

        witness = witness_row(A, K, args.mutation)
        expected_reads = EXPECTED_WITNESS_READS[(A, K)]
        verdict.check(
            f"({A},{K}) x'=2D-1 fully resolved carry-1 witness",
            witness["base"] == 64
            and witness["h0"] == V
            and witness["endpoint_head"] == 1
            and tuple(witness["reads"]) == expected_reads,
            witness,
        )

        keyhole_read = sum(
            states.get(f"{sheet}_read", 0) for sheet in ("plus", "twin", "merged")
        )
        keyhole_total = keyhole_read + sum(
            states.get(f"{sheet}_zero", 0) for sheet in ("plus", "twin", "merged")
        )
        rows.append(
            {
                "A": A,
                "K": K,
                "D": str(D),
                "near_margin_exact": f"{127 * D}/{1 << A}",
                "level_counts": {str(h): str(n) for h, n in levels.items()},
                "head_counts": heads,
                "represented_state_counts": states,
                "keyhole_window_fraction": f"{keyhole_read}/{keyhole_total}",
                "factor_free_exponent_census": {
                    "scope": f"0 <= t < {EXPONENT_SAMPLES}, multiplicity counted",
                    "counts": exponent_counts,
                    "plus_state_fraction":
                    f"{exponent_counts['plus_read_states']}/{exponent_counts['plus_states']}",
                    "twin_state_fraction":
                    f"{exponent_counts['twin_read_states']}/{exponent_counts['twin_states']}",
                },
                "meta": meta,
                "carry1_witness": witness,
            }
        )

    # Direct construction pins, independent of aggregate count formulas.
    pin_rows = []
    for A, K, B, j in ((84, 53, 1, 2), (84, 53, 2, 1), (233, 147, 1, 2), (233, 147, 2, 1)):
        D = conductor(A, K)
        m = state_from_head(A, D, V, B, j)
        pin_rows.append(
            (A, K, B, j, endpoint_state(m, A, D, V), V in reads_of_state(m, A, D))
        )
    verdict.check(
        "odd/even endpoint-head construction pins the class split",
        pin_rows
        == [
            (84, 53, 1, 2, 1, True),
            (84, 53, 2, 1, 2, False),
            (233, 147, 1, 2, 1, True),
            (233, 147, 2, 1, 2, False),
        ],
        pin_rows,
    )

    payload: dict[str, object] = {
        "mutation": args.mutation,
        "formula_sweep": {"cells": cells, "moved": moved},
        "rungs": rows,
        "construction_pins": pin_rows,
        "check_count": verdict.checks,
        "failures": verdict.failures,
    }
    write_outputs(args.out, payload)
    return verdict.exit_code()


if __name__ == "__main__":
    raise SystemExit(main())
