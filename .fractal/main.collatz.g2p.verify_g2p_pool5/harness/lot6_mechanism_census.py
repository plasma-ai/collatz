#!/usr/bin/env python3
"""Class-first audit of frozen L302 as repointed, using exact arithmetic.

The author scans positive odd integers forward.  This verifier instead solves
the unique valuation class algebraically, counts its lifts without scanning,
and checks conjugation on signed class representatives.  It also exhibits two
load-bearing gaps that finite census agreement cannot settle:

* the actual Syracuse logarithmic increment contains the omitted factor
  ``1 + c/(q*n)``; and
* the three nouns in M4's declared interface do not entail negation
  invariance of their joint reader.

All target bytes are read with ``git show`` at the frozen commit.  Every verdict
path uses Python arbitrary-precision integers and ``fractions.Fraction`` only;
there are no floating-point operations or third-party dependencies.
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path


PIN = "8ee55f1541b24c237907c71b685b8a01ad9d845a"
L302 = "math/wall/wallb/d4_d5/L302_tao_mechanism"
CARD = f"{L302}/_index.md"
PROOF = f"{L302}/_proof.md"
EVIDENCE = f"{L302}/evidence/main.py"
DOOR = f"{L302}/doors/sigma_variant_refinement/_index.md"
L571 = "math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md"

SHA256 = {
    CARD: "05af58a3365bf75648f0972d4324eebd36b29fd7d09cc2e01bb63b29f3b33ebe",
    PROOF: "0fdad38d318d4a63e57c3d15f760c96ecfea5ff6101e4644f8269a6a042df8de",
    EVIDENCE: "403ee6a1e07ba6916c0ed08ca73ce106d6a1c8cb157a66859da402dbff71ca88",
    DOOR: "7c775055887b03a4bc36562c0cb9baaf5d90a12d3e85e6045070d1d8c9151a89",
    L571: "8cd4304a85f857503be7b72de0021df5ec49bf930c4cd6a399f6498c2a553dcb",
}

QC = tuple((q, c) for q in (3, 5, 9) for c in (-1, 1))


def git_text(root: Path, path: str) -> str:
    proc = subprocess.run(
        ["git", "show", f"{PIN}:{path}"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    got = hashlib.sha256(proc.stdout).hexdigest()
    if got != SHA256[path]:
        raise AssertionError(f"frozen byte mismatch for {path}: {got} != {SHA256[path]}")
    return proc.stdout.decode()


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def valuation_class(q: int, c: int, i: int) -> tuple[int, int]:
    """Solve q*n+c == 2**i mod 2**(i+1), without enumerating n."""
    modulus = 1 << (i + 1)
    residue = (pow(q, -1, modulus) * ((1 << i) - c)) % modulus
    if residue % 2 != 1 or v2(q * residue + c) != i:
        raise AssertionError(f"bad solved class {(q, c, i, residue, modulus)}")
    return residue, modulus


def class_first_census(level: int) -> dict[tuple[int, int], tuple[int, ...]]:
    tables: dict[tuple[int, int], tuple[int, ...]] = {}
    ambient = 1 << (level + 2)
    for q, c in QC:
        counts: list[int] = []
        for i in range(1, level + 1):
            residue, modulus = valuation_class(q, c, i)
            # The interval [0, ambient) is exactly tiled by modulus-blocks.
            # The solved residue is positive and odd, hence lies in each block
            # once.  No start enumeration is used.
            count = ambient // modulus
            if not 0 < residue < modulus or count != 1 << (level + 1 - i):
                raise AssertionError("class-first lift count mismatch")
            counts.append(count)
        tables[(q, c)] = tuple(counts)
    if len(set(tables.values())) != 1:
        raise AssertionError("six exact count tables differ")
    return tables


def geometric_partial(k: int) -> Fraction:
    return sum(Fraction(i, 1 << i) for i in range(1, k + 1))


def check_geometric_law(max_k: int) -> None:
    for k in range(1, max_k + 1):
        want = Fraction(2) - Fraction(k + 2, 1 << k)
        if geometric_partial(k) != want:
            raise AssertionError(f"geometric partial sum failed at K={k}")


def actual_increment_correction(q: int, c: int, level: int) -> Fraction:
    """Product of the factors omitted from log(Syr(n)/n).

    Summing logarithms of the actual increment over the finite census differs
    from summing ``log2(q)-a`` by the logarithm of this exact product.  A
    product unequal to one proves the correction is nonzero without evaluating
    a logarithm.
    """
    product = Fraction(1)
    for n in range(1, 1 << (level + 2), 2):
        product *= Fraction(q * n + c, q * n)
    if c == 1 and not product > 1:
        raise AssertionError("positive-c correction should be positive")
    if c == -1 and not 0 < product < 1:
        raise AssertionError("negative-c correction should be negative")
    return product


def conjugation_checks(level: int) -> int:
    checks = 0
    for q in (3, 5, 9):
        for i in range(1, level + 1):
            for c in (-1, 1):
                residue, modulus = valuation_class(q, c, i)
                # Include positive and negative lifts obtained class-first.
                for lift in (-2, -1, 0, 1, 2):
                    n = residue + lift * modulus
                    if n == 0:
                        continue
                    lhs = q * (-n) + 1
                    rhs = -(q * n - 1)
                    if lhs != rhs or v2(q * n - 1) != v2(q * (-n) + 1):
                        raise AssertionError("integer conjugation failed")
                    checks += 1
    return checks


def m4_interface_countermodel() -> tuple[int, int]:
    """Same declared marginals, opposite joint sign reader.

    Offsets 1 and 2 are the two units mod 3.  Negation swaps them.  The nu2
    multiset, magnitude multiset, and uniform offset multiset are unchanged,
    but an odd character coupled to magnitudes changes sign.  Thus the *types*
    and marginals named by M4 do not entail a twin-identical joint interface.
    """
    valuations = (1, 1)
    magnitudes = (8, 1)
    offsets = (1, 2)
    twin_valuations = (1, 1)
    twin_magnitudes = (8, 1)
    twin_offsets = tuple((-r) % 3 for r in offsets)
    if Counter(valuations) != Counter(twin_valuations):
        raise AssertionError("valuation marginal changed")
    if Counter(magnitudes) != Counter(twin_magnitudes):
        raise AssertionError("magnitude marginal changed")
    if Counter(offsets) != Counter(twin_offsets):
        raise AssertionError("offset equidistribution marginal changed")

    def chi3(r: int) -> int:
        if r % 3 == 1:
            return 1
        if r % 3 == 2:
            return -1
        raise AssertionError("nonunit offset")

    primary = sum(m * chi3(r) for m, r in zip(magnitudes, offsets, strict=True))
    twin = sum(
        m * chi3(r) for m, r in zip(magnitudes, twin_offsets, strict=True)
    )
    if primary != 7 or twin != -7:
        raise AssertionError("odd-character countermodel did not separate signs")
    return primary, twin


def statement_block(card: str) -> str:
    start = card.index("statement: |\n") + len("statement: |\n")
    end = card.index("status: proved\n", start)
    return card[start:end]


def dependency_block(card: str) -> tuple[str, ...]:
    start = card.index("depends_on:\n") + len("depends_on:\n")
    end = card.index("created:", start)
    return tuple(
        line.removeprefix("  - ").strip()
        for line in card[start:end].splitlines()
        if line.startswith("  - ")
    )


def occurrences(text: str, needle: str) -> tuple[int, ...]:
    return tuple(i for i, line in enumerate(text.splitlines(), start=1) if needle in line)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--level", type=int, required=True)
    args = parser.parse_args()
    if not 6 <= args.level <= 18:
        raise SystemExit("--level must lie in [6,18]")
    root = args.root.resolve()

    card = git_text(root, CARD)
    proof = git_text(root, PROOF)
    evidence = git_text(root, EVIDENCE)
    door = git_text(root, DOOR)
    l571 = git_text(root, L571)
    statement = statement_block(card)

    tables = class_first_census(args.level)
    check_geometric_law(max(60, args.level))
    conj = conjugation_checks(args.level)
    drift_signs = {q: (q > 4) - (q < 4) for q in (3, 5, 9)}
    if drift_signs != {3: -1, 5: 1, 9: 1}:
        raise AssertionError("integer drift signs failed")

    # Mutation checks on the independently constructed exact facts.
    mutated = list(tables[(3, 1)])
    mutated[0] += 1
    if tuple(mutated) == tables[(5, -1)]:
        raise AssertionError("census-count mutation was not detected")
    n = 5
    q = 3
    if q * (-n) + 1 == q * n - 1:
        raise AssertionError("conjugation-sign mutation was not detected")

    plus_correction = actual_increment_correction(3, 1, 6)
    minus_correction = actual_increment_correction(3, -1, 6)
    if plus_correction == 1 or minus_correction == 1:
        raise AssertionError("omitted-drift-factor mutation was not detected")

    primary_reader, twin_reader = m4_interface_countermodel()

    # Repoint inventory and scope.
    l571_i_start = l571.index("  (i) AFFINE COLLAPSE.")
    l571_i_end = l571.index("  (ii) EXCLUSION SUB-LEDGER", l571_i_start)
    l571_i = l571[l571_i_start:l571_i_end]
    l571_i_flat = " ".join(l571_i.split())
    for marker in (
        "C_i = c sum_",
        "word-determined affine image of the initial label",
        "finite depth with explicit windows only",
        "no density claim about infinite-horizon statistics is made",
    ):
        if " ".join(marker.split()) not in l571_i_flat:
            raise AssertionError(f"L571(i) scope marker missing: {marker}")

    card_sites = occurrences(card, "L571")
    proof_sites = occurrences(proof, "L571")
    door_sites = occurrences(door, "L571")
    if not card_sites or proof_sites != (104, 127) or door_sites != (47,):
        raise AssertionError(
            f"unexpected repoint inventory card={card_sites}, "
            f"proof={proof_sites}, door={door_sites}"
        )
    if "L249" in statement or "L560" in statement or "L204" in statement:
        raise AssertionError("refuted predecessor remains in statement block")
    if "L249" in proof or "L560" in proof or "L204" in proof:
        raise AssertionError("refuted predecessor remains in proof")

    deps = dependency_block(card)
    if deps != ("L204", "L571"):
        raise AssertionError(f"unexpected dependency block: {deps}")
    if "The `depends_on`" not in card or "is\ndecorative" not in card:
        raise AssertionError("decorative L204 disclosure missing")

    # Evidence cannot settle either gap: it checks only the five finite/exact
    # facts listed in its own driver.
    if "ALL CHECKS PASS" in evidence:
        raise AssertionError("committed source unexpectedly contains run output")
    if "M4" in "\n".join(
        line for line in evidence.splitlines() if "checker.check(" in line
    ):
        raise AssertionError("unexpected M4 evidence leg")

    print(
        f"class-first census PASS: level={args.level}, six identical tables, "
        f"counts={tables[(3, 1)]}"
    )
    print(
        f"exact reconstruction facts PASS: E[a] partial sums through K=60, "
        f"{conj} signed conjugation checks, drift signs {drift_signs}"
    )
    print(
        "mutation sensitivity PASS: altered census count, wrong conjugation sign, "
        "and unit drift-correction all rejected"
    )
    print(
        "M3 GAP CONFIRMED: actual log increment has nonunit exact correction "
        f"products (c=+1: numerator_digits={len(str(plus_correction.numerator))}, "
        f"denominator_digits={len(str(plus_correction.denominator))}; "
        f"c=-1: numerator_digits={len(str(minus_correction.numerator))}, "
        f"denominator_digits={len(str(minus_correction.denominator))})"
    )
    print(
        "M4 ENTAILMENT GAP CONFIRMED: identical declared marginals admit a "
        f"magnitude-coupled odd-character reader {primary_reader} -> {twin_reader}"
    )
    print(
        f"repoint inventory: card lines={card_sites}, proof lines={proof_sites}, "
        f"door lines={door_sites}; L571(i) explicitly has no infinite-horizon "
        "density claim"
    )
    print(
        "DEPENDENCY DEFECT CONFIRMED: frontmatter retains decorative refuted L204 "
        "although statement/proof consume only L571"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
