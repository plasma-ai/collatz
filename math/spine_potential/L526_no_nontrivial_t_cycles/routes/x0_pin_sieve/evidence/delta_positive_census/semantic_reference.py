#!/usr/bin/env python3
"""Independent exhaustive Python reference for the two registered cells."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1]


def convergents() -> list[tuple[int, int]]:
    result: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        result.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return result


def standard_word(j: int) -> tuple[int, ...]:
    old, cur = (1,), (2,)
    for k in range(2, j + 1):
        old, cur = cur, cur * CF[k] + old
    return old if j == 0 else cur


def rho_exact(word: tuple[int, ...]) -> int:
    h = 0
    value = 0
    for e in word:
        value = 3 * value + (1 << h)
        h += e
    return value


def run_cell(j: int, r: int, deadline: float) -> dict[str, object]:
    conv = convergents()
    p, q = conv[j]
    _, qnext = conv[j + 1]
    pr, qr = conv[r]
    word = standard_word(j)
    assert len(word) == q and sum(word) == p
    modulus = abs((1 << pr) - 3**qr)
    window = q * qnext
    dj = (1 << p) - 3**q
    assert dj > 0 and math.gcd(dj, modulus) == 1 and modulus > window
    inverse = pow(dj, -1, modulus)
    inv2 = pow(2, -1, modulus)

    heights = [0]
    for e in word:
        heights.append(heights[-1] + e)
    base_exact = rho_exact(word)
    base_mod = base_exact % modulus
    options: list[list[tuple[int, int, int]]] = [[] for _ in range(q)]
    for s in range(1, q):
        term_exact = 3 ** (q - 1 - s) * (1 << heights[s])
        if word[s - 1] >= 2:
            options[s].append((-1, (-term_exact // 2) % modulus, -term_exact // 2))
        if word[s] >= 2:
            options[s].append((1, term_exact % modulus, term_exact))

    raw = 0
    valid = 0
    in_window = 0
    equalities = 0
    zero_pin_count = 0
    min_positive_pin: int | None = None
    max_pin = 0
    nearest_above_window_pin: int | None = None
    min_positive_pin_configuration: list[int] | None = None
    nearest_above_window_configuration: list[int] | None = None
    survivor_keys: list[str] = []
    for s1 in range(1, q - 4):
        for s2 in range(s1 + 2, q - 2):
            for s3 in range(s2 + 2, q):
                raw += 8
                for c1, d1, e1 in options[s1]:
                    for c2, d2, e2 in options[s2]:
                        for c3, d3, e3 in options[s3]:
                            valid += 1
                            residue = (base_mod + d1 + d2 + d3) % modulus
                            x = residue * inverse % modulus
                            config = [s1, s2, s3, c1, c2, c3]
                            if x == 0:
                                zero_pin_count += 1
                            else:
                                if min_positive_pin is None or x < min_positive_pin:
                                    min_positive_pin = x
                                    min_positive_pin_configuration = config
                                max_pin = max(max_pin, x)
                            if x > window and (
                                nearest_above_window_pin is None
                                or x < nearest_above_window_pin
                            ):
                                nearest_above_window_pin = x
                                nearest_above_window_configuration = config
                            if not 1 <= x <= window:
                                continue
                            in_window += 1
                            exact = base_exact + e1 + e2 + e3
                            equalities += exact == x * dj
                            survivor_keys.append(
                                f"{s1},{s2},{s3},{c1},{c2},{c3},"
                                f"{x},{residue}\n"
                            )
                if time.monotonic() > deadline:
                    raise TimeoutError("registered timeout reached")
    digest = hashlib.sha256()
    for key in sorted(survivor_keys):
        digest.update(key.encode())
    assert min_positive_pin is not None
    assert min_positive_pin_configuration is not None
    assert nearest_above_window_pin is not None
    assert nearest_above_window_configuration is not None
    return {
        "j": j,
        "r": r,
        "raw_signed_configurations": raw,
        "letter_valid_configurations": valid,
        "in_window_survivors": in_window,
        "window_misses": valid - in_window,
        "zero_pin_count": zero_pin_count,
        "min_positive_pin": min_positive_pin,
        "max_pin": max_pin,
        "nearest_above_window_pin": nearest_above_window_pin,
        "nearest_above_window_margin": nearest_above_window_pin - window,
        "min_positive_pin_configuration": min_positive_pin_configuration,
        "nearest_above_window_configuration": (
            nearest_above_window_configuration
        ),
        "exact_equalities": equalities,
        "survivor_key_sha256": digest.hexdigest(),
        "twin_17_cycle_pin": 2363 * pow(139, -1, modulus) % modulus,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    start = time.monotonic()
    deadline = start + args.timeout_seconds
    cells = [run_cell(5, 4, deadline), run_cell(7, 5, deadline)]
    result = {
        "status": "pass",
        "implementation": "independent exhaustive Python reference",
        "timeout_seconds": args.timeout_seconds,
        "cells": cells,
        "seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
