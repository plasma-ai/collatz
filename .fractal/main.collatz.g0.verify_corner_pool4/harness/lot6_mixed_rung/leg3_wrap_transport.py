#!/usr/bin/env python3
"""Exact concatenation-route audit of the wrap transport identity."""

from __future__ import annotations

import argparse


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2]


def words() -> dict[int, list[int]]:
    out = {0: [1], 1: [2]}
    for j in range(2, len(CF)):
        out[j] = out[j - 1] * CF[j] + out[j - 2]
    return out


def rho(word: list[int]) -> int:
    ans = 0
    power_two = 1
    for e in word:
        ans = 3 * ans + power_two
        power_two <<= e
    return ans


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control-bad-sign", action="store_true")
    args = parser.parse_args()
    checked = congruence_checks = 0

    for j, word in words().items():
        if j < 3:
            continue
        q, p = len(word), sum(word)
        D = (1 << p) - 3**q
        base = rho(word)
        for i in range(1, q):
            u, v = word[:i], word[i:]
            ru, rotated = rho(u), rho(v + u)
            h = sum(u)
            left = 3**i * base - (1 << h) * rotated
            right = D * ru if args.control_bad_sign else -D * ru
            if left != right:
                if args.control_bad_sign:
                    print(
                        f"CONTROL FLIPPED: j={j}, i={i}, left={left}, "
                        f"bad_right={right}, correct_right={-D * ru}"
                    )
                    return 1
                print(f"REAL LEG FAIL: exact identity at j={j}, i={i}")
                return 1
            checked += 1
            # This is an equivalence of hit congruences, not literal
            # equality of the two numerators.
            if (base % D == 0) != (rotated % D == 0):
                print(f"REAL LEG FAIL: hit equivalence at j={j}, i={i}")
                return 1
            if (3**i * base - (1 << h) * rotated) % D != 0:
                print(f"REAL LEG FAIL: residue transport at j={j}, i={i}")
                return 1
            congruence_checks += 1

    if checked == 1076 and congruence_checks == checked:
        print(
            "REAL LEG PASS: 1076 exact splits through j=8 satisfy "
            "3^i rho(uv)-2^h rho(vu)=-D rho(u) and hit equivalence"
        )
        return 0
    print(f"REAL LEG FAIL: checked={checked}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

