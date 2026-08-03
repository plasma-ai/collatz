#!/usr/bin/env python3
"""Exact bounded probes for the FD3 finiteness-upgrade paragraph.

Four probe components, all exact integer/rational arithmetic (no floats in
any assertion):

  1. Inverse-branch composition: forward block map and inverse branch are
     exact mutual inverses on every depth-2/3 block boundary z < 200, both
     signs.
  2. Cylinder transport audit: for every depth-12 admissible code (4,096
     codes), the unique +1 shortcut seed realizes its code, every block hop
     lands on the predicted anchor with strict increase (49,152 hops), and
     every tail cut agrees with the tail code's own cylinder residue
     (45,056 cuts) — the finite shadow of membership transport (A) and
     integrality/positivity (B)/(C).
  3. Bounded survivor search: no z in [1, 10^6] survives 64 plus-lane
     blocks, while the twin fixed point z = 4 survives indefinitely —
     finite ABSENCE evidence only, never used as a proof.
  4. Twin control (D): forward_anchor(4, 2, -1) = 4 exactly — the
     transported strict-growth/distinct-anchor step is false on the twin.

At the pinned parameters (--max-z 1000000 --blocks 64 --code-depth 12,
the defaults) the JSON result must match expected.json byte-for-byte.
Exit 0 = all assertions passed and, at pinned parameters, the output
matches the pin. Expected runtime: under a second (almost every seed in
the survivor search dies within its first block).

This is tier-0 lead evidence about finite identities and finite search
ranges only; the deduction it probes is graded on the entry, and absence
below a bound proves nothing about L528.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent

PINNED = {"max_z": 1_000_000, "blocks": 64, "code_depth": 12}


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def forward_anchor(z: int, d: int, sign: int) -> int:
    """Block-boundary map; sign=+1 is 3x+1, sign=-1 is 3x-1."""
    assert d in (2, 3) and sign in (-1, 1)
    numerator = pow(3, d) * z + sign * (1 << d)
    denominator = 1 << (d + 1)
    assert numerator % denominator == 0
    return numerator // denominator


def inverse_branch(y: int, d: int, sign: int) -> Fraction:
    return Fraction((1 << (d + 1)) * y - sign * (1 << d), pow(3, d))


def parity_residue(bits: tuple[int, ...]) -> int:
    """Unique +1 shortcut seed residue modulo 2^len(bits)."""
    carry = 0
    odd_count = 0
    for t, bit in enumerate(bits):
        assert bit in (0, 1)
        carry = pow(3, bit) * carry + bit * (1 << t)
        odd_count += bit
    modulus = 1 << len(bits)
    return (-carry * pow(pow(3, odd_count), -1, modulus)) % modulus


def shortcut_plus(x: int, bit: int) -> int:
    assert x % 2 == bit
    return (3 * x + 1) // 2 if bit else x // 2


def grammar_bits(depths: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(bit for d in depths for bit in ((1,) * d + (0,)))


def cylinder_transport_audit(code_depth: int) -> dict[str, int]:
    codes = 0
    cuts = 0
    block_hops = 0
    for depths in itertools.product((2, 3), repeat=code_depth):
        bits = grammar_bits(depths)
        seed = parity_residue(bits)
        assert seed > 0 and seed % 2 == 1

        values = [seed]
        x = seed
        for bit in bits:
            x = shortcut_plus(x, bit)
            values.append(x)

        offset = 0
        for j, d in enumerate(depths):
            z = values[offset] + 1
            assert v2(z) == d
            next_offset = offset + d + 1
            z_next = values[next_offset] + 1
            assert z_next == forward_anchor(z, d, +1)
            assert z_next > z
            block_hops += 1

            remaining = bits[next_offset:]
            if remaining:
                tail_modulus = 1 << len(remaining)
                tail_residue = parity_residue(remaining)
                assert values[next_offset] % tail_modulus == tail_residue
                cuts += 1
            offset = next_offset
        codes += 1

    return {"codes": codes, "tail_cuts": cuts, "block_hops": block_hops}


def survival_length(z0: int, sign: int, blocks: int) -> tuple[int, list[int]]:
    z = z0
    anchors = [z]
    for j in range(blocks):
        if z <= 0 or v2(z) not in (2, 3):
            return j, anchors
        d = v2(z)
        z = forward_anchor(z, d, sign)
        anchors.append(z)
    return blocks, anchors


def bounded_search(max_z: int, blocks: int, sign: int) -> dict[str, object]:
    survivors: list[int] = []
    max_prefix = -1
    max_prefix_examples: list[int] = []
    for z in range(1, max_z + 1):
        length, _ = survival_length(z, sign, blocks)
        if length == blocks:
            survivors.append(z)
        if length > max_prefix:
            max_prefix = length
            max_prefix_examples = [z]
        elif length == max_prefix and len(max_prefix_examples) < 20:
            max_prefix_examples.append(z)
    return {
        "sign": sign,
        "searched_z_min": 1,
        "searched_z_max": max_z,
        "required_blocks": blocks,
        "full_survivors": survivors,
        "max_prefix_blocks": max_prefix,
        "first_max_prefix_examples": max_prefix_examples,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-z", type=int, default=PINNED["max_z"])
    parser.add_argument("--blocks", type=int, default=PINNED["blocks"])
    parser.add_argument("--code-depth", type=int, default=PINNED["code_depth"])
    args = parser.parse_args()
    assert args.max_z >= 1 and args.blocks >= 1 and 1 <= args.code_depth <= 16

    # Exact algebra and inverse-branch composition.
    for sign in (-1, 1):
        for d in (2, 3):
            for z in range(1, 200):
                if v2(z) == d:
                    y = forward_anchor(z, d, sign)
                    assert inverse_branch(y, d, sign) == z

    plus_differences = {
        "d=2": "F_+(z)-z=(z+4)/8",
        "d=3": "F_+(z)-z=(11z+8)/16",
    }
    assert forward_anchor(4, 2, -1) == 4
    assert inverse_branch(4, 2, -1) == 4

    result = {
        "scope": {
            "arithmetic": "exact Python integers and fractions",
            "max_z": args.max_z,
            "blocks": args.blocks,
            "code_depth": args.code_depth,
            "warning": "finite evidence only; absence below a bound is not a proof",
        },
        "plus_strictness": plus_differences,
        "cylinder_transport": cylinder_transport_audit(args.code_depth),
        "plus_search": bounded_search(args.max_z, args.blocks, +1),
        "twin_search": bounded_search(args.max_z, args.blocks, -1),
        "twin_control": {
            "z": 4,
            "depth": 2,
            "forward_anchor": forward_anchor(4, 2, -1),
            "inverse_branch": str(inverse_branch(4, 2, -1)),
            "consequence": "the transported strict-growth/distinct-anchor step is false",
        },
    }
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"

    params = {"max_z": args.max_z, "blocks": args.blocks,
              "code_depth": args.code_depth}
    if params == PINNED:
        expected = (HERE / "expected.json").read_bytes()
        if text.encode() != expected:
            print("FD3 exact probe: FAIL (output differs from pinned expected.json)")
            return 1
        print("FD3 exact probe: PASS (all assertions held; output matches "
              "pinned expected.json)")
    else:
        print(text, end="")
        print("FD3 exact probe: PASS (all assertions held; non-pinned "
              "parameters, no expected.json comparison)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
