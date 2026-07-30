#!/usr/bin/env python3
"""Toy exact port of Angeltveit's shared-low-bit recursion.

Source of the state recurrence: V. Angeltveit, "An improved algorithm for
checking the Collatz conjecture for all n < 2^N", arXiv:2602.10466 (2026),
Algorithm 2.  This port intentionally uses only the descent sieve.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
from pathlib import Path


def T(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def stack_bytes(stack: list[tuple[int, int, int, int]]) -> int:
    # An exact accounting of Python containers currently retained by this
    # explicit stack (not allocator/RSS overhead).
    return sys.getsizeof(stack) + sum(
        sys.getsizeof(state) + sum(sys.getsizeof(x) for x in state)
        for state in stack
    )


def classify(N: int, deadline: float) -> tuple[bytearray, dict[str, int | float]]:
    """Return 1 for classes with no descent in their first N steps."""
    domain = 1 << (N - 2)  # n == 3 mod 4 below 2^N
    active = bytearray(b"\x01") * domain
    stack = [(3, 8, 2, 2)]
    nodes = branches = pruned_nodes = weighted_pruned = leaves = 0
    max_stack = len(stack)
    max_stack_bytes = stack_bytes(stack)
    t0 = time.monotonic()
    while stack:
        if nodes & ((1 << 16) - 1) == 0 and time.monotonic() > deadline:
            raise TimeoutError(f"N={N}, nodes={nodes}")
        n0, m, k, f = stack.pop()
        nodes += 1
        assert 0 <= n0 < (1 << k) and n0 % 4 == 3
        if m < n0:
            pruned_nodes += 1
            count = 1 << (N - k)
            base = (n0 - 3) >> 2
            stride = 1 << (k - 2)
            active[base::stride] = b"\x00" * count
            weighted_pruned += count
            continue
        if k == N:
            leaves += 1
            continue
        power3 = 3**f
        bit = 1 << k
        if m % 2 == 0:
            low = (n0, m // 2, k + 1, f)
            numerator = 3 * (m + power3) + 1
            assert numerator % 2 == 0
            high = (n0 + bit, numerator // 2, k + 1, f + 1)
        else:
            numerator = 3 * m + 1
            assert numerator % 2 == 0
            low = (n0, numerator // 2, k + 1, f + 1)
            assert (m + power3) % 2 == 0
            high = (n0 + bit, (m + power3) // 2, k + 1, f)
        # LIFO order is deterministic and keeps the DFS frontier O(N).
        stack.append(high)
        stack.append(low)
        branches += 1
        if len(stack) > max_stack:
            max_stack = len(stack)
            max_stack_bytes = max(max_stack_bytes, stack_bytes(stack))
    dp_seconds = time.monotonic() - t0
    survivors = sum(active)
    assert weighted_pruned + survivors == domain
    assert survivors == leaves
    return active, {
        "N": N,
        "domain": domain,
        "dp_nodes": nodes,
        "dp_branch_nodes": branches,
        "dp_pruned_nodes": pruned_nodes,
        "weighted_pruned_inputs": weighted_pruned,
        "survivors": survivors,
        "max_stack_states": max_stack,
        "max_stack_retained_bytes": max_stack_bytes,
        "dp_seconds": dp_seconds,
    }


def validate_direct(
    N: int, active: bytearray, deadline: float
) -> dict[str, int | float]:
    t0 = time.monotonic()
    mismatches = 0
    first_mismatches = []
    steps = 0
    survivor_sum_mod_2_64 = 0
    survivor_xor = 0
    direct_survivors = 0
    for idx in range(len(active)):
        if idx & ((1 << 16) - 1) == 0 and time.monotonic() > deadline:
            raise TimeoutError(f"N={N}, direct inputs={idx}")
        n = 3 + 4 * idx
        m = n
        descended = False
        for _ in range(N):
            m = T(m)
            steps += 1
            if m < n:
                descended = True
                break
        expected = 0 if descended else 1
        if active[idx] != expected:
            mismatches += 1
            if len(first_mismatches) < 10:
                first_mismatches.append((n, int(active[idx]), expected, m))
        if expected:
            direct_survivors += 1
            survivor_sum_mod_2_64 = (survivor_sum_mod_2_64 + n) & ((1 << 64) - 1)
            survivor_xor ^= n
    return {
        "direct_steps": steps,
        "direct_survivors": direct_survivors,
        "mismatches": mismatches,
        "first_mismatches": first_mismatches,
        "survivor_sum_mod_2_64": survivor_sum_mod_2_64,
        "survivor_xor": survivor_xor,
        "direct_seconds": time.monotonic() - t0,
    }


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--Ns", default="20,22,24")
    ap.add_argument("--timeout-seconds", type=int, default=300)
    ap.add_argument("--out", type=Path, default=Path("."))
    args = ap.parse_args()
    Ns = [int(x) for x in args.Ns.split(",") if x]
    if not Ns or any(N < 8 or N > 26 for N in Ns):
        raise SystemExit("bounded N range refused")
    args.out.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + args.timeout_seconds
    rows = []
    for N in Ns:
        active, dp = classify(N, deadline)
        direct = validate_direct(N, active, deadline)
        row = {**dp, **direct}
        row["states_per_input"] = row["dp_nodes"] / row["domain"]
        row["direct_steps_per_input"] = row["direct_steps"] / row["domain"]
        rows.append(row)
        assert row["survivors"] == row["direct_survivors"]
        assert row["mismatches"] == 0

    csv_path = args.out / "scaling.csv"
    flat_fields = [k for k in rows[0] if k != "first_mismatches"]
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=flat_fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row[k] for k in flat_fields})
    result = {
        "source": "https://arxiv.org/abs/2602.10466, Algorithm 2",
        "scope": "n == 3 mod 4, descent sieve only, first N modified-Collatz steps",
        "timeout_seconds": args.timeout_seconds,
        "rows": rows,
    }
    result_path = args.out / "result.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")
    report = args.out / "REPORT.md"
    report.write_text(
        "# P5 report — shared-prefix census mini-port\n\n"
        "Source: V. Angeltveit, arXiv:2602.10466 (2026), Algorithm 2.  The "
        "state recurrence is transcribed in `miniport.py`; only descent pruning "
        "is enabled.\n\n"
        + "\n".join(
            f"- N={r['N']}: inputs={r['domain']}, states={r['dp_nodes']}, "
            f"survivors={r['survivors']}, direct T-steps={r['direct_steps']}, "
            f"mismatches={r['mismatches']}, DP={r['dp_seconds']:.4f}s, "
            f"direct={r['direct_seconds']:.4f}s, max DFS stack="
            f"{r['max_stack_states']} states/{r['max_stack_retained_bytes']} bytes."
            for r in rows
        )
        + "\n\nEvery input in each bounded domain was compared, not sampled.  "
        "The measured memory is the exact retained size of the explicit Python "
        "DFS stack, excluding interpreter allocator overhead and the validation "
        "bitmask.  This is a design datum, not a corner-window certificate.\n"
    )
    sums = args.out / "SHA256SUMS"
    paths = [Path(__file__), csv_path, result_path, report]
    sums.write_text("".join(f"{digest(x)}  {x.name}\n" for x in paths))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
