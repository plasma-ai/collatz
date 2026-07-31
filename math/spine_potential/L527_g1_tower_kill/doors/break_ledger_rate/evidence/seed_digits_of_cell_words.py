#!/usr/bin/env python3
"""The 2-adic seed digits of the explicit computable cell words.

The descriptive-axis wall's (W3) shows the fence's residual cell contains
explicitly computable words, so no descriptive demand law can hold on the
cell.  The arithmetic question those words pose is the surviving one: is each
such word's 2-adic seed nu(w) = lim R_N a nonnegative integer (which would
refute L527) or not?

By L601, nu(w) is a nonnegative integer iff its binary expansion terminates,
i.e. iff the lift bits eta_N (R_{N+1} = R_N + eta_N 2^N) are eventually 0.
This driver computes eta_N exactly for the two explicit words of record:

  * L614's saturation word  1^{d0} 0 1^{d0+1} 0 1^{d0+2} 0 ...   (in C_res)
  * the STRATA-2 greedy strip witness                             (in C_fire)

and reports the lift-bit density and the longest run of consecutive zero lift
bits.  A terminating expansion would show up as an all-zero tail.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

CHECKS: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def lift_bits(word: bytes) -> list[int]:
    """eta_N for N = 0..len(word)-1, from R_N = -C_N 3^{-O_N} mod 2^N."""
    n = len(word)
    mod = 1 << (n + 1)
    c, o = 0, 0
    etas, prev = [], 0
    for k, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << k)
            o += 1
        # R_{k+1} = -C_{k+1} 3^{-O_{k+1}} mod 2^{k+1}
        m = 1 << (k + 1)
        r = (-c * pow(pow(3, o, m), -1, m)) % m if m > 1 else 0
        etas.append((r - prev) >> k)
        prev = r
    return etas


def longest_zero_run(bits: list[int]) -> int:
    best = run = 0
    for b in bits:
        run = 0 if b else run + 1
        best = max(best, run)
    return best


def l614_word(length: int, d0: int = 4) -> bytes:
    out, d = bytearray(), d0
    while len(out) < length:
        out += b"\x01" * d + b"\x00"
        d += 1
    return bytes(out[:length])


def greedy_word(length: int) -> bytes:
    out = bytearray([1])
    o = n = 1
    j = 4
    while len(out) < length:
        for _ in range(j):
            out += b"\x00" * j
            n += j
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            out += b"\x01" * d
            n += d
            o += d
        j += 1
    return bytes(out[:length])


N = 3000
for label, word in (("L614 saturation word (in C_res)", l614_word(N)),
                    ("STRATA-2 greedy strip witness (in C_fire)", greedy_word(N))):
    etas = lift_bits(word)
    ones = sum(etas)
    tail = etas[N // 2:]
    detail = {"N": N, "ones": ones, "density": round(ones / N, 4),
              "longest_zero_run": longest_zero_run(etas),
              "ones_in_second_half": sum(tail),
              "last_one_at": max(i for i, b in enumerate(etas) if b) if ones else None}
    check(f"{label}: lift bits do NOT terminate on the tested range", tail.count(1) > 0,
          detail)
    check(f"{label}: lift-bit density is far from 0 (no terminating expansion in sight)",
          0.2 < ones / N < 0.8, {"density": round(ones / N, 4)})

# Control: an integer seed's word must have a terminating expansion.
def parity_word(seed: int, n: int) -> bytes:
    out, x = bytearray(), seed
    for _ in range(n):
        if x % 2:
            out.append(1)
            x = (3 * x + 1) // 2
        else:
            out.append(0)
            x //= 2
    return bytes(out)

for seed in (27, 703, 27649):
    etas = lift_bits(parity_word(seed, 400))
    last = max(i for i, b in enumerate(etas) if b)
    check(f"control: integer seed {seed} has a terminating expansion",
          last < seed.bit_length() and sum(etas) == bin(seed).count("1"),
          {"last_one_at": last, "bit_length": seed.bit_length(),
           "ones": sum(etas), "popcount": bin(seed).count("1")})

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_suffix(".json")
out.write_text(json.dumps({"checks": CHECKS}, indent=1) + "\n")
fails = sum(1 for c in CHECKS if not c["ok"])
print(f"WROTE {out}")
print(f"CHECKS={len(CHECKS)} FAILURES={fails}")
sys.exit(1 if fails else 0)
