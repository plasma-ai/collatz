#!/usr/bin/env python3
"""Fresh exact driver for the 126.1 recovered corner-product bank.

The output path is explicit and defaults beside this script.  A selected
mutation deliberately substitutes one false assertion; its first exact
witness is written to the output and the process exits nonzero.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, replace
from fractions import Fraction
from pathlib import Path
from typing import Callable

from attack_core import (
    EMPTY_PREFIX,
    Prefix,
    admitted_anchor,
    anchor_depth,
    dict_coordinate,
    extend_prefix,
    fraction_pair,
    macro_instance,
    next_anchor,
    phi_gamma,
    return_record,
    vp,
)


MUTATIONS = (
    "drop_epsilon",
    "halve_d_scale",
    "current_prefix_rate",
    "flip_deposit_sign",
    "erase_plus_one_shift",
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


@dataclass(frozen=True)
class TreeState:
    prefix: Prefix
    twos: int = 0
    zero_run: int = 0
    zero_run_has_two: bool = False
    longest_zero_run_with_two: int = 0


def d1_prefix_tree(audit: Audit, depth: int) -> dict[str, int]:
    frontier = [EMPTY_PREFIX]
    edges = 0
    stable_edges = 0
    shift_hits = 0
    for _ in range(depth):
        nxt: list[Prefix] = []
        for prefix in frontier:
            for d in (1, 2):
                ext = extend_prefix(prefix, d)
                edges += 1
                audit.require(ext.prefix.n >= prefix.n, "cylinder minima not monotone")
                audit.require(
                    ext.prefix.n == prefix.n + (1 << prefix.N) * (ext.t + (1 << d) * ext.s),
                    "N1 increment failed",
                )
                audit.require(
                    (ext.prefix.n == prefix.n) == (ext.t == 0 and ext.s == 0),
                    "strong stabilization cell failed",
                )
                stable_edges += ext.prefix.n == prefix.n
                shift_hits += ext.t != 0
                if ext.t:
                    true_rate = ext.prefix.n >= (1 << prefix.N)
                    false_rate = prefix.n >= (1 << prefix.N)
                    audit.mutation(
                        "current_prefix_rate",
                        true_rate,
                        false_rate,
                        f"N={prefix.N}, n_current={prefix.n}, t={ext.t}, n_next={ext.prefix.n}",
                    )
                nxt.append(ext.prefix)
        frontier = nxt
    return {"levels": depth, "edges": edges, "stable_edges": stable_edges, "shift_hits": shift_hits}


def budget_rows(audit: Audit, full_depth: int) -> dict[str, object]:
    frontier = [EMPTY_PREFIX]
    zero_rows = 0
    all_rows = 0
    p2_counterexample_checked = False
    first_fixture: dict[str, object] | None = None
    for _ in range(full_depth):
        nxt: list[Prefix] = []
        for prefix in frontier:
            for d in (1, 2):
                ext = extend_prefix(prefix, d)
                if prefix.D:
                    data = dict_coordinate(prefix, d)
                    all_rows += 1
                    modulus = 1 << d
                    t = int(data["t_formula"])
                    inv = pow(pow(3, prefix.D), -1, modulus)
                    erased = (-prefix.x * inv) % modulus
                    audit.mutation(
                        "erase_plus_one_shift",
                        t == data["extension"].t,
                        erased == data["extension"].t,
                        f"N={prefix.N}, D={prefix.D}, x={prefix.x}, d={d}, true_t={t}, erased_t={erased}",
                    )
                    if data["extension"].t == 0:
                        zero_rows += 1
                        phi = data["phi"]
                        Z = data["Z"]
                        eps = data["eps"]
                        true_identity = phi == (1 << d) * Z - eps
                        audit.mutation(
                            "drop_epsilon",
                            true_identity,
                            phi == (1 << d) * Z,
                            f"N={prefix.N}, D={prefix.D}, d={d}, Phi={phi}, Z={Z}, eps={eps}",
                        )
                        audit.mutation(
                            "halve_d_scale",
                            true_identity,
                            phi == (1 << (d - 1)) * Z - eps,
                            f"N={prefix.N}, D={prefix.D}, d={d}, Phi={phi}, Z={Z}, eps={eps}",
                        )
                        B = (Z.numerator + Z.denominator - 1) // Z.denominator
                        audit.require(Fraction(0) < phi < 4 * B, "BUD bound failed")
                        if first_fixture is None:
                            first_fixture = {
                                "N": prefix.N,
                                "D": prefix.D,
                                "d": d,
                                "Phi": fraction_pair(phi),
                                "Z": fraction_pair(Z),
                                "epsilon": fraction_pair(eps),
                                "B": B,
                            }
                nxt.append(ext.prefix)
        frontier = nxt

    # The all-depth-one gap-one word is a necessary fence: Gamma diverges.
    p = EMPTY_PREFIX
    for j in range(1, 13):
        p = extend_prefix(p, 1).prefix
        _, gamma, _ = phi_gamma(p)
        expected = Fraction(4**j, 3**j) - 1
        audit.require(p.n == 1 and p.x == 1 and gamma == expected, "P2 all-depth-one fence failed")
    p2_counterexample_checked = True
    return {
        "all_DICT_rows": all_rows,
        "zero_shift_budget_rows": zero_rows,
        "first_zero_shift_fixture": first_fixture,
        "all_depth_one_Gamma_diverges_fixture": p2_counterexample_checked,
    }


def value_laws(audit: Audit, limit: int) -> dict[str, int]:
    admitted = 0
    odd_exit_checks = 0
    run_checks = 0
    v3_checks = 0
    for x in range(1, limit, 2):
        adm_residue = x % 8 == 1 or x % 16 == 11
        adm = admitted_anchor(x)
        audit.require(adm == adm_residue, f"ADM failed at x={x}")
        if not adm:
            continue
        admitted += 1
        d = anchor_depth(x)
        V = vp(x - 1, 2) if x != 1 else None
        if x != 1:
            audit.require((d == 1) == (V >= 3), f"LET failed at x={x}")
            audit.require((d == 2) == (V == 1), f"LET depth-two failed at x={x}")
        xp = next_anchor(x)
        if d == 1:
            audit.require(xp - 1 == 3 * (x - 1) // 4, f"DROP1 failed at x={x}")
            if x != 1:
                audit.require(vp(xp - 1, 2) == V - 2, f"DROP1 valuation failed at x={x}")
        else:
            audit.require(vp(xp - 1, 3) == 1, f"DROP2 v3 failed at x={x}")
            audit.require(vp(xp - 1, 2) == vp(3 * x - 1, 2) - 3, f"DROP2 v2 failed at x={x}")
        # V3 is indexed from n >= 1: check the second hop of every
        # two-hop admitted segment, not the unqualified initial anchor.
        if admitted_anchor(xp):
            d1 = anchor_depth(xp)
            xpp = next_anchor(xp)
            audit.require(
                (d1 == 1 and xpp % 9 == 1) or (d1 == 2 and xpp % 9 == 4),
                f"V3 failed on second hop x={x}->{xp}->{xpp}",
            )
            v3_checks += 1

        if x != 1 and V % 2 == 0:
            steps = (V - 2) // 2
            cur = x
            for _ in range(steps):
                audit.require(admitted_anchor(cur) and anchor_depth(cur) == 1, f"ODD path failed at x={x}")
                cur = next_anchor(cur)
            audit.require(not admitted_anchor(cur) and vp(cur - 1, 2) == 2, f"ODD exit failed at x={x}")
            odd_exit_checks += 1

        if x != 1 and V % 2 == 1:
            cur = x
            run = 0
            while admitted_anchor(cur) and anchor_depth(cur) == 1:
                run += 1
                cur = next_anchor(cur)
            audit.require(run == (V - 1) // 2, f"RUN failed at x={x}")
            audit.require(x - 1 >= (1 << (2 * run + 1)), f"RUN floor failed at x={x}")
            run_checks += 1
    return {
        "odd_values": limit // 2,
        "admitted": admitted,
        "ODD_exit_checks": odd_exit_checks,
        "RUN_checks": run_checks,
        "V3_checks": v3_checks,
    }


def macro_rows(audit: Audit, limit: int) -> dict[str, object]:
    rows = 0
    max_r = 0
    first: dict[str, int] | None = None
    for X in range(1, limit, 2):
        pair = macro_instance(X)
        if pair is None:
            continue
        one, two = pair
        rows += 1
        max_r = max(max_r, one.r, two.r)
        lhs = (1 << (2 * two.r + 3)) * two.unit
        rhs = pow(3, one.r + 2) * one.unit + 1
        audit.mutation(
            "flip_deposit_sign",
            lhs == rhs,
            lhs == pow(3, one.r + 2) * one.unit - 1,
            f"X={X}, r={one.r}->{two.r}, unit={one.unit}->{two.unit}, lhs={lhs}, plus_rhs={rhs}",
        )
        audit.require(one.unit % 2 == 1 and one.unit % 3 != 0, "MAC unit condition failed")
        if first is None:
            first = {
                "X": X,
                "r": one.r,
                "next_r": two.r,
                "unit": one.unit,
                "next_unit": two.unit,
            }
    audit.require(rows > 100, "too few MAC instances")
    audit.require((1 << 3) * 1 == pow(3, 2) * 1 - 1, "twin fixed point missing")
    audit.require((1 << 3) * 1 != pow(3, 2) * 1 + 1, "plus sign admitted twin fixed point")
    return {"instances": rows, "max_r": max_r, "first": first, "twin_fixed": [2, 1]}


def t9_tree(audit: Audit, depth: int, sample_every: int, width_cap: int) -> dict[str, object]:
    frontier = [TreeState(EMPTY_PREFIX)]
    samples: list[dict[str, object]] = []
    rows = 0
    max_width = 1
    for level in range(1, depth + 1):
        nxt: list[TreeState] = []
        for state in frontier:
            for d in (1, 2):
                ext = extend_prefix(state.prefix, d)
                rows += 1
                if ext.s != 0:
                    continue
                if ext.t == 0:
                    zr = state.zero_run + 1
                    has_two = state.zero_run_has_two or d == 2
                    longest = max(state.longest_zero_run_with_two, zr if has_two else 0)
                else:
                    zr = 0
                    has_two = False
                    longest = state.longest_zero_run_with_two
                nxt.append(TreeState(ext.prefix, state.twos + (d == 2), zr, has_two, longest))
        frontier = nxt
        max_width = max(max_width, len(frontier))
        audit.require(len(frontier) <= width_cap, f"T9 width cap exceeded at {level}")
        if level % sample_every == 0:
            max_twos = max(s.twos for s in frontier)
            samples.append({
                "blocks": level,
                "width": len(frontier),
                "max_twos": max_twos,
                "max_density": [max_twos, level],
            })
    high = [s for s in frontier if 20 * s.twos >= 9 * depth]
    return {
        "rows": rows,
        "max_width": max_width,
        "samples": samples,
        "high_density_survivors_at_least_9_over_20": len(high),
        "least_high_density_minimum_bits": min(s.prefix.n.bit_length() for s in high),
        "longest_zero_shift_run_with_depth_two_all_survivors": max(
            s.longest_zero_run_with_two for s in frontier
        ),
        "longest_zero_shift_run_with_depth_two_high_density": max(
            s.longest_zero_run_with_two for s in high
        ),
    }


def run(args: argparse.Namespace, audit: Audit) -> dict[str, object]:
    return {
        "stamp": "126.1",
        "driver": "fresh recovered-product bank",
        "D1": d1_prefix_tree(audit, args.full_depth),
        "D3_budget": budget_rows(audit, args.full_depth),
        "D4_trimmed_value_laws": value_laws(audit, args.value_limit),
        "MAC": macro_rows(audit, args.value_limit),
        "T9_extension": t9_tree(audit, args.tree_depth, args.sample_every, args.tree_width),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=Path(__file__).with_name("bank_output.json"))
    ap.add_argument("--mutation", choices=MUTATIONS)
    ap.add_argument("--full-depth", type=int, default=12)
    ap.add_argument("--value-limit", type=int, default=1 << 18)
    ap.add_argument("--tree-depth", type=int, default=400)
    ap.add_argument("--tree-width", type=int, default=5000)
    ap.add_argument("--sample-every", type=int, default=50)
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
        print(f"BANK PASS: checks={audit.checks}; mutations={len(audit.witnesses)}")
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
        print(f"BANK FAIL: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
