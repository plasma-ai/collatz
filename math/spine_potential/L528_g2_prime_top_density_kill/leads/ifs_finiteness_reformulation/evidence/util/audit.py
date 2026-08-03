#!/usr/bin/env python3
"""Independent verifier for probe.py's emitted prefix certificate.

This file deliberately does not import probe.py.  It reconstructs each cylinder
from the finite deposit ledger rather than from probe.py's congruence-lift or
closed-form-C routines, then checks the forward hops directly.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import time
from pathlib import Path


def v3(n: int) -> int:
    if n == 0:
        raise ValueError("v3(0)")
    out = 0
    while n % 3 == 0:
        out += 1
        n //= 3
    return out


def count_interval(residue: int, modulus: int, lo: int, hi: int) -> int:
    first = max(0, -((-(lo - residue)) // modulus))
    last = (hi - residue) // modulus
    return max(0, last - first + 1)


def ledger_residue(bits: int, depth: int) -> tuple[int, int, int, list[int]]:
    ds = [2 + ((bits >> shift) & 1) for shift in range(depth - 1, -1, -1)]
    P = sum(d + 1 for d in ds)
    modulus = 1 << P
    P_before = 0
    D = 0
    residue = 0
    for d in ds:
        D += d
        # z_0 = -sum 2^(P_before+d)/3^D + tail, modulo 2^P.
        residue -= (1 << (P_before + d)) * pow(3**D, -1, modulus)
        P_before += d + 1
    return residue % modulus, P, D, ds


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", type=Path, required=True)
    ap.add_argument("--lower", type=int, required=True)
    ap.add_argument("--upper", type=int, required=True)
    ap.add_argument("--expected-sha256", required=True)
    ap.add_argument("--expected-leaves", type=int, required=True)
    ap.add_argument("--expected-max-depth", type=int, required=True)
    ap.add_argument("--max-rows", type=int, required=True)
    ap.add_argument("--timeout-seconds", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    deadline = time.monotonic() + args.timeout_seconds
    digest = hashlib.sha256()
    cursor = 0
    rows = 0
    three_adic_checks = 0
    forward_hops = 0

    with gzip.open(args.certificate, "rt", encoding="utf-8") as fh:
        for line in fh:
            if time.monotonic() >= deadline:
                raise TimeoutError("audit timeout")
            rows += 1
            if rows > args.max_rows:
                raise RuntimeError("audit row ceiling reached")
            digest.update(line.encode())
            row = json.loads(line)
            bits = int(row["bits"])
            depth = int(row["depth"])
            residue, P, D, ds = ledger_residue(bits, depth)
            assert (P, D, residue) == (
                int(row["P"]),
                int(row["D"]),
                int(row["residue"]),
            )
            assert count_interval(residue, 1 << P, args.lower, args.upper) == 0

            # Direct forward recurrence, independent of the constructor state.
            z = residue
            for j, d in enumerate(ds):
                assert z % (1 << d) == 0
                assert z % (1 << (d + 1)) != 0
                z_next_num = (3**d) * z + (1 << d)
                assert z_next_num % (1 << (d + 1)) == 0
                z_next = z_next_num // (1 << (d + 1))
                if j >= 1:
                    assert z % 3 != 0
                    assert v3(2 * z_next - 1) == d
                    three_adic_checks += 1
                z = z_next
                forward_hops += 1
            assert z == int(row["tail_at_residue"])

            start = bits << (args.expected_max_depth - depth)
            end = (bits + 1) << (args.expected_max_depth - depth)
            assert start == cursor
            cursor = end

    result = {
        "status": "PASS",
        "rows": rows,
        "expected_rows": args.expected_leaves,
        "sha256_uncompressed_jsonl": digest.hexdigest(),
        "expected_sha256": args.expected_sha256,
        "prefix_units": cursor,
        "expected_prefix_units": 1 << args.expected_max_depth,
        "forward_hops_checked": forward_hops,
        "three_adic_exact_valuation_checks": three_adic_checks,
        "method": "independent finite deposit ledger plus direct forward hops",
    }
    assert rows == args.expected_leaves
    assert digest.hexdigest() == args.expected_sha256
    assert cursor == 1 << args.expected_max_depth
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

