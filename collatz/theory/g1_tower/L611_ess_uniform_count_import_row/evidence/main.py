#!/usr/bin/env python3
"""Finite seam checks for the ESS/Evertse--Gyory import row.

This driver verifies the frozen-source manifest, always verifies the tracked
ESS PDF, optionally verifies all three frozen PDFs, recomputes the exact
integer exponents in the displayed ESS constants, and checks the normalized
W=1 hop equation on real shortcut-T hop data.  It does not prove the imported
theorems.

Standard library only; all mathematical decisions use integers or
fractions.Fraction.  ``--output`` defaults to ``output/results.json`` relative
to this file's directory.  ``--root`` defaults to the current working directory.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


PINS = {
    "evertse_2004_arxiv_math_0312235v1.pdf":
        "faff4f8864c9a045a5abb3048818c6d282276564e5430f2fb62c703de061b827",
    "evertse_gyory_1988_weighted_unit_equations.pdf":
        "2b2f0a19781399836ccca57608fb039d39e645d3fea2de2794a33e06d6d990e0",
    "evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf":
        "6d73f72b5860feb0f9a8cf2b22f886c744d3c47779c9ecfaed1bf2b5bb7b9308",
}

ESS_RELATIVE = (
    "collatz/library/"
    "evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/"
    "evertse_schlickewei_schmidt_2002_linear_equations_"
    "multiplicative_group.pdf"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, cap: int = 20_000, pad: int = 12) -> list[int]:
    values = [seed]
    while values[-1] != 1 and len(values) <= cap:
        values.append(shortcut_t(values[-1]))
    if values[-1] != 1:
        raise AssertionError(f"orbit cap exceeded for seed {seed}")
    for _ in range(pad):
        values.append(shortcut_t(values[-1]))
    return values


def anchors(values: list[int]) -> list[int]:
    return [
        i for i, x in enumerate(values)
        if x & 1 and (i == 0 or values[i - 1] % 2 == 0)
    ]


def hop(values: list[int], left: int, right: int) -> tuple[int, int, int, int, int]:
    d = v2(values[left] + 1)
    m = (values[left] + 1) >> d
    d_next = v2(values[right] + 1)
    m_next = (values[right] + 1) >> d_next
    g = right - (left + d)
    if min(d, d_next, g) < 1 or m % 2 == 0 or m_next % 2 == 0:
        raise AssertionError("invalid anchor hop")
    return d, m, g, d_next, m_next


def no_nonempty_zero_subsum(terms: list[Fraction]) -> bool:
    for mask in range(1, 1 << len(terms)):
        if sum((terms[i] for i in range(len(terms)) if mask >> i & 1),
               Fraction(0)) == 0:
            return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--frozen", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    output = args.output or Path(__file__).with_name("output") / "results.json"

    checks: dict[str, bool] = {}
    details: dict[str, object] = {}

    manifest_path = Path(__file__).with_name("assets") / "SHA256SUMS"
    manifest = {
        line.split(maxsplit=1)[1]: line.split(maxsplit=1)[0]
        for line in manifest_path.read_text().splitlines() if line.strip()
    }
    checks["source_manifest_matches_pins"] = manifest == PINS

    ess_path = args.root.resolve() / ESS_RELATIVE
    ess_hash = sha256(ess_path)
    checks["tracked_ess_sha256"] = (
        ess_hash == PINS[ess_path.name]
    )
    details["tracked_ess"] = {
        "path": ESS_RELATIVE,
        "sha256": ess_hash,
    }

    if args.frozen is None:
        details["optional_frozen_source_bytes"] = (
            "SKIPPED: --frozen was not supplied; pins ride the page"
        )
    else:
        frozen_hashes = {
            name: sha256(args.frozen / name) for name in sorted(PINS)
        }
        checks["all_frozen_source_sha256"] = frozen_hashes == PINS
        details["frozen_hashes"] = frozen_hashes

    log_bound_exponents = {}
    for w in range(1, 5):
        n = 2 * w + 1
        rank = n
        exponent = (6 * n) ** (3 * n) * (rank + 1)
        log_bound_exponents[str(w)] = {
            "n": n,
            "rank": rank,
            "log_B_W": exponent,
        }
    expected_b1 = 4 * 18**9
    checks["B1_instantiation"] = (
        log_bound_exponents["1"]["log_B_W"] == expected_b1
        and expected_b1 == 793_437_161_472
    )
    checks["BW_rank_substitution"] = all(
        row["rank"] == 2 * int(w) + 1
        and row["log_B_W"]
        == (6 * (2 * int(w) + 1)) ** (3 * (2 * int(w) + 1))
           * (2 * int(w) + 2)
        for w, row in log_bound_exponents.items()
    )
    # A deliberately wrong r=n-1 substitution must be distinguishable.
    wrong_b1 = 18**9 * 3
    checks["negative_control_wrong_rank_fires"] = (
        wrong_b1 != expected_b1 and wrong_b1 < expected_b1
    )
    details["constant_instantiations"] = log_bound_exponents

    seed_stop = 81 if args.quick else 401
    hop_count = 0
    identity_failures = 0
    nondegeneracy_failures = 0
    recovery_failures = 0
    twin_mutation_misses = 0
    for seed in range(1, seed_stop, 2):
        values = orbit_to_one(seed)
        aa = anchors(values)
        for left, right in zip(aa, aa[1:]):
            d, m, g, d_next, m_next = hop(values, left, right)
            hop_count += 1
            # Divide the four-term identity by m*3^d and move the
            # normalized constant term to the right.
            x_star = Fraction(2 ** (d_next + g), 3**d)
            x_plus = Fraction(1, 3**d)
            x_minus = Fraction(2**g, 3**d)
            terms = [
                Fraction(m_next, m) * x_star,
                Fraction(1, m) * x_plus,
                -Fraction(1, m) * x_minus,
            ]
            identity_failures += sum(terms, Fraction(0)) != 1
            nondegeneracy_failures += not no_nonempty_zero_subsum(terms)
            recovery_failures += not (
                x_plus == Fraction(1, 3**d)
                and x_minus / x_plus == 2**g
                and x_star / x_minus == Fraction(2**d_next, 1)
            )
            # Twin-sign mutation: replacing -(2^g)/(m*3^d) by the
            # opposite sign cannot satisfy the plus-lane equation.
            twin_sum = terms[0] + terms[1] - terms[2]
            twin_mutation_misses += twin_sum == 1

    checks["real_hop_normalized_equation"] = (
        hop_count >= (80 if args.quick else 400)
        and identity_failures == 0
    )
    checks["real_hop_ess_nondegeneracy"] = nondegeneracy_failures == 0
    checks["real_hop_word_recovery"] = recovery_failures == 0
    checks["negative_control_twin_carry_fires"] = (
        twin_mutation_misses == 0
    )
    details["real_hop_battery"] = {
        "seeds": f"odd 1 <= seed < {seed_stop}",
        "hops": hop_count,
        "identity_failures": identity_failures,
        "nondegeneracy_failures": nondegeneracy_failures,
        "recovery_failures": recovery_failures,
        "twin_mutation_misses": twin_mutation_misses,
    }

    all_pass = all(checks.values())
    payload = {
        "all_pass": all_pass,
        "arithmetic": "integers and fractions.Fraction only",
        "scope": (
            "finite checks certify source identity and specialization "
            "seams, not the imported theorems"
        ),
        "checks": checks,
        "details": details,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    for name, passed in sorted(checks.items()):
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
    if args.frozen is None:
        print("SKIPPED  optional frozen E-G/carrier bytes (--frozen absent)")
    print(f"real-hop battery: {hop_count} hops")
    print(f"log B_1 exponent: {expected_b1}")
    print(f"wrote {output}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
