#!/usr/bin/env python3
"""Exact succinct replacement for the enormous corner G_d computation.

Let N=2^A-3^K, choose x,M>0 with Kx-AM=1, and put
    C_d = 2^(xd)-3^(Md)
after clearing g^d-1 for g=2^x/3^M.  Then

    gcd(N,C_d) = gcd(N, 2^d-1, 3^d-1).                 (*)

Proof (encoded as the audit rationale): modulo N the Bézout generator
g=2^x 3^(-M) satisfies g^K=2 and g^A=3.  Modulo any common divisor q of N
and C_d, g^d=1, hence 2^d=g^(Kd)=1 and 3^d=g^(Ad)=1.  Conversely those two
congruences give g^d=1, hence C_d=0.  Thus q divides the left gcd iff it
divides the right gcd, including at prime powers.
The equivalence holds for every divisor q, including prime powers, proving (*).

The script first checks (*) against direct huge-integer gcds on all six toy
cells for d<=30.  It then scans every d up to the command-line bound (default
10000) at the actual corner without ever materializing N:
H_d=gcd(2^d-1,3^d-1) has O(d) bits and gcd(N,H_d) is obtained from modular
exponentiation modulo H_d.
"""

from __future__ import annotations

import hashlib
import json
import math
import sys

sys.set_int_max_str_digits(100_000)

TOYS = [(5, 8), (8, 13), (13, 21), (41, 65), (306, 485), (7, 11)]
CORNER_K = 205632218873398596256
CORNER_A = 325919355854421968365
D_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
assert 1 <= D_MAX <= 1_000_000


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def direct_cleared(x, y, d):
    xd, yd = x * d, y * d
    return (
        2 ** max(xd, 0) * 3 ** max(yd, 0)
        - 2 ** max(-xd, 0) * 3 ** max(-yd, 0)
    )


toy_failures = []
for K, A in TOYS:
    _, x, y = egcd(K, A)
    N = abs(2**A - 3**K)
    for d in range(1, 31):
        direct = math.gcd(N, direct_cleared(x, y, d))
        H = math.gcd(2**d - 1, 3**d - 1)
        succinct = math.gcd(N, H)
        if direct != succinct:
            toy_failures.append([K, A, d, direct, succinct])

grid_failures = []
grid_cases = 0
for K in range(1, 21):
    for A in range(1, 21):
        if math.gcd(K, A) != 1:
            continue
        _, x, y = egcd(K, A)
        N = abs(2**A - 3**K)
        for d in range(1, 21):
            grid_cases += 1
            direct = math.gcd(N, direct_cleared(x, y, d))
            H = math.gcd(2**d - 1, 3**d - 1)
            succinct = math.gcd(N, H)
            if direct != succinct:
                grid_failures.append([K, A, d, direct, succinct])

two_minus_one = 1  # 2^1-1
three_minus_one = 2  # 3^1-1
nontrivial = []
h_nontrivial_count = 0
max_h_bits = 0
digest_rows = []
for d in range(1, D_MAX + 1):
    if d > 1:
        two_minus_one = 2 * two_minus_one + 1
        three_minus_one = 3 * three_minus_one + 2
    H = math.gcd(two_minus_one, three_minus_one)
    max_h_bits = max(max_h_bits, H.bit_length())
    if H == 1:
        G = 1
    else:
        h_nontrivial_count += 1
        delta_mod_h = (
            pow(2, CORNER_A, H) - pow(3, CORNER_K, H)
        ) % H
        G = math.gcd(H, delta_mod_h)
    digest_rows.append(f"{d}:{G}")
    if G > 1:
        nontrivial.append(
            {
                "d": d,
                "G_d": str(G),
                "G_d_bits": G.bit_length(),
                "H_d": str(H),
                "H_d_bits": H.bit_length(),
            }
        )

digest = hashlib.sha256("\n".join(digest_rows).encode()).hexdigest()
result = {
    "arithmetic": "exact Python integers",
    "identity": "gcd(Delta,C_d)=gcd(Delta,2^d-1,3^d-1)",
    "toy_domain": {"cells": TOYS, "d_range": [1, 30]},
    "toy_failures": toy_failures,
    "small_grid_domain": {
        "coprime_K_A": "1<=K,A<=20",
        "d_range": [1, 20],
        "cases": grid_cases,
    },
    "small_grid_failures": grid_failures,
    "corner_domain": {
        "K": CORNER_K,
        "A": CORNER_A,
        "d_range": [1, D_MAX],
    },
    "corner_H_d_nontrivial_count": h_nontrivial_count,
    "corner_max_H_d_bits": max_h_bits,
    "corner_nontrivial_G_d": nontrivial,
    "corner_G_sequence_sha256": digest,
    "scope_limit": (
        "This computes the small-order gcd strata exactly. It does not make "
        "the word-dependent nonzero resultants succinct, and it does not "
        "classify the cyclotomic-degenerate branch."
    ),
}
print(json.dumps(result, indent=2, sort_keys=True))
raise SystemExit(0 if not toy_failures and not grid_failures else 1)
