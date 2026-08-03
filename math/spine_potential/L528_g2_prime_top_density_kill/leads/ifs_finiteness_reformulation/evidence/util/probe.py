#!/usr/bin/env python3
"""Exact feasibility/construction probe for the IFS covering certificate.

This is tier-0 lead evidence, not a proof of L528.  It answers a finite
question only: can the 2-adic IFS cylinders certify that the attractor

    Phi_0(z) = (8z-4)/9,   Phi_1(z) = (16z-8)/27

has no integer in a caller-bounded interval, with fewer than a caller-bounded
number of prefix-congruence leaves?

Two passes are deliberately separated.  PRICE traverses the exact cylinder
tree and counts the would-be leaves without emitting a certificate.  Only if
PRICE terminates below --leaf-ceiling does CONSTRUCT rerun the tree and emit a
gzip JSON-lines certificate.  VERIFY then checks that certificate through an
independent closed-form composition, and checks its prefix intervals tile the
entire binary code space exactly.

Arithmetic is Python integer arithmetic only.  The wall-clock and node bounds
are enforced by arguments, so a bounded run cannot silently turn into an
unbounded search.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


BRANCH_DEPTHS = (2, 3)


@dataclass(frozen=True, slots=True)
class Node:
    """A prefix cylinder and its canonical tail anchor.

    For a word of length j the state means

        z_0 = r (mod M),  M = 2^P,
        z_j = a + k*3^D when z_0 = r + k*M.

    `bits` is the epsilon word in ordinary binary order.
    """

    r: int
    a: int
    P: int
    D: int
    bits: int
    depth: int


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def interval_count(r: int, modulus: int, lower: int, upper: int) -> int:
    """Number of integers x in [lower, upper] with x == r (mod modulus)."""

    first_k = max(0, ceil_div(lower - r, modulus))
    last_k = (upper - r) // modulus
    return max(0, last_k - first_k + 1)


def child(parent: Node, epsilon: int, pow3: list[int]) -> Node:
    """Append one IFS branch using a direct congruence lift.

    The branch with d=2+epsilon has image residue

        z_j == -2^d / 3^d  (mod 2^(d+1)).

    Since z_j=a+k*3^D and 3^D is odd, there is one lift k modulo
    2^(d+1).  This computes it without a large modular inverse.
    """

    d = 2 + epsilon
    lift_modulus = 1 << (d + 1)
    q = pow3[parent.D]
    branch_residue = (
        -(1 << d) * pow(pow(3, d, lift_modulus), -1, lift_modulus)
    ) % lift_modulus
    k = ((branch_residue - parent.a) * pow(q, -1, lift_modulus)) % lift_modulus
    r = parent.r + (k << parent.P)
    before_hop = parent.a + k * q
    numerator = pow3[d] * before_hop + (1 << d)
    assert numerator % lift_modulus == 0
    a = numerator // lift_modulus
    P = parent.P + d + 1
    D = parent.D + d
    assert 0 <= r < (1 << P)
    # The forward image is 1/2 modulo 3; hence every nonempty prefix tail
    # is a 3-adic unit.  This is the advertised "second rigidity" and shows
    # already at construction time that it accepts every cylinder.
    assert a % 3 == 2
    return Node(r, a, P, D, (parent.bits << 1) | epsilon, parent.depth + 1)


def price(
    lower: int,
    upper: int,
    max_depth: int,
    node_ceiling: int,
    deadline: float,
    pow3: list[int],
) -> tuple[dict, list[dict]]:
    """Count the exact prefix certificate, without retaining its leaves."""

    active = [Node(0, 0, 0, 0, 0, 0)]
    dead_total = 0
    expanded_total = 0
    rows: list[dict] = []
    termination = "max-depth"

    for depth in range(1, max_depth + 1):
        if time.monotonic() >= deadline:
            termination = "timeout"
            break
        if expanded_total + len(active) > node_ceiling:
            termination = "node-ceiling"
            break

        expanded_total += len(active)
        next_active: list[Node] = []
        dead_new = 0
        occupant_pairs = 0
        min_P = 10**9
        max_P = -1
        for parent in active:
            for epsilon in (0, 1):
                c = child(parent, epsilon, pow3)
                min_P = min(min_P, c.P)
                max_P = max(max_P, c.P)
                count = interval_count(c.r, 1 << c.P, lower, upper)
                if count:
                    next_active.append(c)
                    occupant_pairs += count
                else:
                    dead_new += 1

        dead_total += dead_new
        rows.append(
            {
                "depth": depth,
                "parents_expanded": len(active),
                "children": 2 * len(active),
                "dead_new": dead_new,
                "dead_total": dead_total,
                "active": len(next_active),
                "integer_occupants_across_disjoint_cylinders": occupant_pairs,
                "min_P": min_P,
                "max_P": max_P,
            }
        )
        active = next_active
        if not active:
            termination = "complete"
            break

    result = {
        "termination": termination,
        "lower": lower,
        "upper": upper,
        "max_depth_bound": max_depth,
        "node_ceiling": node_ceiling,
        "expanded_total": expanded_total,
        "certificate_leaves_if_complete": dead_total if not active else None,
        "unresolved_prefixes": len(active),
        "last_completed_depth": rows[-1]["depth"] if rows else 0,
    }
    return result, rows


def dfs_leaves(
    lower: int,
    upper: int,
    max_depth: int,
    node_ceiling: int,
    deadline: float,
    pow3: list[int],
) -> Iterable[Node]:
    """Yield dead leaves in lexicographic prefix order."""

    expanded = 0

    def visit(parent: Node) -> Iterable[Node]:
        nonlocal expanded
        if time.monotonic() >= deadline:
            raise TimeoutError("construction deadline reached")
        if parent.depth >= max_depth:
            raise RuntimeError("live prefix reached max depth during construction")
        expanded += 1
        if expanded > node_ceiling:
            raise RuntimeError("construction node ceiling reached")

        # Depth-first 0-subtree then 1-subtree is lexicographic prefix order.
        for epsilon in (0, 1):
            c = child(parent, epsilon, pow3)
            if interval_count(c.r, 1 << c.P, lower, upper) == 0:
                yield c
            else:
                yield from visit(c)

    yield from visit(Node(0, 0, 0, 0, 0, 0))


def closed_form(bits: int, depth: int) -> tuple[int, int, int, int]:
    """Independently compose the affine maps for one word.

    Returns (residue r, tail a at canonical r, P, D), using

        z_0 = (2^P z_depth - C) / 3^D.

    This does not call `child` and is the certificate verifier's arithmetic
    cross-check.
    """

    C = 0
    P = 0
    D = 0
    for shift in range(depth - 1, -1, -1):
        epsilon = (bits >> shift) & 1
        d = 2 + epsilon
        C = C * (3**d) + (1 << (P + d))
        P += d + 1
        D += d
    modulus = 1 << P
    denom = 3**D
    r = (-C * pow(denom, -1, modulus)) % modulus
    numerator = denom * r + C
    assert numerator % modulus == 0
    a = numerator // modulus
    return r, a, P, D


def construct_and_verify(
    outdir: Path,
    expected_leaves: int,
    lower: int,
    upper: int,
    max_depth: int,
    node_ceiling: int,
    deadline: float,
    pow3: list[int],
) -> dict:
    cert_path = outdir / "certificate.jsonl.gz"
    digest = hashlib.sha256()
    leaves = 0
    observed_max_depth = 0

    with gzip.open(cert_path, "wt", encoding="utf-8", newline="\n") as fh:
        for leaf in dfs_leaves(
            lower, upper, max_depth, node_ceiling, deadline, pow3
        ):
            row = {
                "bits": leaf.bits,
                "depth": leaf.depth,
                "P": leaf.P,
                "D": leaf.D,
                "residue": leaf.r,
                "tail_at_residue": leaf.a,
            }
            line = json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n"
            fh.write(line)
            digest.update(line.encode("utf-8"))
            leaves += 1
            observed_max_depth = max(observed_max_depth, leaf.depth)

    if leaves != expected_leaves:
        raise AssertionError((leaves, expected_leaves))

    # Verification pass: independent affine composition + exact tiling of the
    # depth-H code intervals.  DFS output is lexicographic, so adjacency is a
    # streaming check and does not trust a set-size count alone.
    cursor = 0
    verify_digest = hashlib.sha256()
    verified = 0
    last_key = None
    with gzip.open(cert_path, "rt", encoding="utf-8") as fh:
        for line in fh:
            if time.monotonic() >= deadline:
                raise TimeoutError("verification deadline reached")
            verify_digest.update(line.encode("utf-8"))
            row = json.loads(line)
            bits = int(row["bits"])
            depth = int(row["depth"])
            key = (bits << (observed_max_depth - depth), depth)
            if last_key is not None and key[0] < last_key[0]:
                raise AssertionError("certificate is not lexicographically ordered")
            last_key = key

            r2, a2, P2, D2 = closed_form(bits, depth)
            assert (r2, a2, P2, D2) == (
                int(row["residue"]),
                int(row["tail_at_residue"]),
                int(row["P"]),
                int(row["D"]),
            )
            assert interval_count(r2, 1 << P2, lower, upper) == 0
            assert a2 % 3 == 2

            start = bits << (observed_max_depth - depth)
            end = (bits + 1) << (observed_max_depth - depth)
            assert start == cursor, (verified, start, cursor)
            assert end > start
            cursor = end
            verified += 1

    assert cursor == 1 << observed_max_depth
    assert verified == expected_leaves
    assert verify_digest.hexdigest() == digest.hexdigest()
    return {
        "certificate": cert_path.name,
        "sha256_uncompressed_jsonl": digest.hexdigest(),
        "leaves": leaves,
        "max_leaf_depth": observed_max_depth,
        "prefix_cover_units_at_max_depth": cursor,
        "prefix_cover_target_units": 1 << observed_max_depth,
        "closed_form_rows_verified": verified,
        "all_leaf_congruences_lattice_disjoint_in_range": True,
        "three_adic_tail_unit_identity_checked_on_all_leaves": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--outdir", type=Path, required=True)
    parser.add_argument("--lower", type=int, required=True)
    parser.add_argument("--upper", type=int, required=True)
    parser.add_argument("--start-depth", type=int, default=12)
    parser.add_argument("--max-depth", type=int, required=True)
    parser.add_argument("--leaf-ceiling", type=int, required=True)
    parser.add_argument("--node-ceiling", type=int, required=True)
    parser.add_argument("--timeout-seconds", type=int, required=True)
    args = parser.parse_args()

    if not (1 <= args.lower <= args.upper):
        parser.error("require 1 <= lower <= upper")
    if not (0 <= args.start_depth <= args.max_depth):
        parser.error("require 0 <= start-depth <= max-depth")
    if min(args.leaf_ceiling, args.node_ceiling, args.timeout_seconds) <= 0:
        parser.error("ceilings and timeout must be positive")

    args.outdir.mkdir(parents=True, exist_ok=True)
    began = time.monotonic()
    deadline = began + args.timeout_seconds
    # D <= 3*max_depth in every state; a little padding keeps indexing simple.
    pow3 = [3**i for i in range(3 * args.max_depth + 4)]

    pricing, depth_rows = price(
        args.lower,
        args.upper,
        args.max_depth,
        args.node_ceiling,
        deadline,
        pow3,
    )
    pricing["start_depth_requested"] = args.start_depth
    pricing["leaf_ceiling"] = args.leaf_ceiling
    pricing["elapsed_seconds"] = time.monotonic() - began
    price_doc = {"pricing": pricing, "depth_rows": depth_rows}
    (args.outdir / "price.json").write_text(
        json.dumps(price_doc, indent=2, sort_keys=True) + "\n"
    )

    print("PRICE")
    for row in depth_rows:
        if row["depth"] >= args.start_depth or row["depth"] in (1, 4, 8):
            print(
                "  depth={depth:2d} active={active:8d} dead_new={dead_new:8d} "
                "dead_total={dead_total:8d} occupants={integer_occupants_across_disjoint_cylinders:12d} "
                "P=[{min_P},{max_P}]".format(**row)
            )
    print(json.dumps(pricing, sort_keys=True))

    leaves = pricing["certificate_leaves_if_complete"]
    if pricing["termination"] != "complete":
        verdict = "INCOMPLETE_BOUND_HIT"
        construction = None
        exit_code = 2
    elif leaves is None or leaves >= args.leaf_ceiling:
        verdict = "PRICED_INFEASIBLE_AT_REGISTERED_CEILING"
        construction = None
        exit_code = 0
    else:
        verdict = "PRICED_FEASIBLE_CONSTRUCTED_AND_VERIFIED"
        construction = construct_and_verify(
            args.outdir,
            leaves,
            args.lower,
            args.upper,
            args.max_depth,
            args.node_ceiling,
            deadline,
            pow3,
        )
        exit_code = 0

    result = {
        "verdict": verdict,
        "pricing": pricing,
        "construction": construction,
        "elapsed_seconds_total": time.monotonic() - began,
        "scope": "finite interval only; tier-0 lead evidence; no L528 conclusion",
        "rigidity_audit": {
            "two_adic": "the prefix lift defines the cylinder and does not prune it",
            "three_adic": (
                "every nonempty-prefix tail anchor is 2 mod 3, so "
                "v3(z_next-1/2)=d automatically; it does not prune cylinders"
            ),
        },
    }
    (args.outdir / "run.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print("RESULT", json.dumps(result, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
