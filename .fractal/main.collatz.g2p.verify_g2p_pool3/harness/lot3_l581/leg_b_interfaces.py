#!/usr/bin/env python3
"""Exact L325(c)/L326(iii) interface audit on genuine finite T prefixes.

This leg obtains the clock multiplier from parity counts and independently
obtains the odd-point ratio from the telescoping value product.  It then
checks L326(iii) at every argmax prefix using a certified rational lower
enclosure of e^(1/3), with no floating point.
"""

from __future__ import annotations

import argparse
import subprocess
from fractions import Fraction
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGETS = {
    "math/g2_divergence/div/L581_supercritical_count_escape/_proof.md":
        "2ebb1777ceebb72ce424238405c348fbad453d33",
    "math/g2_divergence/div/L325_divclose_equivalence_package/_index.md":
        "da6966b84256caab53e7ed347594f561f83da0f4",
    "math/g2_divergence/div/L325_divclose_equivalence_package/_proof.md":
        "2db0ee4427749aa73a7751c68460b6411202dd7e",
    "math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md":
        "736f8f6d3e3f5d22ef0fdea809d5226988172c47",
    "math/g2_divergence/div/L326_mod3_sieved_packing_cap/_proof.md":
        "7238eef07aa72fa9fc42b3d3c8059964b0f8e5df",
}


