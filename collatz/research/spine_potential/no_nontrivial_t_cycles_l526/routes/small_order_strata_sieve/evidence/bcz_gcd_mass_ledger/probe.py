#!/usr/bin/env python3
"""Exact bounded H_d/G_d ledger extension for the corner modulus."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from pathlib import Path


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
BUDGET_BITS = A - 74
PREFIX_D = 20_000
# SHA-256 of the computed G_d sequence for d <= PREFIX_D, the rows "d:G_d"
# joined by newlines, as the succinct-identity scan reports it
# (corner_G_sequence_sha256).
PREFIX_DIGEST = "00313813877d8bbe227ddfe321d27d39a77154ab9ae1bb892c1c02b2f7e54218"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-D", type=int, required=True)
    parser.add_argument("--wall-seconds", type=float, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=5000)
    parser.add_argument("--progress", type=Path, required=True)
    args = parser.parse_args()
    assert 1 <= args.max_D <= 100_000
    assert 1 <= args.wall_seconds <= 2400  # plan fence: <= 40 minutes
    assert 1 <= args.checkpoint_every <= args.max_D

    start = time.monotonic()
    deadline = start + args.wall_seconds
    two_minus_one = 1
    three_minus_one = 2
    digest = hashlib.sha256()
    prefix_hasher = hashlib.sha256()
    prefix_digest = None
    g_nontrivial = []
    h_nontrivial = 0
    h_max_bits = 0
    g_max_bits = 0
    h_log_terms = []
    g_log_terms = []
    h_floor = h_ceiling = 0
    g_floor = g_ceiling = 0
    stopped = "range"
    completed = 0

    args.progress.parent.mkdir(parents=True, exist_ok=True)
    with args.progress.open("w", encoding="utf-8") as progress:
        for d in range(1, args.max_D + 1):
            if time.monotonic() >= deadline:
                stopped = "wall-clock"
                break
            if d > 1:
                two_minus_one = 2 * two_minus_one + 1
                three_minus_one = 3 * three_minus_one + 2
            h = math.gcd(two_minus_one, three_minus_one)
            h_max_bits = max(h_max_bits, h.bit_length())
            if h > 1:
                h_nontrivial += 1
                delta_mod_h = (pow(2, A, h) - pow(3, K, h)) % h
                g = math.gcd(h, delta_mod_h)
                h_log_terms.append(math.log2(h))
                h_floor += h.bit_length() - 1
                h_ceiling += h.bit_length()
            else:
                g = 1
            digest.update(f"{d}:{g}".encode())
            if d != args.max_D:
                digest.update(b"\n")
            if d <= PREFIX_D:
                prefix_hasher.update(f"{d}:{g}".encode())
                if d < PREFIX_D:
                    prefix_hasher.update(b"\n")
            # The committed implementation hashes a newline-joined list and
            # hence has no trailing newline at d=20000.
            if d == PREFIX_D:
                prefix_digest = prefix_hasher.hexdigest()
                assert prefix_digest == PREFIX_DIGEST
            if g > 1:
                g_nontrivial.append({"d": d, "G_d": str(g),
                                     "G_d_bits": g.bit_length(),
                                     "H_d_bits": h.bit_length()})
                g_log_terms.append(math.log2(g))
                g_floor += g.bit_length() - 1
                g_ceiling += g.bit_length()
                g_max_bits = max(g_max_bits, g.bit_length())
            completed = d
            if d % args.checkpoint_every == 0:
                row = {
                    "completed_D": d,
                    "elapsed_seconds": time.monotonic() - start,
                    "nontrivial_H_count": h_nontrivial,
                    "nontrivial_G_count": len(g_nontrivial),
                    "H_log2_fsum": math.fsum(h_log_terms),
                    "G_log2_fsum": math.fsum(g_log_terms),
                }
                progress.write(json.dumps(row, sort_keys=True) + "\n")
                progress.flush()

    elapsed = time.monotonic() - start
    # Independent universal ceiling: H_d < 2^d.
    universal_ceiling = completed * (completed + 1) // 2
    assert h_ceiling <= universal_ceiling
    result = {
        "arithmetic": "exact Python integers; binary64 only for displayed log sums",
        "requested_D": args.max_D,
        "completed_D": completed,
        "stop_reason": stopped,
        "wall_seconds_bound": args.wall_seconds,
        "elapsed_seconds": elapsed,
        "corner": {"K": K, "A": A, "budget_bits_A_minus_74": BUDGET_BITS},
        "prefix_20000_digest_expected": PREFIX_DIGEST,
        "prefix_20000_digest_reproduced": prefix_digest,
        "nontrivial_H_count": h_nontrivial,
        "max_H_bits": h_max_bits,
        "H_mass_log2_fsum": math.fsum(h_log_terms),
        "H_mass_certified_interval": [h_floor, h_ceiling],
        "H_mass_ceiling_fraction_of_budget": h_ceiling / BUDGET_BITS,
        "universal_sum_d_ceiling": universal_ceiling,
        "nontrivial_G_count": len(g_nontrivial),
        "max_G_bits": g_max_bits,
        "G_mass_log2_fsum": math.fsum(g_log_terms),
        "G_mass_certified_interval": [g_floor, g_ceiling],
        "G_mass_ceiling_fraction_of_budget": g_ceiling / BUDGET_BITS,
        "nontrivial_G_rows": g_nontrivial,
        "scope": (
            "Order/mass bookkeeping only. Repetitions at multiples are retained. "
            "The H ledger controls distinct-prime radical mass, not prime-power "
            "multiplicity. No carry phase or containment conclusion is tested."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    print("PROBE_OK")


if __name__ == "__main__":
    main()
