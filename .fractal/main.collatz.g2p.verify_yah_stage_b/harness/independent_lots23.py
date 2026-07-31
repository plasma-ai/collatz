#!/usr/bin/env python3
"""Independent exact attacks on the quota certificate and bridge scope.

This leg imports no frozen Python.  Unlike the author's whole-integer ``pow``
and bit-shift comparison, it builds both powers by schoolbook multiplication
of bounded base-10^4 limbs.  It also checks the bridge's quota/preload algebra
and mutation-tests the scope statements read directly from the pinned commit.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import subprocess


PIN = "a03277ade1b38b89edc7461f06bce916bc1067aa"
ROUTE = (
    "math/g2_divergence/L568_coset_minimum_reduction/routes/"
    "yah_termination_certificates"
)
LIMB_BASE = 10_000


def multiply_small(limbs: list[int], factor: int) -> list[int]:
    """Multiply a little-endian base-LIMB_BASE integer by a small factor."""
    carry = 0
    out: list[int] = []
    for limb in limbs:
        total = factor * limb + carry
        out.append(total % LIMB_BASE)
        carry = total // LIMB_BASE
    while carry:
        out.append(carry % LIMB_BASE)
        carry //= LIMB_BASE
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def schoolbook_power(base: int, exponent: int) -> list[int]:
    if base < 0 or exponent < 0:
        raise ValueError("nonnegative base and exponent required")
    limbs = [1]
    for _ in range(exponent):
        limbs = multiply_small(limbs, base)
    return limbs


def compare(left: list[int], right: list[int]) -> int:
    if len(left) != len(right):
        return -1 if len(left) < len(right) else 1
    for a, b in zip(reversed(left), reversed(right)):
        if a != b:
            return -1 if a < b else 1
    return 0


def subtract(high: list[int], low: list[int]) -> list[int]:
    if compare(high, low) < 0:
        raise ValueError("negative subtraction")
    out: list[int] = []
    borrow = 0
    for i, a in enumerate(high):
        b = low[i] if i < len(low) else 0
        digit = a - b - borrow
        if digit < 0:
            digit += LIMB_BASE
            borrow = 1
        else:
            borrow = 0
        out.append(digit)
    if borrow:
        raise AssertionError("unresolved borrow")
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def decimal(limbs: list[int]) -> str:
    return str(limbs[-1]) + "".join(f"{x:04d}" for x in reversed(limbs[:-1]))


def git_show(repo: Path, relative: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{PIN}:{ROUTE}/{relative}"],
        text=True,
    )


def scope_predicates(scope: str, formulation: str, route: str) -> dict[str, bool]:
    """Mutation-sensitive checks for the bridge's claimed implication surface."""
    return {
        "one_way_only": "Only this direction is used below." in scope,
        "termination_is_hypothesis": (
            "If `R` terminates on all finite strings" in scope
            and "then no such eventually-all-odd supercritical corner tail exists"
            in scope
        ),
        "macro_step_named_candidate": (
            "schema's candidate macro-step lemma" in scope
            and "Every legal transition" in scope
            and "finite nonempty `R`-rewrite" in scope
        ),
        "tail_hypotheses_named": all(
            token in scope
            for token in (
                "eventually all odd",
                "low-lift",
                "depth-`{1,2}`",
                "supercritical at every sufficiently late endpoint",
            )
        ),
        "m2_import_and_shift_named": (
            "filed M2 bound" in scope
            and "one-letter difference" in scope
            and "uniformly bounded amount" in scope
        ),
        "eprime_only_sufficient_and_tier0": (
            "that parity event is sufficient for the class kill" in scope
            and "subject to that clause's tier-0 standing" in scope
        ),
        "no_full_door_upgrade": (
            "does not establish the full L568 `windowed_minimum_bound`" in scope
            and "It does not assert termination, L568, or L528." in scope
        ),
        "formulation_one_way": (
            "one-way implication" in formulation
            and "only direction a termination certificate needs" in formulation
        ),
        "route_conditional": (
            "candidate bridge (one-way, conditional)" in route
            and "Conditional on" in route
            and "tier-0 M2/E′" in route
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-prefix-depth", type=int, required=True)
    args = parser.parse_args()
    if not 1 <= args.max_prefix_depth <= 22:
        raise SystemExit("max-prefix-depth must lie in [1,22]")

    repo = Path(
        subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    )
    output = args.output.resolve()
    if output == repo or repo not in output.parents:
        raise SystemExit("output must be a strict descendant of the worktree")

    # Lot 2: no whole-number pow, shift, float, logarithm, or frozen code.
    lhs = schoolbook_power(3, 3419)
    rhs = schoolbook_power(2, 5419)
    relation = compare(lhs, rhs)
    if relation != -1:
        raise AssertionError("target strict inequality failed")
    difference = subtract(rhs, lhs)
    if compare(schoolbook_power(3, 3420), rhs) != 1:
        raise AssertionError("exponent-up mutation was not rejected")
    if compare(lhs, schoolbook_power(2, 5418)) != 1:
        raise AssertionError("right-exponent-down mutation was not rejected")

    # Exhaust every finite depth word through the command-line bound.  This
    # attacks the exact quota identity, minimal preload, and one-letter shift.
    words_checked = 0
    prefixes_checked = 0
    preload_mutation_rejected = False
    maximum_shift_delta = 0
    for n in range(1, args.max_prefix_depth + 1):
        for word in itertools.product((1, 2), repeat=n):
            words_checked += 1
            q = 0
            minimum = 0
            k2 = 0
            for i, letter in enumerate(word, start=1):
                k2 += letter == 2
                q += 581 if letter == 2 else -1419
                prefixes_checked += 1
                if q != 2000 * k2 - 1419 * i:
                    raise AssertionError("quota identity failed")
                minimum = min(minimum, q)
            preload = -minimum
            capital = preload
            for letter in word:
                capital += 581 if letter == 2 else -1419
                if capital < 0:
                    raise AssertionError("certified preload underflowed")
            if preload > 0:
                capital = preload - 1
                if any(
                    (capital := capital + (581 if letter == 2 else -1419)) < 0
                    for letter in word
                ):
                    preload_mutation_rejected = True
            # Driving depths d_1..d_n versus post-onset deltas d_2..d_{n+1}
            # can differ in k_2 by at most one, hence in Q by at most 2000.
            for appended in (1, 2):
                shifted = word[1:] + (appended,)
                q_shift = sum(581 if x == 2 else -1419 for x in shifted)
                maximum_shift_delta = max(maximum_shift_delta, abs(q_shift - q))
                if abs(q_shift - q) > 2000:
                    raise AssertionError("one-letter shift is not uniformly bounded")
    if not preload_mutation_rejected or maximum_shift_delta != 2000:
        raise AssertionError("quota mutation/shift teeth did not fire")

    # Lot 3: read statement bytes from the pin and reject direction/scope edits.
    scope = git_show(repo, "evidence/stage_b/DOOR_BRIDGE_SCOPE.md")
    formulation = git_show(repo, "evidence/stage_b/DOOR_BRIDGE_FORMULATION.md")
    route = git_show(repo, "_index.md")
    predicates = scope_predicates(scope, formulation, route)
    if not all(predicates.values()):
        raise AssertionError(f"pinned scope predicate failed: {predicates}")
    mutations = {
        "erase_one_way": scope.replace(
            "Only this direction is used below.", "Both directions are used below."
        ),
        "invert_eprime": scope.replace(
            "that parity event is sufficient for the class kill",
            "that parity event is necessary for the class kill",
        ),
        "erase_tier0_rider": scope.replace(
            ", subject to that clause's tier-0 standing", ""
        ),
        "upgrade_to_full_door": scope.replace(
            "does not establish the full L568 `windowed_minimum_bound`",
            "establishes the full L568 `windowed_minimum_bound`",
        ),
    }
    mutation_rejections: dict[str, list[str]] = {}
    for name, changed_scope in mutations.items():
        changed = scope_predicates(changed_scope, formulation, route)
        failed = sorted(key for key, value in changed.items() if not value)
        if not failed:
            raise AssertionError(f"scope mutation was not rejected: {name}")
        mutation_rejections[name] = failed

    record = {
        "pin": PIN,
        "arithmetic_model": (
            "base-10^4 bounded limbs; schoolbook repeated multiply; exact integer "
            "comparisons only; no float/log/pow/whole-integer bit shift"
        ),
        "quota_certificate": {
            "comparison": "3^3419 < 2^5419",
            "relation": relation,
            "lhs_decimal_digits": len(decimal(lhs)),
            "rhs_decimal_digits": len(decimal(rhs)),
            "positive_difference": decimal(difference),
            "difference_sha256": hashlib.sha256(decimal(difference).encode()).hexdigest(),
            "mutation_3_exponent_up_rejected": True,
            "mutation_2_exponent_down_rejected": True,
            "equivalence_derivation": [
                "mu in (1,2), so mu-1 is positive",
                "2000(2-mu)>1419(mu-1) iff 5419>3419mu",
                "for mu=log_2(3), 3419mu<5419 iff 3^3419<2^5419",
            ],
        },
        "quota_prefix_attack": {
            "max_depth": args.max_prefix_depth,
            "words_checked": words_checked,
            "prefixes_checked": prefixes_checked,
            "identity": "581*k2-1419*(n-k2)=2000*k2-1419*n",
            "preload_mutation_rejected": preload_mutation_rejected,
            "maximum_one_letter_shift_delta": maximum_shift_delta,
        },
        "bridge_scope_attack": {
            "source_sha256": {
                "DOOR_BRIDGE_SCOPE.md": hashlib.sha256(scope.encode()).hexdigest(),
                "DOOR_BRIDGE_FORMULATION.md": hashlib.sha256(formulation.encode()).hexdigest(),
                "_index.md": hashlib.sha256(route.encode()).hexdigest(),
            },
            "predicates": predicates,
            "mutation_rejections": mutation_rejections,
        },
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(record, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
