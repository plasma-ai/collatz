#!/usr/bin/env python3
"""Independent reverse-word audit of the power-of-two completions.

This checker imports no code from ``main.py``.  It reads the primary
``results.json``, reconstructs each seed by reversing its parity word from the
reported terminal power of two, checks every reverse division by 3, verifies
the reported digest, and then replays the word forward.

The optional positional argument is the directory containing ``results.json``.
It defaults to ``output`` beside this script and writes
``independent_results.json`` there.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def need(condition: bool, tag: str) -> None:
    if not condition:
        raise AssertionError(tag)


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def digest(n: int) -> str:
    raw = n.to_bytes(max(1, (n.bit_length() + 7) // 8), "big")
    return hashlib.sha256(raw).hexdigest()


def word(depths: list[int]) -> list[int]:
    out: list[int] = []
    for d in depths:
        out.extend([1] * d)
        out.append(0)
    return out


def reverse_from_power(bits: list[int], exponent: int) -> int:
    x = 1 << exponent
    for bit in reversed(bits):
        if bit == 0:
            x *= 2
        else:
            need((2 * x - 1) % 3 == 0, "reverse-odd-divisibility")
            x = (2 * x - 1) // 3
            need(x & 1 == 1, "reverse-odd-parity")
    return x


def v2(n: int) -> int:
    need(n > 0, "v2-domain")
    return (n & -n).bit_length() - 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    source = json.loads((args.output_dir / "results.json").read_text())
    rows = source["convergent_prefix_completions"]["records"]
    checked = []
    full_clearance_replays = 0

    for row in rows:
        bits = word(row["depths"])
        need(len(bits) == row["word_length"], "word-length")
        need(sum(bits) == row["odd_steps"], "word-odd-count")
        seed = reverse_from_power(bits, row["terminal_exponent"])
        need(seed.bit_length() == row["seed_bits"], "seed-bits")
        need(digest(seed) == row["seed_sha256_be"], "seed-digest")
        if row["seed_hex_if_compact"] is not None:
            need(hex(seed) == row["seed_hex_if_compact"], "seed-hex")

        x = seed
        for bit in bits:
            need((x & 1) == bit, "forward-word")
            x = step(x)
        need(x == 1 << row["terminal_exponent"], "forward-endpoint")

        # For the bounded-exponent records, follow the full orbit to 1 and
        # recompute D3 at each scheduled exit directly from the depth trace.
        if row["terminal_exponent"] <= 2000:
            xs = [seed]
            while xs[-1] != 1:
                xs.append(step(xs[-1]))
            for _ in range(12):
                xs.append(step(xs[-1]))
            depth_trace = [v2(value + 1) for value in xs]
            positions = [0]
            for d in row["depths"][:-1]:
                positions.append(positions[-1] + d + 1)
            qs = []
            for i in range(row["hops"]):
                exit_time = positions[i] + row["depths"][i]
                qs.append(
                    max(
                        3 * depth_trace[exit_time + h] - 2 * h
                        for h in range(len(depth_trace) - exit_time)
                    )
                )
            need(qs == row["actual_clearances"], "full-clearance-replay")
            full_clearance_replays += 1

        checked.append(
            {
                "hops": row["hops"],
                "height_variant": row["height_variant"],
                "seed_bits": seed.bit_length(),
                "seed_sha256_be": digest(seed),
            }
        )

    need(len(checked) == 10, "record-count")
    need(full_clearance_replays == 6, "full-clearance-replay-count")
    result = {
        "stamp": "aggregate_clearance_evidence",
        "status": "PASS",
        "method": "independent reverse parity-word reconstruction",
        "records_checked": len(checked),
        "full_orbit_clearance_replays": full_clearance_replays,
        "records": checked,
    }
    path = args.output_dir / "independent_results.json"
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "PASS independent reverse completion audit: "
        f"records={len(checked)}, full-clearance-replays={full_clearance_replays}; "
        f"WROTE {path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
