#!/usr/bin/env python3
"""Independent orbit-side check of the gap-one ``v=(x-1)/6`` ledger.

The reduced coordinate is used only as an obstruction diagnostic in the T16
record: it exposes exact same-letter run valuations but does not prove the
forecast-site nonstabilization statement.  Exact integer arithmetic throughout.
"""

from __future__ import annotations

import argparse
import json
import random
from itertools import product
from pathlib import Path


def word_of(depths: list[int]) -> list[int]:
    return [bit for d in depths for bit in ([1] * d + [0])]


def realizes(seed: int, word: list[int]) -> bool:
    x = seed
    for bit in word:
        if x % 2 != bit:
            return False
        x = (3 * x + 1) // 2 if bit else x // 2
    return True


def residue_by_search(word: list[int]) -> int:
    hits = [r for r in range(1 << len(word)) if realizes(r, word)]
    assert len(hits) == 1
    return hits[0]


def ordinary_ledger(depths: list[int], width: int) -> int:
    modulus = 1 << width
    n_clock = d_clock = 0
    raw = 1
    for d in depths:
        p = n_clock + d
        d_clock += d
        if p < width:
            raw += (1 << p) * pow(3**d_clock, -1, modulus)
        n_clock += d + 1
    return (-raw) % modulus


def valuation2(n: int) -> int:
    n = abs(n)
    assert n
    return (n & -n).bit_length() - 1


def reduced_ledger(depths: list[int], width: int, mutation: str | None = None) -> int:
    """v_0=-sum_{d_j=2}2^{N_j}3^{-D_{j+1}} modulo 2^width."""
    modulus = 1 << width
    n_clock = d_clock = acc = 0
    for d in depths:
        pos = n_clock + (d if mutation == "deposit_at_gap" else 0)
        d_clock += d
        use = d == 2 or mutation == "deposit_every_block"
        if use and pos < width:
            acc += (1 << pos) * pow(3**d_clock, -1, modulus)
        n_clock += d + 1
    return (-acc) % modulus


def shifted_anchor(depths: list[int]) -> tuple[int, list[int], int]:
    """Anchor after block zero; final block certifies an odd terminal anchor."""
    word = word_of(depths)
    seed = (residue_by_search(word) if len(word) <= 20
            else ordinary_ledger(depths, len(word)))
    x = seed
    for bit in word_of(depths[:1]):
        x = (3 * x + 1) // 2 if bit else x // 2
    assert x % 6 == 1
    shifted = depths[1:-1]
    return x, shifted, sum(d + 1 for d in shifted)


def anchors(depths: list[int]) -> dict[int, int]:
    word = word_of(depths)
    x = ordinary_ledger(depths, len(word))
    out: dict[int, int] = {}
    for j, d in enumerate(depths):
        if j:
            assert x % 6 == 1
            out[j] = (x - 1) // 6
        for bit in [1] * d + [0]:
            assert x % 2 == bit
            x = (3 * x + 1) // 2 if bit else x // 2
    return out


def run(run_stamp: str) -> dict[str, object]:
    ledger_words = 0
    mutation_witness = {"deposit_every_block": False, "deposit_at_gap": False,
                        "depth1_price_plus_one": False,
                        "depth2_price_plus_one": False}
    for blocks in range(3, 8):
        for tup in product((1, 2), repeat=blocks):
            depths = list(tup)
            if len(word_of(depths)) > 20:
                continue
            x, shifted, width = shifted_anchor(depths)
            target = ((x - 1) // 6) % (1 << width)
            assert reduced_ledger(shifted, width) == target
            for mutation in ("deposit_every_block", "deposit_at_gap"):
                mutation_witness[mutation] |= (
                    reduced_ledger(shifted, width, mutation) != target
                )
            ledger_words += 1

    rng = random.Random(20260801)
    run_checks = 0
    for _ in range(80):
        depths = [rng.choice((1, 2)) for _ in range(26)]
        values = anchors(depths)
        for j, v in sorted(values.items()):
            d = depths[j]
            if depths[j - 1] == d:
                continue
            length = 1
            while j + length < len(depths) and depths[j + length] == d:
                length += 1
            if j + length == len(depths):
                continue
            got = valuation2(v) if d == 1 else valuation2(v + 1)
            expected = 2 * length if d == 1 else 3 * length
            assert got == expected
            key = "depth1_price_plus_one" if d == 1 else "depth2_price_plus_one"
            mutation_witness[key] |= got != expected + 1
            run_checks += 1
    assert all(mutation_witness.values()), mutation_witness
    return {
        "status": "PASS",
        "run_stamp": run_stamp,
        "scope": "finite exact obstruction diagnostic; no nonstabilization theorem",
        "reduced_ledger_words": ledger_words,
        "maximal_run_checks": run_checks,
        "mutations": mutation_witness,
        "displayed_maps": {
            "depth_1": "v -> 3v/4 on v == 0 (mod 4)",
            "depth_2": "v -> (9v+1)/8 on v == 7 (mod 8)",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("v_ledger_output.json"))
    parser.add_argument("--run-stamp", default="unstamped")
    args = parser.parse_args()
    report = run(args.run_stamp)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"[{args.run_stamp}] V-LEDGER CHECK PASS: "
          f"words={report['reduced_ledger_words']} runs={report['maximal_run_checks']} "
          f"teeth={sum(report['mutations'].values())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
