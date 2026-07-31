#!/usr/bin/env python3
"""Structurally disjoint exact-integer reproduction for repaired L393(a)+(b).

The factorization is checked by canonical reduced ordered binary decision
diagrams (ROBDDs), not by enumerating the sixteen occupancy masks.  The
Syracuse transfer is checked through the additive affine-composition identity

    2^e_p x_p = 3^p x_0 + sum_{j<p} 3^(p-1-j) 2^e_j,

not through the product recurrence used by the claim evidence.  Orbit prefixes
come from a SHA-256 counter stream chosen by this verifier and use a direct
odd-to-odd valuation step.  Every verdict comparison is over integers.
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


PIN = "363fde285d4b853069cfe1c820ea5d7b50278498"
CLAIM_PATH = "math/g2_divergence/L393_exact_factorization/_index.md"
PROOF_PATH = "math/g2_divergence/L393_exact_factorization/_proof.md"
CLAIM_SHA256 = "9a6e974cb56923d26b1d550672288e4b75ac46200d581f39a5f20051423c12a0"
PROOF_SHA256 = "42ba0161e6b97f375c137e27e6569879ad74fdcb56eac373b291490c20d08274"


class BDD:
    """A minimal canonical ROBDD package with variable order fixed at creation."""

    def __init__(self, variables: tuple[str, ...]) -> None:
        self.variables = variables
        self.rank = {name: index for index, name in enumerate(variables)}
        self.nodes: dict[int, tuple[int, int, int]] = {}
        self.unique: dict[tuple[int, int, int], int] = {}
        self.next_id = 2
        self.apply_cache: dict[tuple[str, int, int], int] = {}
        self.not_cache: dict[int, int] = {0: 1, 1: 0}

    def make(self, variable: int, low: int, high: int) -> int:
        if low == high:
            return low
        key = (variable, low, high)
        if key not in self.unique:
            self.unique[key] = self.next_id
            self.nodes[self.next_id] = key
            self.next_id += 1
        return self.unique[key]

    def var(self, name: str) -> int:
        return self.make(self.rank[name], 0, 1)

    def neg(self, root: int) -> int:
        if root in self.not_cache:
            return self.not_cache[root]
        variable, low, high = self.nodes[root]
        result = self.make(variable, self.neg(low), self.neg(high))
        self.not_cache[root] = result
        return result

    def apply(
        self, name: str, operation: Callable[[bool, bool], bool], left: int, right: int
    ) -> int:
        key = (name, left, right)
        if key in self.apply_cache:
            return self.apply_cache[key]
        if left < 2 and right < 2:
            result = int(operation(bool(left), bool(right)))
            self.apply_cache[key] = result
            return result
        left_var = self.nodes[left][0] if left >= 2 else len(self.variables)
        right_var = self.nodes[right][0] if right >= 2 else len(self.variables)
        variable = min(left_var, right_var)
        if left_var == variable:
            _, left_low, left_high = self.nodes[left]
        else:
            left_low = left_high = left
        if right_var == variable:
            _, right_low, right_high = self.nodes[right]
        else:
            right_low = right_high = right
        low = self.apply(name, operation, left_low, right_low)
        high = self.apply(name, operation, left_high, right_high)
        result = self.make(variable, low, high)
        self.apply_cache[key] = result
        return result

    def conj(self, left: int, right: int) -> int:
        return self.apply("and", lambda a, b: a and b, left, right)

    def disj(self, left: int, right: int) -> int:
        return self.apply("or", lambda a, b: a or b, left, right)

    def equiv(self, left: int, right: int) -> int:
        return self.apply("iff", lambda a, b: a == b, left, right)

    def implies(self, left: int, right: int) -> int:
        return self.disj(self.neg(left), right)

    def all_of(self, roots: list[int]) -> int:
        result = 1
        for root in roots:
            result = self.conj(result, root)
        return result

    def any_of(self, roots: list[int]) -> int:
        result = 0
        for root in roots:
            result = self.disj(result, root)
        return result

    def witness(self, root: int) -> dict[str, int] | None:
        """Return one satisfying assignment, preferring high branches."""
        if root == 0:
            return None
        if root == 1:
            return {name: 0 for name in self.variables}
        variable, low, high = self.nodes[root]
        tail = self.witness(high)
        bit = 1
        if tail is None:
            tail = self.witness(low)
            bit = 0
        if tail is None:
            return None
        tail[self.variables[variable]] = bit
        return tail

    def support(self, root: int) -> tuple[str, ...]:
        """Return the variables occurring in the canonical reachable graph."""
        pending = [root]
        seen: set[int] = set()
        variables: set[int] = set()
        while pending:
            node = pending.pop()
            if node < 2 or node in seen:
                continue
            seen.add(node)
            variable, low, high = self.nodes[node]
            variables.add(variable)
            pending.extend((low, high))
        return tuple(self.variables[index] for index in sorted(variables))


def exact_one(bdd: BDD, roots: list[int]) -> int:
    """BDD for exactly one member of roots being true."""
    at_least_one = bdd.any_of(roots)
    exclusions: list[int] = []
    for index, left in enumerate(roots):
        for right in roots[index + 1 :]:
            exclusions.append(bdd.neg(bdd.conj(left, right)))
    return bdd.conj(at_least_one, bdd.all_of(exclusions))


@dataclass
class LogicResult:
    ok: bool
    details: list[str]


def check_logic(mutation: str) -> LogicResult:
    details: list[str] = []
    ok = True

    partition = BDD(("T", "F"))
    tame = partition.var("T")
    finite = partition.var("F")
    cell_a = partition.conj(tame, finite)
    cell_b = (
        tame
        if mutation == "partition_overlap"
        else partition.conj(tame, partition.neg(finite))
    )
    cell_c = partition.conj(partition.neg(tame), finite)
    cell_d = partition.conj(partition.neg(tame), partition.neg(finite))
    partition_root = exact_one(partition, [cell_a, cell_b, cell_c, cell_d])
    if partition_root != 1:
        ok = False
        witness = partition.witness(partition.neg(partition_root))
        details.append(f"partition_counterexample={witness}")
    else:
        details.append(
            f"partition_root=TRUE canonical_nodes={len(partition.nodes)}"
        )

    factor = BDD(("A", "B", "C", "D"))
    a = factor.var("A")
    b = factor.var("B")
    c = factor.var("C")
    d = factor.var("D")
    floor = factor.neg(factor.disj(b, d))
    kill_div = factor.neg(b)
    kill_fd = factor.neg(c if mutation == "wrong_kill_fd" else d)
    rhs = factor.conj(kill_div, kill_fd)
    equivalence = factor.equiv(floor, rhs)
    if equivalence != 1 or floor != rhs:
        ok = False
        witness = factor.witness(factor.neg(equivalence))
        details.append(f"factorization_counterexample={witness}")
    else:
        details.append(
            f"factorization_roots={floor},{rhs} "
            f"support={factor.support(floor)} canonical_nodes={len(factor.nodes)}"
        )

    # Clause (b) says A is empty. Under A=false, narrow kill(DIV)=not B is
    # equivalent to emptiness of the whole tame side, not(A or B).
    whole_side_identification = factor.implies(
        factor.neg(a),
        factor.equiv(kill_div, factor.neg(factor.disj(a, b))),
    )
    if whole_side_identification != 1:
        ok = False
        witness = factor.witness(factor.neg(whole_side_identification))
        details.append(f"whole_side_counterexample={witness}")
    else:
        details.append("whole_side_identification_under_b=TRUE")

    # The repaired exactness attribution must *not* entail A=false.  Exhibit
    # A-only occupancy as a satisfying countermodel to that dependency.
    a_only = factor.all_of([a, factor.neg(b), factor.neg(c), factor.neg(d)])
    independence = factor.conj(equivalence, a_only)
    independence_witness = factor.witness(independence)
    details.append(f"b_independence_witness={independence_witness}")
    if independence_witness is None:
        ok = False
    if mutation == "assert_b_required":
        false_dependency = factor.implies(equivalence, factor.neg(a))
        if false_dependency != 1:
            ok = False
            details.append(
                "asserted_b_dependency_counterexample="
                f"{factor.witness(factor.neg(false_dependency))}"
            )

    return LogicResult(ok, details)


def frozen_bytes(root: Path, pin: str, path: str) -> bytes:
    completed = subprocess.run(
        ["git", "-C", str(root), "show", f"{pin}:{path}"],
        check=True,
        capture_output=True,
        timeout=30,
    )
    return completed.stdout


def check_inputs(root: Path, pin: str) -> tuple[bool, str]:
    try:
        claim = frozen_bytes(root, pin, CLAIM_PATH)
        proof = frozen_bytes(root, pin, PROOF_PATH)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        return False, f"git_show_failure={exc}"
    claim_hash = hashlib.sha256(claim).hexdigest()
    proof_hash = hashlib.sha256(proof).hexdigest()
    ok = claim_hash == CLAIM_SHA256 and proof_hash == PROOF_SHA256
    return (
        ok,
        f"claim_sha256={claim_hash} proof_sha256={proof_hash}",
    )


def hash_seed_stream(count: int, maximum: int, state: int) -> list[int]:
    """Verifier-owned deterministic odd seeds from a SHA-256 counter stream."""
    if count < 1:
        raise ValueError("seed_count must be positive")
    if maximum < 3:
        raise ValueError("seed_max must be at least 3")
    available = (maximum + 1) // 2
    if count > available:
        raise ValueError("seed_count exceeds available odd seeds")
    seeds = [1]
    seen = {1}
    counter = 0
    draw_cap = 100 * count
    while len(seeds) < count and counter < draw_cap:
        material = f"L393-repaired:{state}:{counter}".encode("ascii")
        value = int.from_bytes(hashlib.sha256(material).digest(), "big")
        candidate = 2 * (value % available) + 1
        counter += 1
        if candidate <= maximum and candidate not in seen:
            seen.add(candidate)
            seeds.append(candidate)
    if len(seeds) != count:
        raise RuntimeError(f"seed stream exhausted draw_cap={draw_cap}")
    return seeds


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 input must be positive")
    return (value & -value).bit_length() - 1


@dataclass
class OrbitResult:
    ok: bool
    details: list[str]


def check_orbits(
    seeds: list[int],
    odd_cap: int,
    t_step_cap: int,
    w_max: int,
    max_bits: int,
    mutation: str,
) -> OrbitResult:
    if odd_cap < 1 or t_step_cap < 1 or max_bits < 2 or w_max < 0:
        raise ValueError("orbit caps must be positive and w_max nonnegative")
    failures: list[str] = []
    rows = 0
    transitions = 0
    tame_checks = 0
    dip_checks = 0
    equality_boundaries = 0

    for seed in seeds:
        x = seed
        p = 0
        e = 0
        three_p = 1
        offset = 0
        t_steps = 0
        seen: set[int] = set()

        while rows < len(seeds) * odd_cap and p < odd_cap:
            rows += 1
            if x.bit_length() > max_bits:
                failures.append(
                    f"bit_cap seed={seed},p={p},bits={x.bit_length()}"
                )
                break
            lhs = x << e
            rhs = three_p * seed + offset
            if lhs != rhs:
                failures.append(
                    f"affine_transfer seed={seed},p={p},lhs={lhs},rhs={rhs}"
                )
            if x in seen and x != 1:
                failures.append(f"repeated_nonterminal_odd seed={seed},p={p},x={x}")
                break
            seen.add(x)

            for w in range(w_max + 1):
                tame = three_p <= (1 << (e + w))
                if not tame:
                    continue
                tame_checks += 1
                if three_p == (1 << (e + w)):
                    equality_boundaries += 1
                # x <= 2^W * (x 2^e / 3^p), cross-multiplied.
                if x * three_p > (1 << w) * lhs:
                    failures.append(f"tame_bound seed={seed},p={p},W={w}")
                d = x.bit_length() - 1
                tested_d = d + 1 if mutation == "dip_shift" else d
                dip_checks += 1
                # y_p >= 2^(d-W), with denominators cleared:
                # x_p 2^(e_p+W) >= 2^d 3^p.
                if x * (1 << (e + w)) < (1 << tested_d) * three_p:
                    failures.append(
                        f"dip_core seed={seed},p={p},W={w},d={tested_d}"
                    )

            if x == 1:
                break
            affine = 3 * x + 1
            valuation = v2(affine)
            if t_steps + valuation > t_step_cap:
                break
            old_e = e
            x = affine >> valuation
            e += valuation
            p += 1
            t_steps += valuation
            three_p *= 3
            offset = 3 * offset + (1 << old_e)
            if mutation == "offset_recurrence":
                offset += 1
            transitions += 1

    seed_text = ",".join(str(seed) for seed in seeds).encode("ascii")
    details = [
        f"seeds={len(seeds)}",
        f"seed_sha256={hashlib.sha256(seed_text).hexdigest()}",
        f"odd_rows={rows}",
        f"odd_transitions={transitions}",
        f"affine_transfer_checks={rows}",
        f"tame_bound_checks={tame_checks}",
        f"dip_core_checks={dip_checks}",
        f"tame_equalities={equality_boundaries}",
    ]
    details.extend(f"FAIL:{failure}" for failure in failures[:8])
    if len(failures) > 8:
        details.append(f"FAIL:{len(failures) - 8}_further")
    return OrbitResult(not failures, details)


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--root", type=Path, required=True)
    result.add_argument("--pin", default=PIN)
    result.add_argument("--seed-state", type=int, required=True)
    result.add_argument("--seed-count", type=int, required=True)
    result.add_argument("--seed-max", type=int, required=True)
    result.add_argument("--odd-cap", type=int, required=True)
    result.add_argument("--t-step-cap", type=int, required=True)
    result.add_argument("--w-max", type=int, required=True)
    result.add_argument("--max-bits", type=int, required=True)
    result.add_argument(
        "--mutation",
        choices=(
            "none",
            "partition_overlap",
            "wrong_kill_fd",
            "assert_b_required",
            "offset_recurrence",
            "dip_shift",
        ),
        default="none",
    )
    return result


def emit(ok: bool, name: str, details: list[str] | str) -> None:
    payload = "; ".join(details) if isinstance(details, list) else details
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {payload}")


def main() -> int:
    args = parser().parse_args()
    root = args.root.resolve()
    if not (root / ".git").exists():
        print(f"[FAIL] root: not a Git worktree root: {root}")
        return 2

    inputs_ok, inputs_detail = check_inputs(root, args.pin)
    emit(inputs_ok, "pinned repaired inputs", inputs_detail)

    logic = check_logic(args.mutation)
    emit(logic.ok, "ROBDD partition/factorization", logic.details)

    try:
        seeds = hash_seed_stream(args.seed_count, args.seed_max, args.seed_state)
        orbits = check_orbits(
            seeds,
            args.odd_cap,
            args.t_step_cap,
            args.w_max,
            args.max_bits,
            args.mutation,
        )
    except (RuntimeError, ValueError) as exc:
        print(f"[FAIL] bounded configuration: {exc}")
        return 2
    emit(orbits.ok, "additive affine/orbit inequalities", orbits.details)

    print(
        "[TEETH] logic failing inputs: --mutation partition_overlap; "
        "--mutation wrong_kill_fd; --mutation assert_b_required"
    )
    print(
        "[TEETH] affine/dip failing inputs: --mutation offset_recurrence; "
        "--mutation dip_shift"
    )
    print(
        "[TEETH] provenance failing input: "
        "--pin a4704788ed8a73ab7c6cef0aa2532ca27a86d24e"
    )

    if inputs_ok and logic.ok and orbits.ok:
        print("ALL DISJOINT REPRODUCTION LEGS PASS")
        return 0
    print("DISJOINT REPRODUCTION FOUND A FAILED ASSERTION")
    return 1


if __name__ == "__main__":
    sys.exit(main())
