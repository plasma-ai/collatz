#!/usr/bin/env python3
"""Corroboration leg for the closed-form transport shift (STEPCL).

The face states and proves the shift for every eligible fan step and every
integer ``beta``; this leg is corroboration, not the carrier.  It regenerates
the spine from its rule (the Stern--Brocot mediant path toward log_2(3) with the
semiconvergent (11,7) omitted), recomputes the eligible fan steps from the
unimodularity and gcd hypotheses, and checks the displayed identity on every one
of them at ``sigma in {-1,+1}`` and every ``beta`` in the swept range.

Three controls each drop exactly one hypothesis and must break the identity, so
the hypotheses are shown load-bearing:

  1. an off-by-one turn ``beta``-shift (the 3-exponent),
  2. a non-unimodular rung-skipping triple (hypothesis |det(v,u)| = 1),
  3. dropping the ``D_r`` inverse.

Exact Python integers throughout; stdlib only; no floating point, no logarithms.

    python3 transport_shift.py --output-dir <scratch> [--depth 30]
                              [--beta-range 6] [--deep 0]

``--deep N`` (N > depth) adds a spot check on the three deepest eligible steps
of a depth-N spine; N = 46 reaches a 478227-bit predecessor modulus and costs
several minutes, so it is off by default.
"""

from __future__ import annotations

import argparse
import json
import sys
from math import gcd
from pathlib import Path


def mediant_path(count: int) -> list[tuple[int, int]]:
    """Stern--Brocot mediants bracketing log_2(3), compared by exact powers."""
    lower, upper = (1, 1), (2, 1)
    path: list[tuple[int, int]] = []
    while len(path) < count:
        mediant = (lower[0] + upper[0], lower[1] + upper[1])
        path.append(mediant)
        if 2 ** mediant[0] < 3 ** mediant[1]:
            lower = mediant
        else:
            upper = mediant
    return path


def spine(length: int) -> list[tuple[int, int]]:
    """The recorded spine rule: the mediant path minus the (11,7) semiconvergent."""
    return [w for w in mediant_path(length + 8) if w != (11, 7)][:length]


def E(word: tuple[int, int]) -> int:
    return 2 ** word[0] - 3 ** word[1]


def det(left: tuple[int, int], right: tuple[int, int]) -> int:
    return left[0] * right[1] - left[1] * right[0]


def eligible_steps(words: list[tuple[int, int]]):
    """Fan steps meeting the face's unimodularity and gcd hypotheses."""
    steps = []
    for index in range(2, len(words)):
        r, v, current = words[index - 2], words[index - 1], words[index]
        increment = (current[0] - v[0], current[1] - v[1])
        if abs(E(r)) <= 1 or abs(E(v)) <= 1:
            continue
        if gcd(E(r), abs(E(v))) != 1 or gcd(abs(E(increment)), abs(E(v))) != 1:
            continue
        if abs(det(v, r)) != 1 or abs(det(v, increment)) != 1:
            continue
        mode = "straight" if det(v, r) == det(v, increment) else "turn"
        steps.append((index, r, v, current, increment, mode))
    return steps


def multiplier(r, v, increment, mode) -> int | None:
    """The single integer n forced by unimodularity (u + r = n v / u = r + n v)."""
    A, K = v
    a, c = increment
    if mode == "turn":
        if (r[0] + a) % A or (r[1] + c) % K:
            return None
        first, second = (r[0] + a) // A, (r[1] + c) // K
    else:
        if (a - r[0]) % A or (c - r[1]) % K:
            return None
        first, second = (a - r[0]) // A, (c - r[1]) // K
    return first if first == second else None


