#!/usr/bin/env python3
"""Grader's spot-check for the second refutation review of L63.

Written by the grader from the frozen statement and proof; stdlib
only, importing nothing from the author's evidence program, the
reviewer's check.py or the corpus tools. Exact integer arithmetic.

S1. Headline cap constant, exact: C(k)^6 <= 20 k for 1 <= k <= K,
    with C(k) = prod_{i<=k} (6i - 2)/(6i - 3) and 20 < e^3, so
    log C(k) <= 1/2 + (1/6) log k holds with room on that range
    (the proof covers every k; the leg fails for a constant 5 in
    place of 20, since C(1)^6 = 4096/729 > 5).
S2. The k_p = 2 extremum over ALL orbits, by a structural primitive
    (no rides): a window with k_p = 2 has odd values a (the odd part
    of n_0) and b (the odd part of 3a + 1). Enumerate every odd
    a <= A, keep a != b, and confirm max P = 64/45 < C(2) = 40/27 at
    a = 5; for a >= 7 the bound (1 + 1/21)(4/3) = 88/63 < 64/45
    covers the rest. Also: every orbit whose odd values include 3
    starts at 3 * 2^s and has odd values 3, 5, 1, 1, ... only.
S3. Long rides from n_0 = 2^j - 1 (j <= J) under C, to the first
    visit to 1 (all odd values distinct there): at every odd-step cut
    the cap
    prod (3 n_j + 1) prod (6i - 3) <= prod 3 n_j prod (6i - 2), and
    after every cut the certificate 20 k 3^{6k} n_0^6 >= 2^{6e}
    for k >= 1.

Run from the repository root (about 2 s; exit 0 iff all pass):

    python3 wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/grader_spot.py
"""

import sys
from fractions import Fraction

K, A, J = 3000, 10 ** 6, 160
bad = []


def say(name, ok, detail=""):
    print(f"[{'ok' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))
    if not ok:
        bad.append(name)


# S1
num6, den6, s1 = 1, 1, True
for k in range(1, K + 1):
    num6 *= (6 * k - 2) ** 6
    den6 *= (6 * k - 3) ** 6
    if num6 > 20 * k * den6:
        s1 = False
        break
say(f"S1 C(k)^6 <= 20 k exactly, 1 <= k <= {K}", s1)

# S2
best, arg = Fraction(0), None
for a in range(1, A + 1, 2):
    b = 3 * a + 1
    while b % 2 == 0:
        b //= 2
    if a == b:
        continue
    P = Fraction((3 * a + 1) * (3 * b + 1), 9 * a * b)
    if P > best:
        best, arg = P, (a, b)
say(f"S2 k_p = 2 maximum over all odd a <= {A}",
    best == Fraction(64, 45) and arg == (5, 1) and best < Fraction(40, 27),
    f"max {best} at odd values {arg}; C(2) = 40/27")
say("S2 tail bound 88/63 < 64/45 for a >= 7",
    Fraction(22, 21) * Fraction(4, 3) < Fraction(64, 45))
n, odds = 3, []
for _ in range(12):
    if n % 2:
        odds.append(n)
        n = 3 * n + 1
    else:
        n //= 2
say("S2 orbit of 3 has odd values 3, 5, 1, then 1 repeats",
    odds[:4] == [3, 5, 1, 1], f"{odds}")

# S3
s3_cap, s3_cert, cuts, maxk = True, True, 0, 0
for j in range(2, J + 1):
    n0 = 2 ** j - 1
    n, k, e = n0, 0, 0
    lhs, rhs = 1, 1
    while n != 1:
        if n % 2:
            k += 1
            lhs *= (3 * n + 1) * (6 * k - 3)
            rhs *= 3 * n * (6 * k - 2)
            if lhs > rhs:
                s3_cap = False
            n = 3 * n + 1
        else:
            n //= 2
            e += 1
        cuts += 1
        if k >= 1 and 20 * k * 3 ** (6 * k) * n0 ** 6 < 2 ** (6 * e):
            s3_cert = False
    maxk = max(maxk, k)
say(f"S3 cap at every odd-step cut, n0 = 2^j - 1, j <= {J}", s3_cap,
    f"{cuts} cuts, largest k_p {maxk}")
say("S3 certificate 20 k 3^(6k) n0^6 >= 2^(6e) at every cut", s3_cert)

print("ALL SPOT LEGS PASS" if not bad else f"FAILED: {bad}")
sys.exit(1 if bad else 0)
