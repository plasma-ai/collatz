#!/usr/bin/env python3
"""Audit L573's repaired proof-method sentence against the evidence AST."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path
import re


# the claim folder, read from the tree below --repo-root
CLAIM = Path("collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve")


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def prime_divisors(n: int) -> tuple[int, ...]:
    divisors: list[int] = []
    candidate = 2
    while candidate * candidate <= n:
        if n % candidate == 0:
            divisors.append(candidate)
            while n % candidate == 0:
                n //= candidate
        candidate += 1 if candidate == 2 else 2
    if n > 1:
        divisors.append(n)
    return tuple(divisors)


def assignment(tree: ast.AST, name: str) -> ast.AST:
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if isinstance(target, ast.Name) and target.id == name:
            return node.value
    raise RuntimeError(f"assignment {name!r} not found")


def method_matches(proof: str, source: str) -> tuple[bool, str]:
    tree = ast.parse(source)
    factors_node = assignment(tree, "ORDER_FACTORS")
    factors = ast.literal_eval(factors_node)
    order_node = assignment(tree, "ORDER")
    order_expression = ast.unparse(order_node)
    primitive_node = assignment(tree, "primitive_checks")
    primitive_expression = normalize(ast.unparse(primitive_node))
    expected_expression = normalize(
        "[pow(z, ORDER, p) == 1, "
        "*(pow(z, ORDER // q, p) != 1 for q in ORDER_FACTORS)]"
    )
    proof_text = normalize(proof)
    wording = all(
        phrase in proof_text
        for phrase in (
            "prime-cofactor exponent tests:",
            "z^{p-1} == 1",
            "z^{(p-1)/q} != 1 for each prime q | p - 1",
            "the `primitive_checks` list of evidence/main.py",
        )
    )
    semantic = (
        order_expression == "DELTA_PRIME - 1"
        and tuple(factors) == prime_divisors(17_218_217 - 1)
        and primitive_expression == expected_expression
    )
    detail = (
        f"ORDER_FACTORS={tuple(factors)}; "
        f"primitive_checks={primitive_expression}"
    )
    return wording and semantic, detail


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    claim = args.repo_root.resolve() / CLAIM
    proof = (claim / "_proof.md").read_text()
    source = (claim / "evidence" / "main.py").read_text()
    matches, detail = method_matches(proof, source)
    if not matches:
        print("REFUTATION EXHIBITED: repaired method sentence mismatches code")
        print(detail)
        return 1
    print("PASS  repaired proof-method sentence matches the evidence AST")
    print(detail)
    if args.controls:
        stale = proof.replace(
            "the evidence certifies primitivity by prime-cofactor\n"
            "exponent tests: z^{p-1} == 1 and z^{(p-1)/q} != 1 for each prime\n"
            "q | p - 1, the `primitive_checks` list of evidence/main.py",
            "the evidence certifies primitivity by the exhaustive log\n"
            "table: the orbit closes at k = p - 1 after p - 1 classes",
        )
        stale_matches, _ = method_matches(stale, source)
        if stale_matches:
            print("CONTROL FAILURE: stale exhaustive-log wording was accepted")
            return 1
        print("CONTROL FLIPPED  stale exhaustive-log wording is rejected")
        print("ALL PLANTED CONTROLS FLIPPED")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (SyntaxError, RuntimeError, ValueError) as error:
        print(f"SURFACE ATTACK FAILURE: {error}")
        raise SystemExit(1)
