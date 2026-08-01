#!/usr/bin/env python3
"""Structurally independent exact checks for the PDHORIZON row.

The author's route walks sites along many seed orbits.  This checker enumerates
integer states directly, proves the displayed decimal bracket with two giant
integer comparisons, and constructs 2-adic fence completions backwards from
parity cylinders.  No floating-point value enters a decision.
"""

from __future__ import annotations

import argparse
import itertools


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError("v2 expects a positive integer")
    return (x & -x).bit_length() - 1


def k_star(H: int) -> int:
    k, p32, p27 = 1, 32, 27
    target = H**3
    while 2 * p32 <= p27 * target:
        k += 1
        p32 *= 32
        p27 *= 27
    return k


def carry(word: tuple[int, ...]) -> int:
    return sum(
        bit * (1 << j) * 3 ** sum(word[j + 1 :])
        for j, bit in enumerate(word)
    )


def cylinder_residue(word: tuple[int, ...]) -> int:
    modulus = 1 << len(word)
    return (-carry(word) * pow(3, -sum(word), modulus)) % modulus


def parities(x: int, length: int) -> tuple[int, ...]:
    out = []
    for _ in range(length):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def check_states(y_max: int = 4096, offset_cap: int = 96) -> tuple[int, int]:
    states = list(range(1, y_max + 1))
    for N in (32, 64, 96):
        states.extend(((1 << N) - 1, (1 << N) - 3, (1 << N) - 5))
    violations = 0
    checked = 0
    for y in states:
        L = v2(y + 1)
        H = (y + 1) >> L
        ks = k_star(H)
        x = y
        for k in range(1, offset_cap + 1):
            x = T(x)
            a = v2(x + 1)
            violation = 3 * a - 2 * k > 3 * L
            if violation:
                violations += 1
                assert 2 * 32**k <= 27**k * H**3, (y, k, L, H, a)
                assert k < ks
            if k >= ks:
                assert not violation
            checked += 1
    return checked, violations


def hand_instance() -> None:
    # y=2: L=0, H=3, T(y)=1 has a=1, hence 3-2>0.
    y, k, L, H, a = 2, 1, 0, 3, 1
    assert 3 * a - 2 * k > 3 * L
    assert 2 * 32 == 64 <= 729 == 27 * H**3
    print("hand instance y=2,k=1: violation 1>0 and certificate 64<=729")


def check_constant() -> None:
    # c > 12.2392 iff log2(32/27) < 30000/122392.
    lower = pow(32, 122392) < pow(27, 122392) * pow(2, 30000)
    # c < 12.2393 iff log2(32/27) > 30000/122393.
    upper = pow(32, 122393) > pow(27, 122393) * pow(2, 30000)
    assert lower and upper
    print("CERTIFIED 12.2392 < 3/log2(32/27) < 12.2393")
    print("the pinned 12.2394... decimal is false; <12.24 survives")


def check_pure_towers() -> int:
    checked = 0
    for L in range(1, 97):
        y = (1 << L) - 1
        H = (y + 1) >> v2(y + 1)
        assert H == 1 and k_star(H) == 1
        x = y
        for k in range(1, 2 * L + 33):
            x = T(x)
            assert 3 * v2(x + 1) - 2 * k <= 3 * L
            checked += 1
    return checked


def check_z2_fence() -> int:
    checks = 0
    prefixes = ((1, 0), (1, 1, 0), (0, 1, 0), (1, 0, 0, 1, 0))
    for prefix in prefixes:
        L = 0
        while L < len(prefix) and prefix[L] == 1:
            L += 1
        W = len(prefix)
        M = W + L + 3
        while 3 * M - 2 * W <= 3 * L:
            M += 1
        word = prefix + (1,) * M + (0,)
        r = cylinder_residue(word)
        assert parities(r, len(word)) == word
        assert 3 * M - 2 * W > 3 * L
        checks += 1
    return checks


def negative_control() -> None:
    # Named failing input y=2,k=1: reversing the certificate is false.
    assert 2 * 32 > 27 * 3**3, "EXPECTED RED: y=2,k=1 has 64 <= 729"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    parser.add_argument("--constant-only", action="store_true")
    args = parser.parse_args()
    if args.negative_control:
        negative_control()
        return 0
    if args.constant_only:
        check_constant()
        return 0

    hand_instance()
    check_constant()
    checked, violations = check_states()
    towers = check_pure_towers()
    fences = check_z2_fence()
    print(f"state/offset pairs checked = {checked}; violations = {violations}")
    print("boundary states include 2^N-1,-3,-5 at N=32,64,96")
    print(f"pure-tower offsets checked = {towers}; Z2 completions = {fences}")
    print("PDHORIZON INDEPENDENT EXACT CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
