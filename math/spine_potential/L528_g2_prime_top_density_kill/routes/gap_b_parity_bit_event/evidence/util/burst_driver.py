#!/usr/bin/env python3
"""Exact driver for the burst-over-surplus subclass kill.

The proof itself is in DERIVATION.md.  This leg checks every finite algebraic
carrier used there, exercises genuine plus-lane return instances, constructs
an aperiodic target-profile fixture, and gives the sign mutation teeth.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from attack_core import macro_instance


MUTATIONS = (
    "burst_repunit_base16",
    "burst_twin_transport",
    "burst_drop_correction",
    "burst_wrong_y_scale",
)


class MutationFired(AssertionError):
    pass


class Audit:
    def __init__(self, selected: str | None):
        self.selected = selected
        self.checks = 0
        self.witnesses: dict[str, str] = {}

    def require(self, condition: bool, message: str) -> None:
        self.checks += 1
        if not condition:
            raise AssertionError(message)

    def mutation(self, name: str, true_condition: bool, false_variant: bool, witness: str) -> None:
        self.require(true_condition, f"true assertion failed before mutation {name}: {witness}")
        if not false_variant and name not in self.witnesses:
            self.witnesses[name] = witness
        if self.selected == name and not false_variant:
            raise MutationFired(f"MUTATION {name} fired: {witness}")


def y_coordinate_instances(audit: Audit, value_limit: int) -> dict[str, object]:
    rows = 0
    first: dict[str, object] | None = None
    for X in range(1, value_limit, 2):
        pair = macro_instance(X)
        if pair is None:
            continue
        one, two = pair
        a = one.r + 2
        an = two.r + 2
        z = one.unit
        zn = two.unit
        Y = (1 << (2 * a - 1)) * z
        Yn = (1 << (2 * an - 1)) * zn
        lam = Fraction(pow(3, a), 1 << (2 * a - 1))
        audit.require(Yn == lam * Y + 1, f"Y recurrence failed X={X}")
        correction = Fraction(Yn, Yn - 1)
        audit.mutation(
            "burst_drop_correction",
            Fraction(Yn) == Y * lam * correction,
            Fraction(Yn) == Y * lam,
            f"X={X}, a={a}->{an}, Y={Y}->{Yn}, correction={correction}",
        )
        wrong_Y = (1 << (2 * a - 2)) * z
        wrong_Yn = (1 << (2 * an - 2)) * zn
        audit.mutation(
            "burst_wrong_y_scale",
            Yn == lam * Y + 1,
            Fraction(wrong_Yn) == lam * wrong_Y + 1,
            f"X={X}, a={a}->{an}, correct_Y={Y}->{Yn}, half_Y={wrong_Y}->{wrong_Yn}",
        )
        audit.require(Yn == (3 * two.X - 1) // 2, "Y/anchor dictionary failed")
        audit.require(Yn - 1 == 3 * (two.X - 1) // 2, "correction denominator dictionary failed")
        rows += 1
        if first is None:
            first = {
                "X": X,
                "a": a,
                "next_a": an,
                "Y": Y,
                "next_Y": Yn,
                "lambda": [lam.numerator, lam.denominator],
                "correction": [correction.numerator, correction.denominator],
            }
    audit.require(rows > 100, "too few Y-coordinate instances")
    return {"instances": rows, "first": first}


def repunit_bursts(audit: Audit, max_h: int) -> dict[str, object]:
    rows: list[dict[str, int]] = []
    for h in range(1, max_h + 1):
        z0 = 3 * pow(8, h) - 1
        z = z0
        for _ in range(h):
            numerator = 9 * z + 1
            audit.require(numerator % 8 == 0, f"plus burst lost integrality h={h}")
            z = numerator // 8
        audit.require(pow(8, h) * (z + 1) == pow(9, h) * (z0 + 1), f"repunit identity failed h={h}")
        audit.require((z0 + 1) % pow(8, h) == 0 and z0 + 1 >= pow(8, h), f"plus burst lower bound failed h={h}")
        audit.mutation(
            "burst_repunit_base16",
            (z0 + 1) % pow(8, h) == 0,
            (z0 + 1) % pow(16, h) == 0,
            f"h={h}, z0={z0}, exact_v2={3*h}",
        )

        # The sign-flipped recurrence has the realized fixed point z=1:
        # 8z'=9z-1.  Its run congruence is based on z-1, which can vanish,
        # so the positive lower bound that drives the plus proof disappears.
        twin_z = 1
        for _ in range(h):
            twin_z = (9 * twin_z - 1) // 8
            audit.require(twin_z == 1, "twin fixed point drifted")
        audit.mutation(
            "burst_twin_transport",
            z0 + 1 >= pow(8, h),
            twin_z - 1 >= pow(8, h),
            f"h={h}, plus_z+1={z0+1}, twin_z-1={twin_z-1}",
        )
        rows.append({"h_edges": h, "plus_z_start": z0, "plus_z_end": z, "twin_z": twin_z})
    return {"rows": rows, "plus_limit_z": -1, "plus_limit_anchor": -5, "twin_fixed": [2, 1]}


def power_two_spacer_profile(audit: Audit, max_m: int) -> dict[str, object]:
    """Aperiodic {2,3} profile inside the killed named subclass.

    a_i=3 exactly at powers of two and 2 elsewhere.  At j=2^m+1 it
    has h=2^m-2 consecutive 22 edges before the next spacer.  We use the
    exact elementary bracket log_2(3)<8/5 (3^5<2^8) to certify
    3h-Delta_j > (15h-j)/5 -> infinity without floating point.
    """
    audit.require(pow(3, 5) < pow(2, 8), "log2(3)<8/5 bracket failed")
    audit.require(pow(3, 2) > pow(2, 3), "alpha>0 bracket failed")
    rows: list[dict[str, int]] = []
    previous_lower = -10**9
    for m in range(3, max_m + 1):
        j = (1 << m) + 1
        h = (1 << m) - 2
        R = m + 1  # powers 1,2,...,2^m occur before j
        lower_numerator = 15 * h - j  # five times 3h-j/5
        audit.require(lower_numerator > previous_lower, "burst lower bound did not grow")
        previous_lower = lower_numerator
        # Delta_j = alpha*j-beta*R as a pair const + coeff*lambda.
        delta_const = -3 * j - 2 * R
        delta_lambda_coeff = 2 * j + R
        rows.append({
            "m": m,
            "run_start_j": j,
            "h_edges": h,
            "R_j": R,
            "Delta_constant": delta_const,
            "Delta_lambda_coefficient": delta_lambda_coeff,
            "five_times_burst_score_lower_bound": lower_numerator,
        })
    audit.require(rows[-1]["five_times_burst_score_lower_bound"] > 1000, "profile fixture too short")
    return {
        "definition": "a_i=3 iff i is a positive power of two; otherwise a_i=2",
        "properties": [
            "aperiodic",
            "both symbols occur infinitely often",
            "mean(a)->2",
            "Delta_j->infinity",
            "burst score unbounded",
        ],
        "rows": rows,
    }


def run(args: argparse.Namespace, audit: Audit) -> dict[str, object]:
    return {
        "stamp": "126.1",
        "named_subclass": "burst-over-surplus target tails",
        "Y_coordinate": y_coordinate_instances(audit, args.value_limit),
        "repunit_bursts": repunit_bursts(audit, args.max_h),
        "aperiodic_profile_fixture": power_two_spacer_profile(audit, args.max_m),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=Path(__file__).with_name("burst_output.json"))
    ap.add_argument("--mutation", choices=MUTATIONS)
    ap.add_argument("--value-limit", type=int, default=1 << 18)
    ap.add_argument("--max-h", type=int, default=24)
    ap.add_argument("--max-m", type=int, default=14)
    args = ap.parse_args()
    audit = Audit(args.mutation)
    try:
        payload = run(args, audit)
        if args.mutation:
            raise AssertionError(f"MUTATION DID NOT FIRE: {args.mutation}")
        missing = sorted(set(MUTATIONS) - set(audit.witnesses))
        audit.require(not missing, f"missing mutation witnesses: {missing}")
        payload.update({"result": "PASS", "exact_checks": audit.checks, "mutation_witnesses": audit.witnesses})
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"BURST PASS: checks={audit.checks}; mutations={len(audit.witnesses)}")
        return 0
    except MutationFired as exc:
        payload = {"stamp": "126.1", "result": "MUTATION_FIRED", "mutation": args.mutation, "failure": str(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(str(exc))
        return 1
    except Exception as exc:
        payload = {"stamp": "126.1", "result": "FAIL", "mutation": args.mutation, "failure": repr(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"BURST FAIL: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
