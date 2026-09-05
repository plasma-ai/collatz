#!/usr/bin/env python3
"""Independent streaming two-pass D3 verifier for one proposed witness."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--V", type=int, required=True)
    parser.add_argument("--sweep-max", type=int, default=0)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("streaming_witness_replay.json"),
    )
    args = parser.parse_args()
    assert args.n > 0 and args.V >= 1

    depths: list[int] = []
    x = args.n
    for clock in range(2_000_001):
        depths.append(v2(x + 1))
        if x == 1:
            convergence = clock
            break
        x = T(x)
    else:
        raise AssertionError("orbit cap hit")

    D3 = [0] * len(depths)
    D3[-1] = 3
    for j in range(len(depths) - 2, -1, -1):
        D3[j] = max(3 * depths[j], D3[j + 1] - 2)

    anchors: list[dict[str, object]] = []
    j = 0
    while j < len(depths):
        if depths[j] == 0:
            j += 1
            continue
        r = j
        d = depths[r]
        for i in range(1, d):
            assert r + i < len(depths) and depths[r + i] == d - i
        e = r + d
        q = D3[e] if e < len(D3) else 1
        row = {
            "r": r,
            "d": d,
            "Q": q,
            "D3": D3[r],
            "pd": D3[r] == 3 * d,
        }
        assert row["D3"] == max(3 * d, q - 2 * d)
        assert row["pd"] == (q <= 5 * d)
        anchors.append(row)
        j = e + 1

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
        "implementation": "streaming forward depths plus backward D3 recurrence",
        "n": args.n,
        "V": args.V,
        "bitlength": bits,
        "convergence_clock": convergence,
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
