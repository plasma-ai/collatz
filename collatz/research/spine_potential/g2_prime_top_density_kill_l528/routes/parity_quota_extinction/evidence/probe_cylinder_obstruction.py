#!/usr/bin/env python3
"""Exact positive-lift witnesses for every filed negative rail cylinder."""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time


ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "collatz" / "lemmas.md").is_file()
)
SOURCE = (
    ROOT
    / "collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes"
    / "parity_quota_extinction/evidence/util/pattern_census.json"
)
KS = tuple(range(9, 17))


def hard_guard() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("REGISTERED-DOMAIN GUARD: one output path only")


def v2_integer(value: int) -> int:
    assert value
    value = abs(value)
    return (value & -value).bit_length() - 1


def v2_fraction(value: Fraction) -> int:
    assert value.denominator & 1
    return v2_integer(value.numerator)


def fraction_mod(value: Fraction, modulus: int) -> int:
    assert value.denominator & 1
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def main() -> None:
    hard_guard()
    started = time.monotonic()
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    assert source["implementation_checks_pass"]
    assert source["rotation_classes"] == 12
    records = []
    rotations = 0
    edges = 0
    witnesses = 0
    for class_row in source["rows"]:
        for rotation in class_row["rotations"]:
            rotations += 1
            pattern = tuple(int(d) for d in rotation["pattern"])
            z0 = Fraction(rotation["fixed_point"])
            assert z0 < 0 and rotation["compliant"]
            for K in KS:
                z = z0
                first = None
                for index, d in enumerate(pattern):
                    e = 1 + d
                    assert K > e
                    assert v2_fraction(z) == e
                    input_modulus = 1 << (K + e)
                    positive_lift = fraction_mod(z, input_modulus)
                    assert 0 < positive_lift < input_modulus
                    assert v2_integer(positive_lift) == e
                    positive_image = 3**d * (positive_lift >> e) + 1
                    assert positive_image > 0
                    z_next = Fraction(3**d, 2**e) * z + 1
                    assert positive_image % (1 << K) == fraction_mod(
                        z_next, 1 << K
                    )
                    if first is None:
                        first = {
                            "index": index,
                            "d": d,
                            "e": e,
                            "negative_input": str(z),
                            "positive_input_lift": str(positive_lift),
                            "positive_integer_image": str(positive_image),
                            "negative_output": str(z_next),
                            "output_residue_mod_2K": positive_image % (1 << K),
                        }
                    z = z_next
                    edges += 1
                    witnesses += 1
                assert z == z0
                records.append(
                    {
                        "pattern": list(pattern),
                        "K": K,
                        "edge_count": len(pattern),
                        "cycle_returns": True,
                        "first_positive_edge_witness": first,
                    }
                )
    result = {
        "probe": "finite_cylinder_negative_rail_indistinguishability",
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "registered_K": list(KS),
        "rotation_classes": source["rotation_classes"],
        "rotations_checked": rotations,
        "rail_cycles_at_precision_checked": len(records),
        "rail_edges_checked": edges,
        "positive_lift_witnesses": witnesses,
        "all_negative_rail_edges_have_positive_exact_lifts": True,
        "records": records,
        "elapsed_seconds": time.monotonic() - started,
    }
    output = Path(sys.argv[1])
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "RESULT "
        + json.dumps(
            {
                key: result[key]
                for key in (
                    "rotation_classes",
                    "rotations_checked",
                    "rail_cycles_at_precision_checked",
                    "rail_edges_checked",
                    "positive_lift_witnesses",
                    "all_negative_rail_edges_have_positive_exact_lifts",
                    "elapsed_seconds",
                )
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

