#!/usr/bin/env python3
"""Integer-orbit twin control and static sign-scope audit."""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path


def step(x: int, c: int) -> int:
    return (3 * x + c) // 2 if x & 1 else x // 2


def orbit_cycle(seed: int, c: int, cap: int = 100) -> tuple[int, ...]:
    values = [seed]
    x = step(seed, c)
    while x != seed and len(values) < cap:
        if x in values:
            raise AssertionError(f"seed {seed} entered a different cycle at {x}")
        values.append(x)
        x = step(x, c)
    if x != seed:
        raise AssertionError(f"seed {seed} did not close within {cap}")
    return tuple(values)


def budget(bits: tuple[int, ...]) -> Fraction:
    value = Fraction(0)
    f = 0
    for j, bit in enumerate(bits):
        if bit:
            f += 1
        else:
            value += Fraction(1 << j, 3**f)
    return value


def residual(x: int, c: int, bits: tuple[int, ...], i: int) -> Fraction:
    a = len(bits)
    k = sum(bits)
    f = sum(bits[:i])
    delta = Fraction((1 << a) - 3**k, 3**k)
    return Fraction(3**f, 1 << i) * (
        c * delta * (x + c) - budget(bits[:i])
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--mutate-twin-state", action="store_true")
    parser.add_argument("--mutate-scope", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    page_path = (
        root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/signed_residual_carry.md"
    )
    page = page_path.read_text()
    sign = page.split("## Sign-site", 1)[1].split("## Runnable check", 1)[0]
    if args.mutate_scope:
        sign += "\nThis is a spend certificate.\n"
    for carrier in (
        "makes the *demand*",
        "inhabited on the twin",
        "are NOT\nsign-consuming",
        "covering ingredient that FAILS on the twin",
    ):
        if carrier not in sign.replace("   ", ""):
            raise AssertionError(f"scope carrier missing: {carrier!r}")
    if "spend certificate" in sign.lower() or "proves the kill" in sign.lower():
        raise AssertionError("sign-site overreaches into spend/kill certification")

    cycles = (
        frozenset({1}),
        frozenset({5, 7, 10}),
        frozenset({17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}),
    )
    all_states = set().union(*cycles)
    if args.mutate_twin_state:
        all_states.add(999)
    checked = 0
    named = {1, 5, 7, 10, 17, 25, 37, 55, 41, 61, 91}
    for x in sorted(all_states):
        cycle = orbit_cycle(x, -1)
        if frozenset(cycle) not in cycles:
            raise AssertionError(f"unexpected twin orbit for {x}: {cycle}")
        bits = tuple(value & 1 for value in cycle)
        h0 = residual(x, -1, bits, 0)
        ha = residual(x, -1, bits, len(bits))
        blind = residual(x, +1, bits, 0)
        if ha != 0 or h0 < 0 or blind >= 0:
            raise AssertionError(
                f"twin residual failure x={x}: H0={h0}, HA={ha}, blind={blind}"
            )
        checked += 1
    if checked != 15 or len(named) != 11 or not named <= all_states:
        raise AssertionError(
            f"fixture inventory mismatch all={checked}, named={len(named)}"
        )
    cycle17 = orbit_cycle(17, -1)
    bits17 = tuple(value & 1 for value in cycle17)
    h17 = residual(17, -1, bits17, 0)
    if h17 != Fraction(2224, 2187) or not 1 < h17 < 2:
        raise AssertionError(f"twin demand witness changed: H0(17)={h17}")

    print(
        "PASS twin_integer_reconstruction "
        "15/15 cycle states in three cycles close at H_A=0, have H_0>=0, "
        "and have negative sign-blind +1 residual"
    )
    print(
        "PASS sign_scope_honesty 11 named fixtures reconcile with 15 all-state "
        "representatives; x=17 inhabits 1<H0<2; demand-only and future "
        "sign-consuming-cover fence are explicit; no spend certificate claimed"
    )


if __name__ == "__main__":
    main()
