#!/usr/bin/env python3
# evidence: manual
"""Structurally disjoint exact-arithmetic attack harness for L580.

Valid anchor chains are generated backwards from endpoint data and an exponent
word, rather than harvested from forward shortcut-T orbits.  Projective word
recovery uses Fraction ratios and prime valuations, rather than replaying the
original exponents through cross-multiplied equalities.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import re
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable


@dataclass(frozen=True)
class Chain:
    ds: tuple[int, ...]
    gs: tuple[int, ...]
    ms: tuple[int, ...]

    @property
    def width(self) -> int:
        return len(self.gs)

    @property
    def word(self) -> tuple[int, ...]:
        out: list[int] = [self.ds[0]]
        for i, g in enumerate(self.gs):
            out.extend([g, self.ds[i + 1]])
        return tuple(out)


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects positive input")
    return (n & -n).bit_length() - 1


def prime_support(n: int) -> set[int]:
    n = abs(n)
    if n == 0:
        raise ValueError("zero is not an S-unit")
    out: set[int] = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.add(n)
    return out


def extend_backwards(
    ds: tuple[int, ...],
    gs: tuple[int, ...],
    ms: tuple[int, ...],
    d_max: int,
    g_max: int,
    source_m_cap: int,
) -> Iterable[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]]:
    """Prepend one valid hop by solving U for the preceding odd mantissa."""
    d_next = ds[0]
    m_next = ms[0]
    for d_prev in range(1, d_max + 1):
        denominator = pow(3, d_prev)
        for g_prev in range(1, g_max + 1):
            numerator = (
                m_next * pow(2, d_next + g_prev)
                - (pow(2, g_prev) - 1)
            )
            if numerator <= 0 or numerator % denominator:
                continue
            m_prev = numerator // denominator
            if m_prev % 2 != 1 or m_prev > source_m_cap:
                continue
            yield (
                (d_prev,) + ds,
                (g_prev,) + gs,
                (m_prev,) + ms,
            )


def generate_chains(
    width: int,
    d_max: int,
    g_max: int,
    endpoint_m_max: int,
    source_m_cap: int,
) -> list[Chain]:
    states = [
        ((d,), tuple(), (m,))
        for d in range(1, d_max + 1)
        for m in range(1, endpoint_m_max + 1, 2)
    ]
    for _ in range(width):
        states = [
            nxt
            for ds, gs, ms in states
            for nxt in extend_backwards(
                ds, gs, ms, d_max, g_max, source_m_cap
            )
        ]
    return [Chain(ds=ds, gs=gs, ms=ms) for ds, gs, ms in states]


def arrays(chain: Chain) -> tuple[list[int], list[int]]:
    A = [0]
    for i, g in enumerate(chain.gs):
        A.append(A[-1] + chain.ds[i + 1] + g)
    D = [sum(chain.ds[i : chain.width]) for i in range(chain.width + 1)]
    return A, D


def bridge_terms(
    chain: Chain,
) -> tuple[list[int], list[int], int, int, list[int]]:
    A, D = arrays(chain)
    positives = [
        pow(2, A[i]) * pow(3, D[i + 1])
        for i in range(chain.width)
    ]
    negatives = [
        pow(2, A[i] + chain.gs[i]) * pow(3, D[i + 1])
        for i in range(chain.width)
    ]
    terminal = chain.ms[-1] * pow(2, A[-1])
    initial = chain.ms[0] * pow(3, D[0])
    signed = [terminal] + positives + [-initial] + [-x for x in negatives]
    return positives, negatives, terminal, initial, signed


def proper_zero_subsum_mitm(terms: list[int]) -> tuple[int, ...] | None:
    """Meet-in-the-middle zero-subsum finder; returns a proper mask witness."""
    n = len(terms)
    cut = n // 2
    left: dict[int, list[int]] = {}
    for mask in range(1 << cut):
        total = sum(terms[i] for i in range(cut) if mask >> i & 1)
        left.setdefault(total, []).append(mask)
    right_n = n - cut
    full = (1 << n) - 1
    for rmask in range(1 << right_n):
        total = sum(
            terms[cut + i] for i in range(right_n) if rmask >> i & 1
        )
        for lmask in left.get(-total, []):
            mask = lmask | (rmask << cut)
            if mask not in (0, full):
                return tuple(i for i in range(n) if mask >> i & 1)
    return None


def exponent_of_prime_power(value: Fraction, prime: int) -> int:
    if value <= 0:
        raise ValueError(("nonpositive ratio", value))
    numerator = value.numerator
    denominator = value.denominator
    exponent = 0
    while numerator % prime == 0:
        numerator //= prime
        exponent += 1
    while denominator % prime == 0:
        denominator //= prime
        exponent -= 1
    if numerator != 1 or denominator != 1:
        raise ValueError(("not a prime power", value, prime))
    return exponent


def recover_word(chain: Chain, scale: int) -> tuple[int, ...]:
    positives, negatives, terminal, initial, _ = bridge_terms(chain)
    positives = [scale * x for x in positives]
    negatives = [scale * x for x in negatives]
    terminal *= scale
    initial *= scale

    gs = [
        exponent_of_prime_power(Fraction(negatives[i], positives[i]), 2)
        for i in range(chain.width)
    ]
    middle_ds: list[int] = []
    for i in range(chain.width - 1):
        ratio = Fraction(positives[i + 1], negatives[i])
        e2 = exponent_of_prime_power(
            Fraction(ratio.numerator, 1), 2
        )
        e3 = exponent_of_prime_power(
            Fraction(ratio.denominator, 1), 3
        )
        if e2 != e3:
            raise ValueError(("middle ratio mismatch", ratio))
        middle_ds.append(e2)
    d0 = exponent_of_prime_power(
        Fraction(initial, positives[0] * chain.ms[0]), 3
    )
    dW = exponent_of_prime_power(
        Fraction(terminal, negatives[-1] * chain.ms[-1]), 2
    )
    ds = [d0] + middle_ds + [dW]
    out: list[int] = [ds[0]]
    for i, g in enumerate(gs):
        out.extend([g, ds[i + 1]])
    return tuple(out)


def normalized_projective(terms: list[int]) -> tuple[int, ...]:
    divisor = 0
    for term in terms:
        divisor = math.gcd(divisor, abs(term))
    if divisor == 0:
        raise ValueError("zero tuple")
    return tuple(term // divisor for term in terms)


def validate_chain(
    chain: Chain,
    failures: list[dict[str, Any]],
    collisions: dict[tuple[Any, ...], tuple[int, ...]],
    mutations: dict[str, Any],
) -> None:
    # Every backward-generated hop must satisfy U and exact gap valuation.
    for i, g in enumerate(chain.gs):
        left = chain.ms[i + 1] * pow(2, chain.ds[i + 1] + g)
        right = pow(3, chain.ds[i]) * chain.ms[i] + (pow(2, g) - 1)
        gap_value = pow(3, chain.ds[i]) * chain.ms[i] - 1
        if left != right or v2(gap_value) != g:
            failures.append(
                {"check": "backward_hop", "word": chain.word, "i": i,
                 "left": left, "right": right, "v2_gap": v2(gap_value),
                 "g": g}
            )

        # Leg (a) nondegeneracy via the four opposite-sign pairs, not an
        # exhaustive subset scan.
        A = chain.ms[i] * pow(3, chain.ds[i])
        B = pow(2, g)
        C = chain.ms[i + 1] * pow(2, g + chain.ds[i + 1])
        D = 1
        if A + B - C - D != 0 or any(
            (lhs == rhs) for lhs, rhs in ((A, C), (A, D), (B, C), (B, D))
        ):
            failures.append(
                {"check": "four_term_nondegeneracy", "word": chain.word,
                 "i": i, "terms": [A, B, -C, -D]}
            )
        allowed = {2, 3} | prime_support(chain.ms[i]) | prime_support(
            chain.ms[i + 1]
        )
        if any(not prime_support(term) <= allowed for term in (A, B, C, D)):
            failures.append(
                {"check": "hop_place_support", "word": chain.word, "i": i}
            )
        if "reverse_mersenne_carry" not in mutations and left != (
            pow(3, chain.ds[i]) * chain.ms[i] - (pow(2, g) - 1)
        ):
            mutations["reverse_mersenne_carry"] = {
                "word": chain.word,
                "hop": i,
                "left": left,
                "mutated_right": (
                    pow(3, chain.ds[i]) * chain.ms[i]
                    - (pow(2, g) - 1)
                ),
            }

    positives, negatives, terminal, initial, terms = bridge_terms(chain)
    if sum(terms) != 0:
        failures.append(
            {"check": "bridge_identity", "word": chain.word, "sum": sum(terms)}
        )

    odd_indices = [i for i, term in enumerate(terms) if term % 2]
    if len(odd_indices) != 2:
        failures.append(
            {"check": "two_odd_terms", "word": chain.word,
             "odd_indices": odd_indices}
        )
    # The expanded sum is grouped by sign, not written in valuation order.
    # Reconstruct the asserted ladder N_0,P_1,N_1,...,P_W directly:
    #   A_i+g_i < A_{i+1} < A_{i+1}+g_{i+1}.
    prefix, _ = arrays(chain)
    valuations: list[int] = []
    for i, g in enumerate(chain.gs):
        valuations.append(prefix[i] + g)
        valuations.append(prefix[i + 1])
    if any(a >= b for a, b in zip(valuations, valuations[1:])):
        failures.append(
            {"check": "strict_valuation_ladder", "word": chain.word,
             "valuations": valuations}
        )
    zero_subset = proper_zero_subsum_mitm(terms)
    if zero_subset is not None:
        failures.append(
            {"check": "bridge_nondegeneracy", "word": chain.word,
             "zero_subset": zero_subset}
        )

    allowed_bridge = (
        {2, 3}
        | prime_support(chain.ms[0])
        | prime_support(chain.ms[-1])
    )
    for term in terms:
        if not prime_support(term) <= allowed_bridge:
            failures.append(
                {"check": "bridge_place_support", "word": chain.word,
                 "term": term, "allowed": sorted(allowed_bridge)}
            )

    recovered = recover_word(chain, scale=35)
    if recovered != chain.word:
        failures.append(
            {"check": "projective_ratio_recovery", "word": chain.word,
             "recovered": recovered}
        )
    key = (
        chain.width,
        chain.ms[0],
        chain.ms[-1],
        normalized_projective(terms),
    )
    prior = collisions.get(key)
    if prior is not None and prior != chain.word:
        failures.append(
            {"check": "projective_collision", "one": prior,
             "two": chain.word, "key": key}
        )
    collisions[key] = chain.word

    if chain.width >= 2:
        A, _ = arrays(chain)
        true_A1 = A[1]
        mutated_A1 = chain.gs[0]
        if (
            "drop_intermediate_depth_from_A" not in mutations
            and mutated_A1 < true_A1
        ):
            mutations["drop_intermediate_depth_from_A"] = {
                "word": chain.word,
                "true_A1": true_A1,
                "mutated_A1": mutated_A1,
                "preceding_even_valuation": chain.gs[0],
            }

        if "swap_projective_coordinates" not in mutations:
            swapped = list(positives)
            swapped[0], swapped[1] = swapped[1], swapped[0]
            try:
                g0 = exponent_of_prime_power(
                    Fraction(negatives[0], swapped[0]), 2
                )
            except ValueError:
                g0 = None
            if g0 != chain.gs[0]:
                mutations["swap_projective_coordinates"] = {
                    "word": chain.word,
                    "true_g0": chain.gs[0],
                    "mutated_recovery": g0,
                }

    endpoint_extra = (
        prime_support(chain.ms[0]) | prime_support(chain.ms[-1])
    ) - {2, 3}
    if "omit_endpoint_primes_from_S" not in mutations and endpoint_extra:
        offending = next(
            term for term in terms if not prime_support(term) <= {2, 3}
        )
        mutations["omit_endpoint_primes_from_S"] = {
            "word": chain.word,
            "endpoint_extra_primes": sorted(endpoint_extra),
            "offending_term": offending,
        }


def saturation_prefix(seed: int, hops: int) -> list[dict[str, int]]:
    if seed % 2 == 0:
        opening = v2(seed)
        r = opening
        x = seed >> opening
    else:
        r, x = 0, seed
    out: list[dict[str, int]] = []
    for _ in range(hops):
        d = v2(x + 1)
        m = (x + 1) >> d
        exit_value = pow(3, d) * m - 1
        g = v2(exit_value)
        next_x = exit_value >> g
        next_d = v2(next_x + 1)
        next_m = (next_x + 1) >> next_d
        left = next_m * pow(2, next_d + g)
        right = pow(3, d) * m + (pow(2, g) - 1)
        if left != right:
            raise AssertionError(("saturation U", seed, r, left, right))
        out.append({"r": r, "x": x, "d": d, "m": m, "g": g})
        r += d + g
        x = next_x
    return out


def saturation_checks(hops: int) -> tuple[list[dict[str, int]], dict[str, Any]]:
    rows: list[dict[str, int]] = []
    for n in (32, 64, 128, 256):
        for delta in (1, 3, 5):
            seed = pow(2, n) - delta
            prefix = saturation_prefix(seed, hops)
            rows.append(
                {
                    "N": n,
                    "delta": delta,
                    "seed": seed,
                    "first_depth": prefix[0]["d"],
                    "hops_checked": len(prefix),
                }
            )
    seed = pow(2, 32) - 1
    return rows, {
        "v2_x_plus_1_to_v2_x_minus_1": {
            "seed": seed,
            "true_depth": v2(seed + 1),
            "mutated_depth": v2(seed - 1),
        }
    }


def citation_carriage_audit(frozen_root: Path) -> dict[str, Any]:
    claim = (
        frozen_root
        / "math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md"
    )
    proof = (
        frozen_root
        / "math/g1_tower/L580_bounded_bank_sunit_exclusion/_proof.md"
    )
    library = frozen_root / "math/library"
    claim_text = claim.read_text()
    proof_text = proof.read_text()
    promised = "frozen copy sha256 verified at import: see _proof.md" in claim_text
    proof_hashes = {
        match.lower()
        for match in re.findall(r"(?i)\b[0-9a-f]{64}\b", proof_text)
    }
    likely_copies = sorted(
        str(path.relative_to(frozen_root))
        for path in library.rglob("*")
        if path.is_file()
        and "evertse" in path.name.lower()
        and "1984" in path.name
    )
    copy_hashes = {
        path: hashlib.sha256((frozen_root / path).read_bytes()).hexdigest()
        for path in likely_copies
    }
    matched_copies = sorted(
        path for path, digest in copy_hashes.items() if digest in proof_hashes
    )
    missing = promised and not matched_copies
    return {
        "promised_on_card": promised,
        "sha256_values_in_proof": sorted(proof_hashes),
        "likely_frozen_1984_copies": likely_copies,
        "candidate_copy_sha256": copy_hashes,
        "hash_matched_frozen_copies": matched_copies,
        "missing_promised_carrier": missing,
        "mutation_failing_input": {
            "mutation": "matching_copy_and_proof_sha256_are_present",
            "required_input": (
                "a frozen Evertse-1984 file plus its actual 64-hex SHA-256 "
                "in _proof.md"
            ),
            "would_make_missing_carrier_check_fail": True,
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--d-max", type=int, default=3)
    parser.add_argument("--g-max", type=int, default=3)
    parser.add_argument("--endpoint-m-max", type=int, default=63)
    parser.add_argument("--source-m-cap", type=int, default=1_000_000)
    parser.add_argument("--bridge-w-max", type=int, default=3)
    parser.add_argument("--saturation-hops", type=int, default=6)
    parser.add_argument("--frozen-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (1 <= args.bridge_w_max <= 5):
        raise ValueError("--bridge-w-max must lie in [1,5]")
    if not (1 <= args.saturation_hops <= 64):
        raise ValueError("--saturation-hops must lie in [1,64]")

    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    collisions: dict[tuple[Any, ...], tuple[int, ...]] = {}
    counts: dict[str, int] = {}
    samples: dict[str, Any] = {}

    for width in range(1, args.bridge_w_max + 1):
        chains = generate_chains(
            width,
            args.d_max,
            args.g_max,
            args.endpoint_m_max,
            args.source_m_cap,
        )
        counts[f"W{width}"] = len(chains)
        if chains:
            samples[f"W{width}"] = {
                "word": chains[0].word,
                "mantissas": chains[0].ms,
            }
        for chain in chains:
            validate_chain(chain, failures, collisions, mutations)

    degenerate = [1, 2, -2, -1]
    degenerate_subset = proper_zero_subsum_mitm(degenerate)
    if degenerate_subset is not None:
        mutations["drop_positive_depth_hypotheses"] = {
            "terms": degenerate,
            "zero_subset": degenerate_subset,
            "interpretation": "d=d'=0,m=m'=1,g=1",
        }

    saturation, saturation_mutation = saturation_checks(args.saturation_hops)
    mutations.update(saturation_mutation)
    citation = citation_carriage_audit(args.frozen_root)

    required = {
        "reverse_mersenne_carry",
        "drop_positive_depth_hypotheses",
        "drop_intermediate_depth_from_A",
        "swap_projective_coordinates",
        "omit_endpoint_primes_from_S",
        "v2_x_plus_1_to_v2_x_minus_1",
    }
    missing_mutations = sorted(required - mutations.keys())
    if missing_mutations:
        failures.append(
            {"check": "mutation_coverage", "missing": missing_mutations}
        )
    if not citation["missing_promised_carrier"]:
        failures.append(
            {"check": "citation_carriage_expected_finding", "audit": citation}
        )

    result = {
        "bounds": {
            "d_max": args.d_max,
            "g_max": args.g_max,
            "endpoint_m_max": args.endpoint_m_max,
            "source_m_cap": args.source_m_cap,
            "bridge_w_max": args.bridge_w_max,
            "saturation_hops": args.saturation_hops,
        },
        "arithmetic": "integers and Fraction only",
        "generated_chain_counts": counts,
        "samples": samples,
        "projective_tuples": len(collisions),
        "saturation": saturation,
        "mutation_failing_inputs": mutations,
        "citation_carriage": citation,
        "failures": failures,
        "all_pass": not failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=list) + "\n")

    print("generated_chain_counts:", json.dumps(counts, sort_keys=True))
    print("projective_tuples:", len(collisions))
    for row in saturation:
        print(
            "saturation "
            f"N={row['N']} delta={row['delta']} "
            f"first_depth={row['first_depth']} hops_checked={row['hops_checked']}"
        )
    for name, witness in sorted(mutations.items()):
        print(f"mutation_failing_input {name}: {witness}")
    print("citation_carriage:", json.dumps(citation, sort_keys=True))
    print(
        "PASS L580 reductions and primary-theorem hypothesis shape; "
        "FINDING promised frozen-source hash absent"
        if not failures
        else f"FAIL harness defects={failures}"
    )
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
