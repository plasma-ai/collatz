#!/usr/bin/env python3
"""Attack L571's load-bearing passage from AP survival to L167 closure.

The script uses exact polynomials in the formal symbol L=log_2(3) to check the
two Farkas cancellations.  It also constructs, by CRT search, the positive
CLIMB and DESC slices on which an arbitrary finite odd-residue table has zero
increment.  No numerical approximation of L is used.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
PROOF = "math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md"
PROOF_BLOB = "208ab911850780f99cc92dbf3fa0651c04e8ddd6"

# A polynomial is a tuple of integer coefficients in ascending powers of L.
Poly = tuple[int, ...]


def add(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        out[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def mul(a: Poly, b: Poly) -> Poly:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def scale_row(
    total: dict[str, Poly], row: dict[str, Poly], weight: Poly
) -> None:
    for name, coefficient in row.items():
        total[name] = add(total.get(name, (0,)), mul(weight, coefficient))


def bind_frozen_artifact(root: Path) -> None:
    got = subprocess.run(
        ["git", "rev-parse", f"{PIN}:{PROOF}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if got != PROOF_BLOB:
        raise AssertionError(f"frozen blob mismatch: got {got}, want {PROOF_BLOB}")
    print(f"frozen input: {PIN}:{PROOF} -> {got}")


def standard_certificate(k: int) -> dict[str, Poly]:
    """Return the exactly weighted sum of C1--C4 for K>=2."""
    rows = (
        {"alpha": (-k, k), "beta1": (-k,), "rhs": (-1,)},
        {"alpha": (-k,), "beta0": (-k,), "rhs": (-1,)},
        {"beta1": (1,), "rhs": (0,)},
        {"beta0": (1,), "rhs": (0,)},
    )
    weights = ((1,), (-1, 1), (k,), (-k, k))
    total: dict[str, Poly] = {}
    for row, weight in zip(rows, weights, strict=True):
        scale_row(total, row, weight)
    return total


def compound_certificate(include_fifth: bool = True) -> dict[str, Poly]:
    """Return the K=1 coupled certificate, optionally mutating away row 5."""
    rows = [
        {"alpha": (-1, 1), "beta1": (-1,), "rhs": (-1,)},
        {"alpha": (-1,), "beta0": (-1,), "rhs": (-1,)},
        {"beta1": (1,), "rhs": (0,)},
        {"beta0": (1,), "beta31": (-1,), "rhs": (0,)},
    ]
    weights: list[Poly] = [(1,), (-1, 1), (1,), (-1, 1)]
    if include_fifth:
        rows.append({"beta31": (1,), "rhs": (0,)})
        weights.append((-1, 1))
    total: dict[str, Poly] = {}
    for row, weight in zip(rows, weights, strict=True):
        scale_row(total, row, weight)
    return total


def assert_certificate(total: dict[str, Poly], label: str) -> None:
    for variable, coefficient in total.items():
        if variable != "rhs" and coefficient != (0,):
            raise AssertionError(f"{label}: {variable} survives as {coefficient}")
    # The base rows have right side -1 after normalizing delta=1; the
    # combination must leave -L.
    if total.get("rhs") != (0, -1):
        raise AssertionError(f"{label}: right side {total.get('rhs')} != -L")


def branch(x: int, c: int) -> int:
    return (3 * x + c) // 2 if x & 1 else x // 2


def invariant_crt_slices(max_k: int, max_m: int) -> int:
    checks = 0
    odd_moduli = tuple(range(3, max_m + 1, 2))
    for c in (-1, 1):
        for modulus in odd_moduli:
            for k in range(1, max_k + 1):
                threshold = k + 6
                # Exact sign-sensitive CLIMB layer v2(x+c)=T:
                # x == 2^T-c (mod 2^(T+1)); require label -c mod M.
                base = (1 << threshold) - c
                step = 1 << (threshold + 1)
                climb = next(
                    (
                        base + step * w
                        for w in range(modulus, 2 * modulus)
                        if (base + step * w) % modulus == (-c) % modulus
                    ),
                    None,
                )
                if climb is None:
                    raise AssertionError("CLIMB CRT slice missing")
                if (3 * climb + c) == 0:
                    raise AssertionError("degenerate CLIMB carry")
                x = climb
                for _ in range(k):
                    if not x & 1:
                        raise AssertionError("CLIMB slice left 1^K")
                    if x % modulus != (-c) % modulus:
                        raise AssertionError("CLIMB initial-label table moved")
                    x = branch(x, c)
                if x % modulus != (-c) % modulus:
                    raise AssertionError("CLIMB endpoint label moved")

                # Exact DESC layer, intersected with the fixed label 0 mod M.
                base = 1 << threshold
                step = 1 << (threshold + 1)
                desc = next(
                    (
                        base + step * w
                        for w in range(modulus, 2 * modulus)
                        if (base + step * w) % modulus == 0
                    ),
                    None,
                )
                if desc is None:
                    raise AssertionError("DESC CRT slice missing")
                x = desc
                for _ in range(k):
                    if x & 1:
                        raise AssertionError("DESC slice left 0^K")
                    if x % modulus != 0:
                        raise AssertionError("DESC zero-label table moved")
                    x = branch(x, c)
                if x % modulus != 0:
                    raise AssertionError("DESC endpoint label moved")
                checks += 2
    return checks


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--max-k", type=int, required=True)
    parser.add_argument("--max-odd-modulus", type=int, required=True)
    args = parser.parse_args()
    if not 2 <= args.max_k <= 12:
        raise SystemExit("--max-k must lie in [2,12]")
    if not 3 <= args.max_odd_modulus <= 101:
        raise SystemExit("--max-odd-modulus must lie in [3,101]")
    bind_frozen_artifact(args.root.resolve())

    for k in range(2, args.max_k + 1):
        assert_certificate(standard_certificate(k), f"K={k}")
    assert_certificate(compound_certificate(), "K=1 compound")

    # Named failing input: delete the fifth recession row.  The shifted
    # beta31 coordinate must then survive, so the closure no longer follows.
    mutated = compound_certificate(include_fifth=False)
    if mutated.get("beta31") == (0,):
        raise AssertionError("dropped-fifth-row mutation was not detected")
    print(
        "failing input named: deleting EVEN3X1 leaves beta31 coefficient "
        f"{mutated.get('beta31')} instead of 0"
    )

    crt_checks = invariant_crt_slices(args.max_k, args.max_odd_modulus)
    print(
        f"Farkas/survival PASS: exact cancellations for K=2..{args.max_k} "
        f"and K=1 compound; {crt_checks} positive invariant-label CRT slices "
        f"for every odd M<= {args.max_odd_modulus} and both signs"
    )
    print(
        "direction note: a fixed finite residue alphabet contributes a bounded "
        "endpoint-table difference; division by the unbounded depth parameter "
        "leaves zero in C3/C4"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
