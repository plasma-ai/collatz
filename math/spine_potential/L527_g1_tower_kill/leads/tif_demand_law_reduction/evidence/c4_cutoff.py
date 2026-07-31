#!/usr/bin/env python3
"""Cutoff certificate for the sharpened complexity-x-height leg.

Standalone; imports nothing from the other legs.  Certifies, in exact
integer arithmetic:

  * the two-zero rectangle count at K = 193 is >= 193^2/72 (count 2,576,
    pair-unique, every pattern a factor of the saturation word);
  * the analytic cutoff pair: K^2/144 - K/3 > K fails at K = 192 and
    holds at K = 193;
  * R_512 recomputed from the carry series C_{k+1} = 3^{omega_k} C_k +
    omega_k 2^k with a modular inverse (bitlength 512), and a raw-T
    replay from R_512 reproducing all 512 prescribed letters of
    w = 1^4 0 1^5 0 1^6 0 ...;
  * 2^192 + 1 < R_512.

Stdlib only; no arguments; prints PASS lines and CHECKS=n FAILURES=0,
exit 0 = green.
"""

from __future__ import annotations

from fractions import Fraction

rows: list[tuple[str, bool]] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    rows.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def saturation_word(length: int) -> tuple[int, ...]:
    out: list[int] = []
    d = 4
    while len(out) < length:
        out.extend([1] * d)
        out.append(0)
        d += 1
    return tuple(out[:length])


def check_rectangles() -> None:
    K = 193
    patterns = set()
    for s in range(K // 2 + 1, 2 * K // 3 + 1):
        for a in range(K - s):
            patterns.add(
                (1,) * a + (0,) + (1,) * (s - 1) + (0,) + (1,) * (K - a - s - 1)
            )
    expected = sum(K - s for s in range(K // 2 + 1, 2 * K // 3 + 1))
    check("two-zero patterns are pair-unique", len(patterns) == expected)
    check("rectangle count at K=193 is 2576", len(patterns) == 2576, {"count": len(patterns)})
    check(
        "count clears K^2/72",
        72 * len(patterns) >= K * K,
        {"72*count": 72 * len(patterns), "K^2": K * K},
    )
    prefix = saturation_word(40_000)
    factors = {prefix[i : i + K] for i in range(len(prefix) - K + 1)}
    check("every pattern occurs in the word", patterns <= factors)


def check_cutoff_pair() -> None:
    for K, expect in ((192, False), (193, True)):
        holds = Fraction(K * K, 144) - Fraction(K, 3) > K
        check(f"K^2/144 - K/3 > K at K={K}", holds is expect, {"holds": holds})


def check_r512() -> None:
    N = 512
    word = saturation_word(N)
    C = O = 0
    for k, bit in enumerate(word):
        if bit:
            C = 3 * C + (1 << k)
            O += 1
    modulus = 1 << N
    R = (-C * pow(pow(3, O, modulus), -1, modulus)) % modulus
    check("carry-series R_512 > 2^511", R > (1 << 511), {"bits": R.bit_length()})
    x = R
    replay_ok = True
    for bit in word:
        replay_ok &= (x & 1) == bit
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    check("raw-T replay reproduces all 512 letters", replay_ok)
    check("affine iterate identity at N=512", (x << N) == pow(3, O) * R + C)
    check("2^192 + 1 < R_512", (1 << 192) + 1 < R)


def main() -> int:
    check_rectangles()
    check_cutoff_pair()
    check_r512()
    failures = [name for name, ok in rows if not ok]
    print(f"CHECKS={len(rows)} FAILURES={len(failures)}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