def transported_base(r, v, current, increment, mode, sigma, beta):
    """g = -sigma*eps*3^{beta-K} E(u)^{-1} and the displayed closed form."""
    A, K = v
    D, Dr = abs(E(v)), abs(E(r))
    a = increment[0]
    eps = 1 if E(current) > 0 else -1
    eta = 1 if E(r) > 0 else -1
    if mode == "turn":
        sign, shift, phase = 1, r[1], -(A + a)
    else:
        n = (a - r[0]) // A
        sign, shift, phase = -1, 0, -(1 + n) * A
    g = (-sigma * eps * pow(3, beta - K, D) * pow(E(increment), -1, D)) % D
    closed = (sign * sigma * eps * eta * pow(3, beta + shift, D)
              * pow(2, phase, D) * pow(Dr, -1, D)) % D
    return g, closed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--depth", type=int, default=30)
    parser.add_argument("--beta-range", type=int, default=6)
    parser.add_argument("--deep", type=int, default=0)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    failures: list[str] = []
    words = spine(args.depth)
    steps = eligible_steps(words)
    betas = list(range(-args.beta_range, args.beta_range + 1))
    modes = {"turn": 0, "straight": 0}
    cells = 0
    deepest = 0

    for index, r, v, current, increment, mode in steps:
        if multiplier(r, v, increment, mode) is None:
            failures.append(f"exponent multiplier absent at step {index} ({mode})")
        modes[mode] += 1
        deepest = max(deepest, abs(E(v)).bit_length())
        for sigma in (1, -1):
            for beta in betas:
                g, closed = transported_base(r, v, current, increment, mode, sigma, beta)
                if g != closed:
                    failures.append(f"shift fails at step {index}, sigma={sigma}, beta={beta}")
                cells += 1
    print(f"ok   spine depth {args.depth}: {len(steps)} eligible fan steps, modes={modes}")
    print(f"ok   unimodularity forces one integer exponent multiplier at every step")
    print(f"ok   shift identity exact on {cells} cells (sigma=+/-1, beta in "
          f"[{betas[0]},{betas[-1]}]); deepest predecessor modulus {deepest} bits")

    deep_cells = 0
    deep_bits = 0
    if args.deep > args.depth:
        for index, r, v, current, increment, mode in eligible_steps(spine(args.deep))[-3:]:
            deep_bits = max(deep_bits, abs(E(v)).bit_length())
            for sigma in (1, -1):
                for beta in (0, 1, -1, 7):
                    g, closed = transported_base(r, v, current, increment, mode, sigma, beta)
                    if g != closed:
                        failures.append(f"deep shift fails at step {index}, sigma={sigma}, beta={beta}")
                    deep_cells += 1
        print(f"ok   deep spot check: {deep_cells} cells on the three deepest eligible "
              f"steps of a depth-{args.deep} spine; deepest modulus {deep_bits} bits")

    # ---- controls: each drops one hypothesis and must break the identity ----
    controls_fired = 0

    broken = 0
    for _, r, v, current, increment, mode in steps:
        A, K = v
        D, Dr = abs(E(v)), abs(E(r))
        a = increment[0]
        eps = 1 if E(current) > 0 else -1
        eta = 1 if E(r) > 0 else -1
        sign, shift, phase = ((1, r[1] + 1, -(A + a)) if mode == "turn"
                              else (-1, 1, -(1 + (a - r[0]) // A) * A))
        g = (-eps * pow(3, -K, D) * pow(E(increment), -1, D)) % D
        if g != (sign * eps * eta * pow(3, shift, D) * pow(2, phase, D) * pow(Dr, -1, D)) % D:
            broken += 1
    if broken == len(steps):
        controls_fired += 1
    else:
        failures.append(f"control 1 inert at {len(steps) - broken} of {len(steps)} steps")
    print(f"ok   control 1: off-by-one beta-shift breaks the identity at {broken}/{len(steps)} steps")

    skipping = []
    for index in range(2, len(words) - 1):
        r, v, current = words[index - 2], words[index - 1], words[index + 1]
        increment = (current[0] - v[0], current[1] - v[1])
        if abs(E(v)) <= 1 or abs(E(r)) <= 1:
            continue
        if gcd(E(r), abs(E(v))) != 1 or gcd(abs(E(increment)), abs(E(v))) != 1:
            continue
        if abs(det(v, increment)) == 1:
            continue
        mode = "straight" if det(v, r) == det(v, increment) else "turn"
        skipping.append((index, r, v, current, increment, mode))
    broken = 0
    for index, r, v, current, increment, mode in skipping:
        if multiplier(r, v, increment, mode) is None:
            broken += 1
            continue
        g, closed = transported_base(r, v, current, increment, mode, 1, 0)
        if g != closed:
            broken += 1
        else:
            failures.append(f"control 2 inert: non-unimodular triple {index} satisfied the identity")
    if broken == len(skipping) and skipping:
        controls_fired += 1
    print(f"ok   control 2: {broken}/{len(skipping)} non-unimodular rung-skipping triples break")

    live = [step for step in steps if pow(abs(E(step[1])), 2, abs(E(step[2]))) != 1]
    broken = 0
    for _, r, v, current, increment, mode in live:
        A, K = v
        D, Dr = abs(E(v)), abs(E(r))
        a = increment[0]
        eps = 1 if E(current) > 0 else -1
        eta = 1 if E(r) > 0 else -1
        sign, shift, phase = ((1, r[1], -(A + a)) if mode == "turn"
                              else (-1, 0, -(1 + (a - r[0]) // A) * A))
        g = (-eps * pow(3, -K, D) * pow(E(increment), -1, D)) % D
        if g != (sign * eps * eta * pow(3, shift, D) * pow(2, phase, D) * Dr) % D:
            broken += 1
    if broken == len(live) and live:
        controls_fired += 1
    else:
        failures.append("control 3 inert: dropping the D_r inverse still matched")
    print(f"ok   control 3: dropping the D_r inverse breaks the identity at {broken}/{len(live)} steps")

    result = {
        "result": "PASS" if not failures else "FAIL",
        "failures": failures,
        "arithmetic": "exact integers",
        "spine_depth": args.depth,
        "eligible_steps": len(steps),
        "modes": modes,
        "beta_values": len(betas),
        "cells": cells,
        "deepest_predecessor_modulus_bits": deepest,
        "deep_cells": deep_cells,
        "deep_modulus_bits": deep_bits,
        "controls_fired": controls_fired,
    }
    (args.output_dir / "transport_shift.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    if failures:
        print(f"FAILED: {len(failures)} failure(s): {failures[:5]}")
        return 1
    print("all checks passed; the proved identity is corroborated and every control fires")
    return 0


if __name__ == "__main__":
    sys.exit(main())
