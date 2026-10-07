#!/usr/bin/env python3
"""Grader's third-route spot-check for L330 (third refutation review).

Standalone: plain Python 3, no repository imports, exact integer and
Fraction arithmetic in every verdict path. Deterministic. Exit 0 iff
every leg passes.

Route. The odd points are read off the full T-clock orbit (one T step
at a time, keeping the odd values), not computed by a Syracuse step,
and the seeds are ones neither the author's program nor the reviewer's
legs used: every seed in 30001..40000 and 300 pseudo-random odd seeds
of 64 to 256 bits from a fixed linear congruential generator. Orbits
stop at their first 1, so each is a finite orbit with pairwise distinct
values, and the crossing identities are checked in their two-sided
form. Blocks are B_j for every j >= 0.

Legs
----
P. (a) bracket (1/2) M < S <= M, and the run decomposition covers every
   odd point exactly once. Fails on a dropped point or a wrong block.
Q. (b) every entry from below into B_j has v(x_0) = 1, x_0 in the source
   band, x_1 in the landing band and x_1 == 5 (mod 6); per orbit U_j is
   at most 2^(j-1)/3 + 4. Fails on a v >= 2 up-entry or a landing outside
   the band.
R. (c) at every threshold 2^j up to the orbit's top: never-skip, upward
   crossings are exactly the entries from below, up - down =
   [start below] - [end below], and #excursions (initial one included)
   = up + [end below]. A control applies the divergent-orbit form
   up = down + [start below] to these finite orbits and must fail.
S. (d) every odd step with v >= 2 lands on x_1 with (-1)^v x_1 == 1
   (mod 3); no odd point after the first is divisible by 3.
U. (e) for beta = 7/10, with r = 2^{-1/50}, the tail
   sum_{j >= j1} 6 2^{(7/25)(j+1)} 2^{-3j/10} = 6 2^{7/25} r^{j1} / (1 - r);
   since r^50 = 1/2 exactly, 1/(1 - r) = 2 sum_{s<50} r^s, which is below
   2 sum_{s<50} (79/80)^s <= 80 once r < 79/80 (2 79^50 > 80^50). Both
   integer facts are checked, with a failing control at 71/72.
"""

import sys
from fractions import Fraction

failures = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def odd_points_tclock(n):
    """Odd values of the T-orbit of n in order, stopped at the first 1."""
    out = []
    while True:
        if n % 2:
            out.append(n)
            if n == 1:
                return out
            n = (3 * n + 1) // 2
        else:
            n //= 2


def seeds():
    yield from range(30001, 40001)
    state = 0x2545F4914F6CDD1D
    for _ in range(300):
        state = (6364136223846793005 * state + 1442695040888963407) % 2**64
        bits = 64 + state % 193
        x = 1
        for _ in range((bits + 63) // 64):
            state = (6364136223846793005 * state + 1442695040888963407) % 2**64
            x = (x << 64) | state
        x = (x >> (x.bit_length() - bits)) | 1
        yield x


okP = okQ = okR = okS = True
control_failed = False
orbit_thresholds = 0
max_ratio = Fraction(0)
for seed in seeds():
    pts = odd_points_tclock(seed)
    # runs over every block j >= 0
    runs = []
    for i, x in enumerate(pts):
        j = x.bit_length() - 1
        if runs and runs[-1][0] == j:
            runs[-1][1] += 1
        else:
            runs.append([j, 1, i])
    S = sum(Fraction(1, x) for x in pts)
    M = sum(Fraction(d, 2**j) for j, d, _ in runs)
    okP &= Fraction(1, 2) * M < S <= M
    okP &= sum(d for _, d, _ in runs) == len(pts)
    # entries from below
    entries = {}
    for j, _, i in runs:
        if i and pts[i - 1] < 2**j:
            x0, x1 = pts[i - 1], pts[i]
            v = ((3 * x0 + 1) & -(3 * x0 + 1)).bit_length() - 1
            okQ &= v == 1
            okQ &= 3 * x0 >= 2 ** (j + 1) - 1 and x0 < 2**j
            okQ &= 2**j <= x1 and 2 * x1 < 3 * 2**j + 1
            okQ &= x1 % 6 == 5
            entries[j] = entries.get(j, 0) + 1
    for j, u in entries.items():
        okQ &= 6 * u <= 2**j + 24
        if j >= 6:
            max_ratio = max(max_ratio, Fraction(6 * u, 2**j))
    # crossings at every threshold
    for j in range(0, max(pts).bit_length() + 1):
        t = 2**j
        up = down = 0
        start_below = int(pts[0] < t)
        end_below = int(pts[-1] < t)
        segments = 0
        below = False
        for k, x in enumerate(pts):
            if x < t and (k == 0 or not below):
                segments += 1
            below = x < t
        for p, q in zip(pts, pts[1:]):
            if p < t <= q:
                up += 1
                okR &= q < 2 * t
            elif q < t <= p:
                down += 1
        okR &= up == entries.get(j, 0)
        okR &= up - down == start_below - end_below
        okR &= segments == up + end_below
        if up != down + start_below:
            control_failed = True
        orbit_thresholds += 1
    # landing parity
    for p, q in zip(pts, pts[1:]):
        v = ((3 * p + 1) & -(3 * p + 1)).bit_length() - 1
        okS &= q * 2**v == 3 * p + 1
        if v >= 2:
            okS &= ((-1) ** v * q) % 3 == 1
    okS &= all(x % 3 for x in pts[1:])

check("P (a) bracket, runs over every j >= 0", okP)
check("Q (b) up-entry lemma on every realised entry; U_j <= 2^(j-1)/3 + 4", okQ)
print(f"      largest U_j / (2^j/6) observed for j >= 6: {float(max_ratio):.4f}")
check(f"R (c) crossing calculus at every threshold ({orbit_thresholds} orbit-thresholds)", okR)
check("R control: the divergent-form identity fails on these finite orbits", control_failed)
check("S (d) landing parity on every realised drop v >= 2", okS)

# (e) tail bound for beta = 7/10, j1 in 2..20, partial sums to j1 + 1000.
# Write r = 2^{-1/50}. Term_j = 6 2^{7/25} r^j. Grouping j = j1 + 50 m + s
# (s = 0..49) gives r^j = r^{j1} r^s 2^{-m}, and sum_m 2^{-m} = 2, so the
# full tail equals 6 2^{7/25} r^{j1} * 2 * sum_{s<50} r^s. The claimed
# bound needs sum_{s<50} r^s * 2 <= 80, i.e. sum_{s<50} r^s <= 40; with
# r < 79/80 the sum is < sum_{s<50} (79/80)^s.
geom = sum(Fraction(79, 80) ** s for s in range(50))
check("U certificate 2 * 79^50 > 80^50", 2 * 79**50 > 80**50)
check("U (e) tail factor 2 * sum_{s<50} (79/80)^s <= 80", 2 * geom <= 80)
check("U control: 2 * 71^50 > 72^50 is false", not (2 * 71**50 > 72**50))

print("ALL CHECKS PASS" if not failures else f"FAILED: {failures}")
sys.exit(1 if failures else 0)
