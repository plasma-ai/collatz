#!/usr/bin/env python3
"""Saturation ledger and primitive-pattern strict-channel census."""

from __future__ import annotations

from fractions import Fraction
import json
import random
from pathlib import Path
import sys
import time


HERE = Path(__file__).resolve().parent
SEED = 20260731
SAMPLES = 10_000
KS = tuple(range(8, 17))
PERIOD_CAP = 8


def hard_guard() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("REGISTERED-DOMAIN GUARD: side-leg bounds are fixed")


def v2(n: int) -> int | None:
    if n == 0:
        return None
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_fraction(x: Fraction) -> int | None:
    assert x.denominator & 1
    return v2(x.numerator)


def exact_full_ride(b: int, D: int) -> tuple[int, int, int, int]:
    hops = 0
    while True:
        A = 9 * b + 1
        valuation = v2(A)
        if valuation != 3:
            return hops, b, D, int(valuation)
        b = A // 8
        D += 2
        hops += 1


def exact_saturation_exit(b: int, D: int, K: int) -> tuple[int, int, int, int]:
    """Stop at the first child with fuel < K, not at the later rail end."""
    hops = 0
    while True:
        phi = v2(b + 1)
        if phi is None or phi < K:
            return hops, b, D, int(v2(9 * b + 1))
        A = 9 * b + 1
        valuation = v2(A)
        if valuation != 3:
            return hops, b, D, int(valuation)
        b = A // 8
        D += 2
        hops += 1


