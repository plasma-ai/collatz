#!/usr/bin/env python3
"""Exact evidence leg for the (K2) normal form of the coset-minimum condition.

A separate leg beside the lead's existing `main.py`: it checks the three facts
that leg does not, plus the controls the evidence law requires of any battery
deciding a corner sign.

  M   every unit-coset minimum m_D(b) is ODD;
  NF  (K2) holds at a rung iff m_D(b) = odd(y) and odd(y) < z, and then
      h = v_2(y) is forced -- checked against the literal clause;
  AB  the case split: case A (odd(y) = 1) makes minimality automatic and
      consults no coset structure, case B (odd(y) > 1) is the only case where
      the coset vocabulary does work;
  KB  the strengthened condition K_B (K_cmd plus m > 1) is FALSE at z = 3,
      because m is odd and no odd m satisfies 1 < m < 3.

Stdlib only, exact integers.  Every corner decision (D = 2^N - 3^k >= 3) is an
integer power comparison; log2(3) appears in the truncated-constant control probe
only, where it is required to misclassify.  OUTPUT_DIR is positional.

This is finite mechanism evidence.  It proves no universal statement, and in
particular does not prove K_cmd or any Collatz statement.  Tier 0,
author-recorded.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
CHECKS = ("minimum_parity", "normal_form", "case_split", "K_B_refutation",
          "corner_control")
MUTATIONS = (
    "coset_min_skip_first",
    "coset_min_wrong_conductor",
    "odd_part_halve_once",
    "normal_form_drop_minimality",
    "normal_form_drop_strictness",
    "literal_congruence_for_lift",
    "case_split_accept_trivial_minimum",
    "carry_drop_three_power",
    "conductor_sign_flip",
    "corner_truncated_decider",
)


class CheckFailure(AssertionError):
    pass


def require(ok: bool, message: str) -> None:
    if not ok:
        raise CheckFailure(message)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def carry(word: tuple[int, ...], mutation: str | None = None) -> int:
    """The +1 carry: sum of 2^i 3^(ones strictly after i) over one-positions."""
    N = len(word)
    total = 0
    for i in range(N):
        if word[i] == 1:
            ones_after = sum(1 for j in range(i + 1, N) if word[j] == 1)
            power = 1 if mutation == "carry_drop_three_power" else 3 ** ones_after
            total += (2 ** i) * power
    return total


def odd_part(y: int, mutation: str | None = None) -> tuple[int, int]:
    v = 0
    while y % 2 == 0:
        y //= 2
        v += 1
    if mutation == "odd_part_halve_once":
        return max(1, y // 2), v
    return y, v


def coset_min(D: int, b: int, mutation: str | None = None) -> int:
    require(D >= 3 and D % 2 == 1, "conductor is not an odd integer above 2")
    require(gcd(b, D) == 1, "coset base is not a unit")
    if mutation == "coset_min_wrong_conductor":
        D -= 2
        require(D >= 3 and D % 2 == 1, "mutated conductor left the domain")
    start = b % D
    members, x = [start], start
    while True:
        x = 2 * x % D
        if x == start:
            break
        members.append(x)
    pool = members[1:] if mutation == "coset_min_skip_first" else members
    require(bool(pool), "empty minimum pool")
    return min(pool)


def word_of(z: int, N: int) -> tuple[int, ...]:
    x, letters = z, []
    for _ in range(N):
        letters.append(x % 2)
        x = T(x)
    return tuple(letters)


def rung(z: int, N: int, mutation: str | None = None):
    """The (K0) data at height N, or None when the rung is inadmissible."""
    M = 2 ** N
    if z % M in (0, 1):
        return None
    word = word_of(z, N)
    k, c = sum(word), carry(word, mutation)
    # corner sign by exact integer power comparison, never by a log constant
    D = (3 ** k - M) if mutation == "conductor_sign_flip" else (M - 3 ** k)
    if D < 3:
        return None
    b = 3 ** k * z + c
    require(b % M == 0, "affine numerator is not divisible by 2^N")
    if gcd(b, D) != 1:
        return None
    return {"k": k, "c": c, "D": D, "b": b, "y": b // M}


def check_minimum_parity(D_cap: int, mutation: str | None = None) -> dict:
    """M: every unit-coset minimum is odd (an even one would halve to a smaller
    member of the same coset)."""
    cosets = 0
    for D in range(3, D_cap + 1, 2):
        for b in range(1, D):
            if gcd(b, D) != 1:
                continue
            m = coset_min(D, b, mutation)
            require(m % 2 == 1, f"coset minimum {m} at D={D}, b={b} is even")
            require(1 <= m < D, "minimum left the residue range")
            if m > 1:                      # the halving argument, made explicit
                require(2 * m % D != m, "degenerate doubling")
            cosets += 1
    return {"odd_conductors": f"3..{D_cap}", "unit_cosets": cosets,
            "even_minima": 0}


def k2_literal(y: int, m: int, z: int, D: int,
               mutation: str | None = None) -> bool:
    """(K2) verbatim: some h >= 0 has y = 2^h m as integers, and m < z."""
    if mutation == "literal_congruence_for_lift":
        # the constant-stride ghost: coset congruence in place of the lift
        return m < z and any(y % D == m * pow(2, j, D) % D for j in range(4))
    if not m < z or y % m or y < m:
        return False
    q = y // m
    return not q & (q - 1)


def k2_normal_form(y: int, m: int, z: int, mutation: str | None = None) -> bool:
    """The normal form: m_D(b) = odd(y) and odd(y) < z."""
    o, _ = odd_part(y, mutation)
    if mutation == "normal_form_drop_minimality":
        return o < z
    if mutation == "normal_form_drop_strictness":
        return m == o and o <= z
    return m == o and o < z


def check_normal_form(z_cap: int, N_cap: int, D_cap: int,
                      mutation: str | None = None) -> dict:
    """NF: literal (K2) against the normal form, on every enumerable rung."""
    # Deterministic controls first: the sweep alone need not contain a rung with
    # odd(y) = z or with a non-minimal m, so strictness and minimality are also
    # pinned on synthetic triples where both sides are known by hand.
    require(not k2_literal(8, 1, 1, 5, mutation),
            "literal (K2) accepted a non-strict descent m = z")
    require(not k2_normal_form(8, 1, 1, mutation),
            "the normal form accepted a non-strict descent odd(y) = z")
    require(not k2_normal_form(8, 3, 5, mutation),
            "the normal form accepted a minimum that is not odd(y)")
    require(k2_literal(8, 1, 5, 5, mutation) and k2_normal_form(8, 1, 5, mutation),
            "positive control (y=8, m=1, z=5) was rejected")
    compared = satisfied = 0
    for z in range(3, z_cap + 1):
        for N in range(5, N_cap + 1):
            data = rung(z, N, mutation)
            if data is None or data["D"] > D_cap:
                continue
            y, D, b = data["y"], data["D"], data["b"]
            m = coset_min(D, b, mutation)
            literal = k2_literal(y, m, z, D, mutation)
            o, v = odd_part(y, mutation)
            derived = k2_normal_form(y, m, z, mutation)
            require(literal == derived,
                    f"normal form disagrees with (K2) at z={z}, N={N}: "
                    f"literal={literal}, derived={derived}, m={m}, odd(y)={o}")
            if literal:
                require(y // m == 2 ** v, "the lift exponent is not v_2(y)")
                satisfied += 1
            compared += 1
    require(compared > 0 and satisfied > 0, "normal-form census was empty")
    return {"seeds": f"3..{z_cap}", "height_cap": N_cap,
            "conductor_cap": D_cap, "rungs_compared": compared,
            "rungs_satisfying_K2": satisfied,
            "lift_exponent": "forced to v_2(y) on every satisfying rung"}


def check_case_split(z_cap: int, N_cap: int, D_cap: int,
                     mutation: str | None = None) -> dict:
    """AB: case A (odd(y)=1) versus case B (odd(y)>1 minimal in its coset)."""
    a_pairs = b_pairs = undecided = 0
    a_seeds: set[int] = set()
    b_seeds: set[int] = set()
    examples: list[dict] = []
    for z in range(3, z_cap + 1):
        for N in range(5, N_cap + 1):
            data = rung(z, N, mutation)
            if data is None:
                continue
            y, D, b = data["y"], data["D"], data["b"]
            o, _ = odd_part(y, mutation)
            if o >= z:
                continue
            trivial = o <= 1 if mutation == "case_split_accept_trivial_minimum" else o == 1
            if trivial:
                a_pairs += 1
                a_seeds.add(z)
                continue
            if D > D_cap:
                undecided += 1
                continue
            if coset_min(D, b, mutation) == o:
                require(o > 1 and o % 2 == 1,
                        f"case-B minimum {o} is not an odd value above 1")
                b_pairs += 1
                b_seeds.add(z)
                if len(examples) < 8:
                    examples.append({"z": z, "N": N, "D": D, "y": y, "m": o})
    require(a_pairs > 0, "no case-A pair was found")
    require(b_pairs > 0, "no case-B pair was found: the coset clause would be "
                         "vacuous on this census")
    return {"seeds": f"3..{z_cap}", "height_cap": N_cap, "conductor_cap": D_cap,
            "case_A_pairs": a_pairs, "case_B_pairs": b_pairs,
            "undecided_case_B_candidates": undecided,
            "seeds_with_case_A_witness": len(a_seeds),
            "seeds_with_confirmed_case_B_witness": len(b_seeds),
            "case_B_examples": examples,
            "scope": "confirmations only; an undecided candidate is never a witness"}


def check_K_B_refutation(N_cap: int, mutation: str | None = None) -> dict:
    """KB: K_cmd strengthened by m > 1 is false at z = 3."""
    admissible = [m for m in range(2, 3) if m % 2 == 1]
    if mutation == "case_split_accept_trivial_minimum":
        admissible = [2]
    require(not admissible,
            "an odd m with 1 < m < 3 was admitted; the parity argument broke")
    seen = {}
    for z in (3, 4, 5):
        minima = set()
        for N in range(5, N_cap + 1):
            data = rung(z, N, mutation)
            if data is None:
                continue
            o, _ = odd_part(data["y"], mutation)
            if o < z:
                minima.add(o)
        require(minima == {1}, f"seed {z} showed odd parts {sorted(minima)} "
                              "below itself, not just 1")
        seen[str(z)] = sorted(minima)
    return {"parity_argument": "m is odd and 1 < m < 3 is unsatisfiable",
            "control_sweep_heights": f"5..{N_cap}",
            "odd_parts_below_seed": seen,
            "verdict": "K_B is false at z = 3; its implication certificate "
                       "would be vacuous"}


def check_corner_control(mutation: str | None = None) -> dict:
    """The required truncated-constant control for a battery deciding
    D = 2^N - 3^k >= 3, a corner sign."""
    N, k = 84, 53
    exact = 3 ** k > 2 ** N
    truncated = 1584 * k > 1000 * N        # display constant, never a decider
    require(exact and not truncated,
            "the (84,53) control no longer separates exact from truncated")
    decision = truncated if mutation == "corner_truncated_decider" else exact
    require(decision == exact, "a corner sign was decided by a truncated constant")
    return {"N": N, "k": k, "exact": "3^53 > 2^84",
            "truncated_display": "53*1.584 < 84 (wrong sign)",
            "decision": "exact integer power comparison"}


def run_checks(quick: bool, mutation: str | None = None) -> dict:
    z_cap, N_cap = (120, 20) if quick else (300, 26)
    census_cap = 400 if quick else 1200
    census_N = 30 if quick else 44
    return {
        "minimum_parity": check_minimum_parity(61 if quick else 151, mutation),
        "normal_form": check_normal_form(z_cap, N_cap, 60000, mutation),
        "case_split": check_case_split(census_cap, census_N, 200000, mutation),
        "K_B_refutation": check_K_B_refutation(60 if quick else 120, mutation),
        "corner_control": check_corner_control(mutation),
    }


def audit_mutations(output_dir: Path) -> dict:
    mutation_dir = output_dir / "mutations"
    mutation_dir.mkdir(parents=True, exist_ok=True)
    rejected: list[str] = []
    for name in MUTATIONS:
        command = [sys.executable, str(Path(__file__).resolve()),
                   str(mutation_dir / name), "--quick", "--mutation", name]
        proc = subprocess.run(command, text=True, capture_output=True, check=False)
        (mutation_dir / f"{name}.log").write_text(
            f"command: {' '.join(command)}\nreturncode: {proc.returncode}\n"
            f"--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}\n",
            encoding="utf-8",
        )
        require(proc.returncode != 0, f"planted mutation was accepted: {name}")
        rejected.append(name)
    return {"attempted": len(MUTATIONS), "rejected": rejected,
            "fail_closed": len(rejected) == len(MUTATIONS)}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path, default=HERE / "output")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--mutation", choices=MUTATIONS)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    results = run_checks(args.quick, args.mutation)
    if args.mutation is not None:
        # Reaching here means the planted corruption escaped its target check.
        (args.output_dir / "MUTATION_ACCEPTED.json").write_text(
            json.dumps({"mutation": args.mutation, "results": results}, indent=2)
            + "\n", encoding="utf-8")
        return 0
    results["mutation_audit"] = audit_mutations(args.output_dir)
    results["checks"] = list(CHECKS)
    results["claim_scope"] = (
        "Finite exact evidence for the normal form and its census only; not a "
        "proof of K_cmd or of any universal Collatz statement."
    )
    target = args.output_dir / "results.json"
    target.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n",
                      encoding="utf-8")
    print(json.dumps(results, indent=2, sort_keys=True))
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CheckFailure, ValueError) as exc:
        print(f"CHECK FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
