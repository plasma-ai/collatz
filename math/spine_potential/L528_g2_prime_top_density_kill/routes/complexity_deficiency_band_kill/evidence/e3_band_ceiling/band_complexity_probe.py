#!/usr/bin/env python3
"""Exact finite audit of the greedy-band ceiling normal form.

The general cubic bound is proved in band_complexity_proof.md.  This driver
audits its exact c=2 calibration without floating point.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

BLOCKS = 24_000
PREFIX = 74
PINS = {8: 9, 16: 26, 24: 56, 32: 91}
RATIONAL_LADDER = ((1, 2), (1, 1), (21, 20), (11, 10), (3, 2), (2, 1))


def below_target(s: int, j: int, p: int = 2, q: int = 1) -> bool:
    """s < f(j), equivalently rho_j < (p/q) log2(j+2), exactly."""
    # D=j+s, E=j and rho=log2(3^D/2^(D+E)).
    d = j + s
    return 3 ** (d * q) < 2 ** ((d + j) * q) * (j + 2) ** p


def increment_small(j: int, p: int, q: int) -> bool:
    """Delta tau_j < log2(9/8), exactly."""
    return 8**q * (j + 3) ** p < 9**q * (j + 2) ** p


def generate(
    reverse: bool = False,
    *,
    p: int = 2,
    q: int = 1,
    blocks: int = BLOCKS,
    forced_prefix: int | None = PREFIX,
) -> tuple[list[int], list[int], int]:
    depths: list[int] = []
    extras = [0]
    s = 0
    crossing = None
    if forced_prefix is None:
        j0 = next(j for j in range(blocks) if increment_small(j, p, q))
    else:
        j0 = forced_prefix
    for j in range(blocks):
        if crossing is None and (j < j0 or below_target(s, j, p, q)):
            depth = 2
        else:
            if crossing is None:
                crossing = j
            below = below_target(s, j, p, q)
            depth = (1 if below else 2) if reverse else (2 if below else 1)
        depths.append(depth)
        s += depth - 1
        extras.append(s)
    if crossing is None:
        raise AssertionError(f"no crossing for c={p}/{q}")
    return depths, extras, crossing


def parity(depths: list[int]) -> bytes:
    return bytes(bit for d in depths for bit in ([1] * d + [0]))


def pcount(word: bytes, n: int) -> int:
    return len({word[i : i + n] for i in range(len(word) - n + 1)})


def normal_form_checks(
    extras: list[int], crossing: int, p: int = 2, q: int = 1
) -> int:
    """Check ceil f(j)=s_{j+1} via its two exact defining inequalities."""
    checked = 0
    for j in range(crossing, len(extras) - 1):
        a = extras[j + 1]
        # a-1 < f(j) <= a.  The first comparison is strict and the
        # second is the negation of strict a < f(j).
        if not below_target(a - 1, j, p, q):
            raise AssertionError(f"lower ceiling bracket failed at j={j}")
        if below_target(a, j, p, q):
            raise AssertionError(f"upper ceiling bracket failed at j={j}")
        checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()

    # Exact regime-entry and increment certificates.
    if not 9**73 < 8**73 * 75**2:
        raise AssertionError("j=73 crossing certificate")
    if not 9**74 > 8**74 * 76**2:
        raise AssertionError("j=74 crossing certificate")
    if not 8 * 77**2 < 9 * 76**2:
        raise AssertionError("maximum target increment is not below alpha")

    depths, extras, crossing = generate()
    if crossing != PREFIX:
        raise AssertionError(f"c=2 crossing {crossing} != {PREFIX}")
    brackets = normal_form_checks(extras, crossing)
    word = parity(depths)
    counts = {n: pcount(word, n) for n in PINS}
    if counts != PINS:
        raise AssertionError(f"factor pins {counts} != {PINS}")

    # Morphism reconstruction control.
    rebuilt = bytearray()
    for d in depths:
        rebuilt.extend(b"\x01" * d)
        rebuilt.append(0)
    if bytes(rebuilt) != word:
        raise AssertionError("parity morphism reconstruction")

    # Mutation: reverse the post-prefix greedy decision.  It must violate the
    # ceiling normal form at a definite finite index.
    _, mutant_extras, mutant_crossing = generate(reverse=True)
    mutant_first_failure = None
    for j in range(mutant_crossing, BLOCKS):
        a = mutant_extras[j + 1]
        if not below_target(a - 1, j) or below_target(a, j):
            mutant_first_failure = j
            break
    if mutant_first_failure is None:
        raise AssertionError("reverse-greedy mutation escaped")

    ladder = []
    for p, q in RATIONAL_LADDER:
        _, xs, cross = generate(
            p=p, q=q, blocks=3000, forced_prefix=None
        )
        nchecks = normal_form_checks(xs, cross, p, q)
        ladder.append(
            {
                "c": f"{p}/{q}",
                "crossing": cross,
                "ceiling_brackets_checked": nchecks,
            }
        )

    result = {
        "arithmetic": "exact Python integers; no floating point",
        "c": 2,
        "blocks": BLOCKS,
        "parity_length": len(word),
        "ceiling_normal_form_brackets_checked": brackets,
        "factor_complexity": {str(k): v for k, v in counts.items()},
        "entry_certificates": {
            "j73_below": True,
            "j74_above": True,
            "increment_bound_from_j74": True,
        },
        "rational_c_ladder": ladder,
        "mutation": {
            "kind": "reverse every post-prefix greedy decision",
            "first_ceiling_bracket_failure": mutant_first_failure,
            "detected": True,
        },
        "scope": (
            "Finite exact audit of the c=2 normal form and pinned counts, "
            "plus six rational-c normal-form calibrations. The all-real-c "
            "cubic theorem is the separate elementary proof."
        ),
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    destination = args.output_dir / "results.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        f"PASS greedy-band normal form: {brackets} exact brackets, "
        f"p={counts}, mutation failed first at {mutant_first_failure}; "
        f"output {destination}"
    )


if __name__ == "__main__":
    main()
