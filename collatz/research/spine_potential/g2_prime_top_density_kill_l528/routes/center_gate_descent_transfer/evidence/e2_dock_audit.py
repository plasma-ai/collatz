#!/usr/bin/env python3
"""Independent small-domain audit of the positive dock census."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


MOD = 7153


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(n)
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--n-min", type=int, required=True)
    parser.add_argument("--n-max", type=int, required=True)
    parser.add_argument("--horizon", type=int, required=True)
    parser.add_argument("--path-cap", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if (
        args.seed_limit,
        args.n_min,
        args.n_max,
        args.horizon,
    ) != (1 << 16, 64, 128, 38):
        parser.error("registered audit domain mismatch")

    raw = [0] * MOD
    dedup = [0] * MOD
    seen_by_n = {n: set() for n in range(args.n_min, args.n_max + 1)}
    ledger_failures = []
    pd_failures = []
    raw_events = dedup_events = prefixes = 0
    max_preperiod = 0

    for seed in range(1, args.seed_limit, 2):
        states = [seed]
        while states[-1] not in (1, 2):
            if len(states) > args.path_cap:
                raise RuntimeError(f"path cap hit at seed {seed}")
            states.append(step(states[-1]))
        entry = len(states) - 1
        max_preperiod = max(max_preperiod, entry)
        terminal_d3 = 3 if states[-1] == 1 else 1
        d3 = [0] * len(states)
        d3[-1] = terminal_d3
        for j in range(entry - 1, -1, -1):
            d3[j] = max(3 * v2(states[j] + 1), d3[j + 1] - 2)

        # Independent absolute-score suffix recurrence.
        suffix = [0] * len(states)
        suffix[-1] = terminal_d3 - 2 * entry
        for j in range(entry - 1, -1, -1):
            suffix[j] = max(3 * v2(states[j] + 1) - 2 * j, suffix[j + 1])
        for j in range(entry + 1):
            if d3[j] != suffix[j] + 2 * j:
                pd_failures.append((seed, j, d3[j], suffix[j] + 2 * j))

        good = [
            d3[j] == 3 * v2(states[j] + 1) and v2(states[j] + 1) <= 2
            for j in range(entry)
        ]
        good_prefix = [0]
        for flag in good:
            good_prefix.append(good_prefix[-1] + int(flag))

        ones = 0
        carry = 0
        for n in range(min(entry, args.n_max + 1)):
            prefixes += 1
            lhs = pow(2, n, MOD) * (states[n] % MOD) % MOD
            rhs = (pow(3, ones, MOD) * (seed % MOD) + carry) % MOD
            if lhs != rhs:
                ledger_failures.append((seed, n, lhs, rhs))
            if n >= args.n_min:
                right = min(entry, n + args.horizon + 1)
                has_good = good_prefix[right] > good_prefix[n]
                tame = 3**ones <= 2 ** (n + 2)
                if has_good and tame:
                    raw_events += 1
                    raw[carry] += 1
                    if states[n] not in seen_by_n[n]:
                        seen_by_n[n].add(states[n])
                        dedup_events += 1
                        dedup[carry] += 1
            if states[n] & 1:
                carry = (3 * carry + pow(2, n, MOD)) % MOD
                ones += 1

    result = {
        "probe": "independent Python audit of E2 dock",
        "domain": {
            "odd_seed_upper_exclusive": args.seed_limit,
            "N_min": args.n_min,
            "N_max": args.n_max,
            "horizon": args.horizon,
            "path_cap": args.path_cap,
        },
        "prefixes_checked": prefixes,
        "max_preperiod": max_preperiod,
        "ledger_failures": ledger_failures,
        "pd_recurrence_disagreements": pd_failures,
        "raw_events": raw_events,
        "dedup_events": dedup_events,
        "raw_occupancy": sum(bool(x) for x in raw),
        "dedup_occupancy": sum(bool(x) for x in dedup),
        "dedup_counts": dedup,
        "audit_pass": not ledger_failures and not pd_failures,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"prefixes_checked={prefixes}")
    print(f"max_preperiod={max_preperiod}")
    print(f"ledger_failures={len(ledger_failures)}")
    print(f"pd_recurrence_disagreements={len(pd_failures)}")
    print(f"raw_events={raw_events}, occupancy={result['raw_occupancy']}")
    print(
        f"dedup_events={dedup_events}, "
        f"occupancy={result['dedup_occupancy']}"
    )
    print(f"audit_pass={result['audit_pass']}")
    return 0 if result["audit_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
