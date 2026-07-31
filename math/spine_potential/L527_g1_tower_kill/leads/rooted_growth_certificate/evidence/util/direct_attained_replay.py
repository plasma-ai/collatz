#!/usr/bin/env python3
"""Fresh direct attained-maximum verifier for one proposed witness.

This implementation imports no attack/search code.  It evaluates D3(j)
directly from max_k(3*d_k-2*(k-j)), rather than using a propagated D3 table.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def orbit_with_cycle_tail(n: int, cap: int = 2_000_000) -> tuple[list[int], int]:
    values: list[int] = []
    x = n
    first_one = -1
    for j in range(cap + 1):
        values.append(x)
        if x == 1 and first_one < 0:
            first_one = j
        if first_one >= 0 and j >= first_one + 6:
            return values, first_one
        x = T(x)
    raise AssertionError("orbit cap hit")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--V", type=int, required=True)
    parser.add_argument("--sweep-max", type=int, default=0)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("direct_attained_replay.json"),
    )
    args = parser.parse_args()
    assert args.n > 0 and args.V >= 1

    values, first_one = orbit_with_cycle_tail(args.n)
    depths = [v2(x + 1) for x in values]

    def D3(j: int) -> int:
        return max(
            3 * depths[k] - 2 * (k - j) for k in range(j, len(depths))
        )

    anchors: list[dict[str, object]] = []
    for r in range(first_one + 1):
        d = depths[r]
        if not (d >= 1 and (r == 0 or depths[r - 1] == 0)):
            continue
        e = r + d
        assert e < len(values) and values[e] % 2 == 0
        q = D3(e)
        nval = D3(r)
        attained = [
            k
            for k in range(r, len(depths))
            if 3 * depths[k] - 2 * (k - r) == nval
        ]
        anchors.append(
            {
                "r": r,
                "d": d,
                "Q": q,
                "D3": nval,
                "pd": nval == 3 * d,
                "attained_clocks": attained,
            }
        )

    prefix: list[dict[str, object]] = []
    terminator = None
    for row in anchors:
        if not row["pd"]:
            continue
        if int(row["Q"]) > args.V:
            prefix.append(row)
        else:
            terminator = row
            break
    bits = args.n.bit_length()
    post = [row for row in prefix if int(row["r"]) >= bits]
    assert len(post) >= 2
    sweep: dict[str, int] = {}
    for threshold in range(1, args.sweep_max + 1):
        swept_prefix = []
        for row in anchors:
            if not row["pd"]:
                continue
            if int(row["Q"]) > threshold:
                swept_prefix.append(row)
            else:
                break
        sweep[str(threshold)] = sum(
            int(row["r"]) >= bits for row in swept_prefix
        )
    payload = {
        "status": "PASS",
        "implementation": "direct attained maximum; no search-code imports",
        "n": args.n,
        "V": args.V,
        "bitlength": bits,
        "convergence_clock": first_one,
        "compliant_pd_prefix": prefix,
        "post_tape": post,
        "terminator": terminator,
        "sweep_post_tape_k": sweep,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"n={args.n}",
        f"V={args.V}",
        f"bits={bits}",
        "post=" + str([(r["r"], r["d"], r["Q"]) for r in post]),
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
