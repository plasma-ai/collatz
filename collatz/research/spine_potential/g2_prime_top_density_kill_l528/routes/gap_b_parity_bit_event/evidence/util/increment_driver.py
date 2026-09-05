#!/usr/bin/env python3
"""Exact driver for the excess law and the reduced MAC coordinate."""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product
from pathlib import Path

from attack_core import macro_instance


MUTATIONS = (
    "excess_reverse",
    "excess_wrong_clock",
    "mac_reduced_shift",
    "mac_reduced_drop_one",
    "repunit_base16",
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


def excess_law(audit: Audit, max_blocks: int) -> dict[str, object]:
    rows = 0
    supercritical = 0
    first_super: dict[str, object] | None = None
    for j in range(1, max_blocks + 1):
        for k in range(j + 1):
            D = j + k
            N = 2 * j + k
            ledger = Fraction(1 << N, pow(3, D))
            is_super = (1 << N) < pow(3, D)
            rows += 1
            supercritical += is_super
            audit.mutation(
                "excess_reverse",
                (ledger < 1) == is_super,
                (ledger < 1) == ((1 << N) > pow(3, D)),
                f"j={j}, k={k}, 2^N={1<<N}, 3^D={pow(3,D)}, ledger={ledger}",
            )
            wrong_N = j + k
            audit.mutation(
                "excess_wrong_clock",
                (ledger < 1) == is_super,
                (ledger < 1) == ((1 << wrong_N) < pow(3, D)),
                f"j={j}, k={k}, N={N}, wrong_N={wrong_N}, D={D}",
            )
            # Symbolic identity in Q[lambda]: rho has coefficient D and
            # constant -N; (lambda-1)k-(2-lambda)j has the same pair.
            rho_pair = (-N, D)
            excess_pair = (-(k + 2 * j), k + j)
            audit.require(rho_pair == excess_pair, f"symbolic excess identity failed j={j}, k={k}")
            if is_super and first_super is None:
                first_super = {"j": j, "k": k, "D": D, "N": N, "ledger": [ledger.numerator, ledger.denominator]}

    # Exact near-critical prefixes: choose the least k making the power
    # comparison strict.  Their excess is bounded by one count, illustrating
    # why the convergent ledger is stronger than the one-index inequality.
    near: list[dict[str, int]] = []
    for j in range(8, max_blocks * 8 + 1, 8):
        k = 0
        while (1 << (2 * j + k)) >= pow(3, j + k):
            k += 1
        assert k <= j
        near.append({"j": j, "least_supercritical_k": k})
    return {
        "rows": rows,
        "supercritical_rows": supercritical,
        "first_supercritical": first_super,
        "near_critical_exact_power_comparisons": near,
        "proof_object": "rho=(lambda-1)(k-p_star*j) in Q[lambda]",
    }


def reduced_mac(audit: Audit, value_limit: int) -> dict[str, object]:
    rows = 0
    first: dict[str, int] | None = None
    max_a = 0
    for X in range(1, value_limit, 2):
        pair = macro_instance(X)
        if pair is None:
            continue
        one, two = pair
        a = one.r + 2
        an = two.r + 2
        z = one.unit
        zn = two.unit
        lhs = (1 << (2 * an - 1)) * zn
        rhs = pow(3, a) * z + 1
        rows += 1
        max_a = max(max_a, a, an)
        audit.mutation(
            "mac_reduced_shift",
            lhs == rhs,
            (1 << (2 * an - 2)) * zn == rhs,
            f"X={X}, a={a}->{an}, z={z}->{zn}, lhs={lhs}, rhs={rhs}",
        )
        audit.mutation(
            "mac_reduced_drop_one",
            lhs == rhs,
            lhs == pow(3, a) * z,
            f"X={X}, a={a}->{an}, z={z}->{zn}, lhs={lhs}",
        )
        audit.require(z % 2 == 1 and z % 3 != 0, "reduced MAC unit condition failed")
        audit.require((pow(2, 2 * an - 1, 9) * (zn % 9)) % 9 == 1, "mod-9 shadow failed")
        if first is None:
            first = {"X": X, "a": a, "next_a": an, "z": z, "next_z": zn}
    audit.require(rows > 100, "too few reduced MAC rows")

    repunit: list[dict[str, int]] = []
    for h in range(1, 25):
        # CRT-compatible least convenient positive start: z=-1 mod 8^h
        # and z=2 mod 3.  It gives h exact all-a=2 edges.
        z0 = 3 * pow(8, h) - 1
        z = z0
        for _ in range(h):
            numerator = 9 * z + 1
            audit.require(numerator % 8 == 0, f"repunit hop not integral h={h}")
            z = numerator // 8
        audit.require(z == 3 * pow(9, h) - 1, f"repunit closed form failed h={h}")
        audit.require((z0 + 1) % pow(8, h) == 0, f"repunit modulus failed h={h}")
        audit.mutation(
            "repunit_base16",
            (z0 + 1) % pow(8, h) == 0,
            (z0 + 1) % pow(16, h) == 0,
            f"h={h}, z0={z0}, v2(z0+1)={3*h}",
        )
        repunit.append({"h": h, "z_start": z0, "z_end": z})

    getcontext().prec = 80
    lam = Decimal(3).ln() / Decimal(2).ln()
    beta = Decimal(2) - lam
    threshold = Decimal(1) / beta
    frequency = Decimal(3) - threshold
    # Exact coefficient check: 2 beta + alpha = 1.
    # beta=(2,-1), alpha=(-3,2) as constant/lambda pairs.
    audit.require((2 * 2 - 3, 2 * -1 + 2) == (1, 0), "threshold coefficient identity failed")
    return {
        "instances": rows,
        "max_a": max_a,
        "first": first,
        "mean_a_threshold_decimal": str(threshold),
        "forced_a_equals_2_frequency_decimal": str(frequency),
        "repunit_runs": repunit,
        "two_adic_limits": {"z": -1, "anchor_X": -5},
    }


def run(args: argparse.Namespace, audit: Audit) -> dict[str, object]:
    return {
        "stamp": "126.1",
        "excess_law": excess_law(audit, args.max_blocks),
        "MAC_reduced": reduced_mac(audit, args.value_limit),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=Path(__file__).with_name("increment_output.json"))
    ap.add_argument("--mutation", choices=MUTATIONS)
    ap.add_argument("--max-blocks", type=int, default=80)
    ap.add_argument("--value-limit", type=int, default=1 << 18)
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
        print(f"INCREMENT PASS: checks={audit.checks}; mutations={len(audit.witnesses)}")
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
        print(f"INCREMENT FAIL: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