def saturation_ledger() -> dict[str, object]:
    rng = random.Random(SEED)
    failures: list[dict[str, object]] = []
    rows_by_K = {
        str(K): {
            "samples": 0,
            "max_hops": 0,
            "max_phi": 0,
            "max_bound_usage": 0.0,
            "fire_exits": 0,
            "ordinary_exits": 0,
            "extremal_witness": None,
        }
        for K in KS
    }
    for sample in range(SAMPLES):
        K = KS[rng.randrange(len(KS))]
        minimum_D = max(6, (K + 2) * 7 // 11)
        D = rng.randint(minimum_D, 96)
        conductor = 3**D
        max_phi = (conductor + 1).bit_length() - 1
        if max_phi < K:
            raise AssertionError((K, D, max_phi))
        phi = rng.randint(K, max_phi)
        max_u = conductor // (1 << phi)
        odd_count = (max_u + 1) // 2
        if odd_count <= 0:
            raise AssertionError((K, D, phi, max_u))
        u = 2 * rng.randrange(odd_count) + 1
        b = (1 << phi) * u - 1
        assert 0 < b < conductor and b & 1 and v2(b + 1) == phi

        full_hops, full_terminal_b, full_terminal_D, full_terminal_v = exact_full_ride(
            b, D
        )
        hops, terminal_b, terminal_D, terminal_v = exact_saturation_exit(b, D, K)
        full_predicted = max(0, (phi + 2) // 3 - 1)
        predicted = (phi - K) // 3 + 1
        bound = (Fraction(317, 200) * D - K) / 3 + 4
        formula_ok = hops == predicted and full_hops == full_predicted
        bound_ok = Fraction(hops) <= bound
        if not (formula_ok and bound_ok):
            failures.append(
                {
                    "sample": sample,
                    "K": K,
                    "D": D,
                    "b": b,
                    "phi": phi,
                    "saturation_hops": hops,
                    "saturation_predicted": predicted,
                    "full_ride_hops": full_hops,
                    "full_ride_predicted": full_predicted,
                    "bound": str(bound),
                    "terminal_b": terminal_b,
                    "terminal_D": terminal_D,
                    "terminal_v2_A": terminal_v,
                    "full_terminal_b": full_terminal_b,
                    "full_terminal_D": full_terminal_D,
                    "full_terminal_v2_A": full_terminal_v,
                }
            )

        row = rows_by_K[str(K)]
        row["samples"] += 1
        row["max_hops"] = max(row["max_hops"], hops)
        row["max_phi"] = max(row["max_phi"], phi)
        usage = float(Fraction(hops) / bound) if bound > 0 else float("inf")
        if usage >= row["max_bound_usage"]:
            row["max_bound_usage"] = usage
            row["extremal_witness"] = {
                "D": D,
                "b": b,
                "phi": phi,
                "saturation_hops": hops,
                "saturation_predicted": predicted,
                "full_ride_hops": full_hops,
                "full_ride_predicted": full_predicted,
                "bound": str(bound),
                "terminal_v2_A": terminal_v,
            }
        if terminal_v >= 4:
            row["fire_exits"] += 1
        else:
            row["ordinary_exits"] += 1
    return {
        "seed": SEED,
        "samples": SAMPLES,
        "K_range": list(KS),
        "D_cap": 96,
        "rows_by_K": rows_by_K,
        "failures": failures,
        "all_ride_formulas_and_bounds_pass": not failures,
    }


def primitive(pattern: tuple[int, ...]) -> bool:
    length = len(pattern)
    for divisor in range(1, length):
        if length % divisor == 0 and pattern == pattern[:divisor] * (length // divisor):
            return False
    return True


def rotations(pattern: tuple[int, ...]) -> list[tuple[int, ...]]:
    return sorted({pattern[i:] + pattern[:i] for i in range(len(pattern))})


def fixed_cycle(pattern: tuple[int, ...]) -> dict[str, object]:
    slope = Fraction(1)
    intercept = Fraction(0)
    for d in pattern:
        factor = Fraction(3**d, 2 ** (1 + d))
        slope = factor * slope
        intercept = factor * intercept + 1
    zstar = intercept / (1 - slope)
    trace: list[int | None] = []
    z = zstar
    for d in pattern:
        trace.append(v2_fraction(z))
        z = Fraction(3**d, 2 ** (1 + d)) * z + 1
    assert z == zstar
    demand = [1 + d for d in pattern]
    return {
        "pattern": list(pattern),
        "fixed_point": str(zstar),
        "slope": str(slope),
        "intercept": str(intercept),
        "valuation_trace": trace,
        "valuation_demand": demand,
        "compliant": trace == demand,
    }


def pattern_census() -> dict[str, object]:
    canonical_classes: dict[tuple[int, ...], None] = {}
    word_count = 0
    for length in range(1, PERIOD_CAP + 1):
        for mask in range(1 << length):
            pattern = tuple(2 if (mask >> i) & 1 else 1 for i in range(length))
            if not primitive(pattern):
                continue
            Delta = sum(pattern)
            E = length + Delta
            if 3**Delta <= 2**E:
                continue
            word_count += 1
            canonical_classes[min(rotations(pattern))] = None

    rows = []
    empty = []
    compliant = []
    constant_two_ok = False
    mixed_exhibit_ok = False
    for canonical in sorted(canonical_classes, key=lambda x: (len(x), x)):
        phase_rows = [fixed_cycle(rotation) for rotation in rotations(canonical)]
        class_ok = all(row["compliant"] for row in phase_rows)
        row = {
            "canonical_pattern": list(canonical),
            "length": len(canonical),
            "Delta": sum(canonical),
            "E": len(canonical) + sum(canonical),
            "rotations": phase_rows,
            "strict_channel_compliant": class_ok,
        }
        rows.append(row)
        (compliant if class_ok else empty).append(list(canonical))
        for phase in phase_rows:
            if phase["pattern"] == [2] and phase["fixed_point"] == "-8":
                constant_two_ok = phase["compliant"]
            if (
                phase["pattern"] == [2, 2, 2, 1]
                and phase["fixed_point"] == "-7256/139"
                and phase["valuation_trace"] == [3, 3, 3, 2]
            ):
                mixed_exhibit_ok = phase["compliant"]
    return {
        "period_cap": PERIOD_CAP,
        "primitive_supercritical_words_before_rotation_quotient": word_count,
        "rotation_classes": len(rows),
        "compliant_classes": len(compliant),
        "empty_classes": len(empty),
        "compliant_patterns": compliant,
        "empty_patterns": empty,
        "rows": rows,
        "registered_examples": {
            "constant_two_minus8": constant_two_ok,
            "2221_minus7256_over139": mixed_exhibit_ok,
        },
        "implementation_checks_pass": constant_two_ok and mixed_exhibit_ok,
    }


def main() -> None:
    hard_guard()
    started = time.monotonic()
    ledger = saturation_ledger()
    census = pattern_census()
    (HERE / "saturation_ledger.json").write_text(
        json.dumps(ledger, indent=2, sort_keys=True) + "\n"
    )
    (HERE / "pattern_census.json").write_text(
        json.dumps(census, indent=2, sort_keys=True) + "\n"
    )
    result = {
        "saturation_pass": ledger["all_ride_formulas_and_bounds_pass"],
        "saturation_samples": ledger["samples"],
        "primitive_supercritical_words": census[
            "primitive_supercritical_words_before_rotation_quotient"
        ],
        "rotation_classes": census["rotation_classes"],
        "compliant_classes": census["compliant_classes"],
        "empty_classes": census["empty_classes"],
        "implementation_checks_pass": census["implementation_checks_pass"],
        "elapsed_seconds": time.monotonic() - started,
    }
    (HERE / "side_legs_verdict.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print("RESULT " + json.dumps(result, sort_keys=True))
    raise SystemExit(
        0
        if result["saturation_pass"] and result["implementation_checks_pass"]
        else 1
    )


if __name__ == "__main__":
    main()
