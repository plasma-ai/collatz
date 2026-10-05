#!/usr/bin/env python3
"""All small prime factors of the corner determinant Delta.

Reopening condition 2 of draft 01 asks for a LARGER conductor: the counting
necessity is an inequality, and every prime q | Delta multiplies the modulus by
q.  Delta = 2^A - 3^K is far too large to form, but q | Delta is decided by two
modular exponentiations per q.  This sieves every prime q < LIMIT.

Only the divisibility test is used; nothing here asserts a factorization of
Delta (its cofactor is untouched and astronomically large).
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

K = 205632218873398596256
A = 325919355854421968365
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 20_000_000

# simple sieve
sieve = bytearray([1]) * LIMIT
sieve[0:2] = b"\x00\x00"
for i in range(2, int(LIMIT**0.5) + 1):
    if sieve[i]:
        sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))

found = []
for q in range(2, LIMIT):
    if not sieve[q]:
        continue
    if q in (2, 3):
        continue                      # Delta is odd and coprime to 3
    if (pow(2, A, q) - pow(3, K, q)) % q == 0:
        found.append(q)
        print(f"q = {q} divides Delta", flush=True)

prod = 1
for q in found:
    prod *= q
print()
print(f"primes q < {LIMIT} dividing Delta: {found}")
print(f"count = {len(found)}, product = {prod} = 2^{math.log2(prod):.3f}" if found else "none")

# valuations of the ones we found (v_q > 1 would give free extra digits)
vals = {}
for q in found:
    v = 1
    while (pow(2, A, q ** (v + 1)) - pow(3, K, q ** (v + 1))) % q ** (v + 1) == 0:
        v += 1
    vals[q] = v
print(f"valuations: {vals}")
combined = 1
for q, v in vals.items():
    combined *= q**v
print(f"combined x-free modulus available = {combined} = 2^{math.log2(combined):.3f}")

out = pathlib.Path(__file__).with_name("output") / "conductor_factors.json"
out.parent.mkdir(exist_ok=True)
out.write_text(
    json.dumps(
        {"limit": LIMIT, "primes": found, "valuations": vals,
         "combined_modulus": combined,
         "combined_log2": math.log2(combined) if combined > 1 else 0.0},
        indent=2,
    )
    + "\n"
)
