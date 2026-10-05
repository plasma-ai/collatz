#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Exhibit L573's frozen proof/evidence method mismatch.

This is a claim-surface attack, not a mathematical counterexample.  The proof
says the author's evidence certifies primitivity with an exhaustive log orbit.
The committed evidence instead uses prime-cofactor exponent tests for
primitivity and BSGS for each exceptional target.  Both methods establish the
needed mathematical facts; only the frozen reproducibility description is
false.
"""

from __future__ import annotations

import argparse
import ast
import io
from pathlib import Path, PurePosixPath
import subprocess
import tarfile
import tempfile


# Not rerun; the text of that date is not retained.
COMMIT = "2026-07-30T03:05:19Z"
ROOT = "math/g0_cycles/L573_m92_sparse_comb_conductor_sieve"
FALSE_PHRASE = (
    "the evidence certifies primitivity by the exhaustive log\n"
    "table: the orbit closes at k = p - 1 having hit p - 1 distinct\n"
    "classes"
)
CORRECTED_PHRASE = (
    "the evidence certifies primitivity by prime-cofactor exponent\n"
    "checks and computes exceptional targets by BSGS"
)


def extract(repo_root: Path, destination: Path) -> None:
    data = subprocess.run(
        ["git", "-C", str(repo_root), "archive", COMMIT, ROOT],
        check=True,
        stdout=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=60,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError(f"unsafe archive member {member.name}")
        archive.extractall(destination, filter="data")


def loop_signatures(source: str) -> list[str]:
    tree = ast.parse(source)
    signatures: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.AsyncFor)):
            signatures.append("for " + ast.unparse(node.iter))
        elif isinstance(node, ast.While):
            signatures.append("while " + ast.unparse(node.test))
    return signatures


def mismatch(proof: str, source: str) -> tuple[bool, list[str]]:
    loops = loop_signatures(source)
    facts = [
        FALSE_PHRASE in proof,
        "primitive_checks = [" in source,
        "pow(z, ORDER // q, p) != 1" in source,
        "log_context = bsgs_setup(z, p, ORDER)" in source,
        "exponent = bsgs_solve(target, z, p, ORDER, log_context)" in source,
        "One BSGS table serves all 337,650 targets." in source,
        all("range(ORDER)" not in loop for loop in loops),
        all("value != 1" not in loop for loop in loops),
        "from array import array" not in source,
    ]
    return all(facts), loops


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="l573-surface-attack-") as tmp:
        frozen = Path(tmp)
        extract(args.repo_root.resolve(), frozen)
        claim = frozen / ROOT
        proof = (claim / "_proof.md").read_text()
        source = (claim / "evidence" / "main.py").read_text()

    if args.controls:
        proof = proof.replace(FALSE_PHRASE, CORRECTED_PHRASE)
        applies, loops = mismatch(proof, source)
        if applies:
            print("CONTROL FAILURE: corrected proof still triggers attack")
            return 1
        print("CONTROL FLIPPED: accurate method sentence removes the mismatch")
        print(f"author_loop_signatures={loops}")
        return 0

    applies, loops = mismatch(proof, source)
    if not applies:
        print("ATTACK FAILURE: frozen mismatch was not exhibited")
        print(f"author_for_iterators={loops}")
        return 1
    print("REFUTATION EXHIBITED: frozen reproducibility sentence is false")
    print(
        "proof_claim=exhaustive log orbit with p-1 distinct classes; "
        "author_code=prime-cofactor exponent tests plus per-target BSGS"
    )
    print(f"author_loop_signatures={loops}")
    print(
        "scope=method description only; the primitive-root fact and all "
        "337,650 classes independently survived"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