def git_text(root: Path, path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{PIN}:{path}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def bind_and_document(root: Path) -> None:
    for path, expected in TARGETS.items():
        got = subprocess.run(
            ["git", "rev-parse", f"{PIN}:{path}"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        if got != expected:
            raise AssertionError(
                f"frozen input mismatch for {path}: got {got}, want {expected}"
            )
        print(f"PASS frozen input: {path} -> {got}")

    l325 = " ".join(git_text(
        root,
        "math/g2_divergence/div/L325_divclose_equivalence_package/_index.md",
    ).split())
    l326 = " ".join(git_text(
        root,
        "math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md",
    ).split())
    required_325 = [
        "with pairwise distinct odd points",
        "R_p = 3^p/2^{e_p}",
        "y_p = x_0 P_p",
    ]
    required_326 = [
        "with pairwise distinct values (e.g. any divergent orbit)",
        "(iii) for p >= 2, max_{j<p} x_j >= 3p-5",
        "at that argmax time R_j = x_j/y_j >=",
        "(3p-5) / (x_0 (10/9) e^{1/3} (3p-2)^{1/9})",
    ]
    for needle in required_325:
        if needle not in l325:
            raise AssertionError(f"L325 documentary interface missing: {needle}")
    for needle in required_326:
        if needle not in l326:
            raise AssertionError(f"L326 documentary interface missing: {needle}")
    print("PASS documentary interface: L325(c) and L326(iii) text/hypotheses match")


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def distinct_prefix(
    seed: int, max_steps: int, max_odd_points: int
) -> tuple[list[int], list[int]]:
    seen: set[int] = set()
    odds: list[int] = []
    times: list[int] = []
    x = seed
    for t in range(max_steps + 1):
        if x in seen:
            break
        seen.add(x)
        if x & 1:
            odds.append(x)
            times.append(t)
            if len(odds) >= max_odd_points:
                break
        x = shortcut(x)
    if not odds:
        raise AssertionError(f"seed {seed} supplied no odd point")
    # Rebase the clock at the first odd point, exactly as L581 does.
    t0 = times[0]
    return odds, [t - t0 for t in times]


def e_partial(terms: int) -> Fraction:
    term = Fraction(1)
    total = term
    for n in range(1, terms + 1):
        term /= n
        total += term
    return total


def cube_root_lower(q: Fraction, denominator: int) -> Fraction:
    """Largest k/denominator whose cube is strictly below q."""
    lo, hi = denominator, 2 * denominator
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if Fraction(mid**3, denominator**3) < q:
            lo = mid
        else:
            hi = mid
    while Fraction(lo**3, denominator**3) >= q:
        lo -= 1
    return Fraction(lo, denominator)


def product_p(odds: list[int], j: int) -> Fraction:
    result = Fraction(1)
    for z in odds[:j]:
        result *= 1 + Fraction(1, 3 * z)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--seeds", required=True)
    parser.add_argument("--max-steps", required=True, type=int)
    parser.add_argument("--max-odd-points", required=True, type=int)
    parser.add_argument("--root-denominator", required=True, type=int)
    args = parser.parse_args()
    if not 1 <= args.max_steps <= 20000:
        raise SystemExit("--max-steps must lie in [1,20000]")
    if not 2 <= args.max_odd_points <= 500:
        raise SystemExit("--max-odd-points must lie in [2,500]")
    if not 10_000 <= args.root_denominator <= 10**10:
        raise SystemExit("--root-denominator must lie in [10000,10^10]")
    seeds = [int(x) for x in args.seeds.split(",")]
    if not seeds or any(x <= 0 for x in seeds):
        raise SystemExit("--seeds must be a comma-separated positive list")

    root = args.root.resolve()
    bind_and_document(root)

    # e > sum_{n=0}^{18} 1/n!, hence e^(1/3) exceeds this exact cube-root
    # lower enclosure.  A lower enclosure makes the L326 lower bound harder,
    # so passing it certifies the displayed bound with the true constant.
    e_lo = e_partial(18)
    root_lo = cube_root_lower(e_lo, args.root_denominator)
    if not root_lo**3 < e_lo:
        raise AssertionError("cube-root lower enclosure is not certified")
    c_lo = Fraction(10, 9) * root_lo
    print(
        "PASS certified constant: "
        f"e^(1/3) > {root_lo} because ({root_lo})^3 < "
        "sum_{n=0}^{18}1/n! < e"
    )

    equality_checks = 0
    corridor_checks = 0
    mutation_witness: tuple[int, int, Fraction, Fraction] | None = None
    per_seed: list[tuple[int, int]] = []

    for seed in seeds:
        odds, times = distinct_prefix(seed, args.max_steps, args.max_odd_points)
        if len(odds) < 2:
            continue
        z0 = odds[0]
        for j in range(len(odds)):
            clock = Fraction(3**j, 1 << times[j])
            value = Fraction(odds[j], z0 * product_p(odds, j))
            if clock != value:
                raise AssertionError(
                    f"L325(c) bridge failed: seed={seed}, j={j}, "
                    f"clock={clock}, value={value}"
                )
            equality_checks += 1
            if j > 0 and mutation_witness is None:
                wrong_clock = Fraction(3**j, 1 << (times[j] + 1))
                if wrong_clock != value:
                    mutation_witness = (seed, j, wrong_clock, value)

        for p in range(2, len(odds) + 1):
            j = max(range(p), key=lambda i: odds[i])
            peak = odds[j]
            if peak < 3 * p - 5:
                raise AssertionError(
                    f"L326 peak floor failed: seed={seed}, p={p}, peak={peak}"
                )
            ratio = Fraction(3**j, 1 << times[j])
            # Sufficient exact check for
            # ratio >= (3p-5)/(z0*C*(3p-2)^(1/9)), with
            # C=(10/9)e^(1/3) > c_lo.
            lhs = (ratio * z0 * c_lo) ** 9 * (3 * p - 2)
            rhs = Fraction((3 * p - 5) ** 9)
            if lhs < rhs:
                raise AssertionError(
                    f"L326 corridor instance failed: seed={seed}, p={p}, "
                    f"j={j}, lhs={lhs}, rhs={rhs}"
                )
            corridor_checks += 1
        per_seed.append((seed, len(odds)))
        print(
            f"PASS seed {seed}: {len(odds)} pairwise-distinct-prefix odd "
            "points, all clock/value equalities and argmax bounds"
        )

    if equality_checks < 20 or corridor_checks < 10:
        raise AssertionError(
            f"insufficient bounded coverage: equalities={equality_checks}, "
            f"corridors={corridor_checks}"
        )
    if mutation_witness is None:
        raise AssertionError("wrong-clock mutation unexpectedly had no witness")
    seed, j, wrong, right = mutation_witness
    print(
        "MUTATION FAIL (off-by-one T-clock in L325 seam): "
        f"seed={seed}, odd index={j}, A(dt+1)={wrong} != R_j={right}."
    )
    print(
        "ALL INTERFACE CHECKS PASS: "
        f"{equality_checks} exact L325(c) equalities and "
        f"{corridor_checks} certified L326(iii) argmax instances; "
        f"coverage={per_seed}."
    )


if __name__ == "__main__":
    main()

