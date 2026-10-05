#!/usr/bin/env python3
"""Corollary U-prime (defect-tolerant form of Theorem U).

Claim: if an orbit window's parity word is within Hamming distance d of a
factor of a slope-beta mechanical word, then deleting the d defect positions
leaves at most d+1 maximal clean runs; any clean run of length >= Lambda
contains an occurrence of the plateau factor W[1:1+N), so Theorem U applies to
that run.  Hence a window of length L with L >= (d+1)*Lambda always contains a
defect-free rung window.

Sampled by construction at twelve deterministic seeded placements: take
W_gamma, inject d defects, and check (i) the longest clean run is >= L/(d+1),
(ii) every sampled clean run of length >= Lambda contains the plateau factor,
(iii) the pigeonhole bound L >= (d+1)*Lambda forces one in each sample.  This
is not an exhaustive enumeration of defect placements; the universal
pigeonhole implication is the elementary argument on the claim page.
"""
from __future__ import annotations
import decimal, random
from decimal import Decimal

decimal.getcontext().prec = 140
BETA = Decimal(2).ln() / Decimal(3).ln()
GUARD = Decimal(10) ** -60
random.seed(20260730)
FAIL = []


def check(name, ok, detail=""):
    if not ok:
        FAIL.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


def mech(gamma: Decimal, length: int) -> bytearray:
    out = bytearray(length)
    prev = None
    for n in range(length + 1):
        v = n * BETA + gamma
        f = v - int(v)
        if f != 0:
            assert min(f, 1 - f) > GUARD, f"ambiguous at {n}"
        else:
            assert n == 0
        cur = int(v)
        if prev is not None:
            out[n - 1] = cur - prev
        prev = cur
    return out


# rung (84,53): N = 567, h''=1054, h'=485 -> Lambda = N + h'' + h' - 1
h, q, hp, qp, hpp = 84, 53, 485, 306, 1054
N = h + hp - 2
LAMBDA = N + hpp + hp - 1
F = bytes(mech(Decimal(0), N + 1)[1:])
print(f"rung ({h},{q}): N={N}, Lambda={LAMBDA}, plateau factor length {len(F)}")

for gname, gamma in (("0", Decimal(0)), ("1/2", Decimal("0.5")),
                     ("1/pi", Decimal("0.31830988618379067153776752674502872406891929148091"))):
    for d in (0, 1, 3, 10):
        L = (d + 1) * LAMBDA
        w = bytearray(mech(gamma, L + 4))
        pos = sorted(random.sample(range(L), d)) if d else []
        for p in pos:
            w[p] ^= 1
        # maximal clean runs = the gaps between defect positions
        cuts = [-1] + pos + [L]
        runs = [(cuts[i] + 1, cuts[i + 1]) for i in range(len(cuts) - 1)]
        longest = max(e - s for s, e in runs)
        check(f"gamma={gname} d={d}: longest clean run {longest} >= L/(d+1) = {L // (d + 1)}",
              longest >= L // (d + 1))
        hits = [(s, e) for s, e in runs if e - s >= LAMBDA
                and bytes(w[s:e]).find(F) >= 0]
        need = [(s, e) for s, e in runs if e - s >= LAMBDA]
        check(f"gamma={gname} d={d}: every clean run of length >= Lambda "
              f"contains the plateau factor ({len(hits)}/{len(need)})",
              len(hits) == len(need) and len(need) >= 1)

# The enemy-side reading: at value scale 2^b the least serving rung has
# h' ~ b, so the enemy must place a defect at least every Lambda ~ (a+3) b
# steps.  Tabulate the actual Lambda per rung against B_safe.
print("\nenemy constraint per rung: mechanical runs must stay under Lambda")
print(f"{'rung':>18} {'B_safe':>8} {'Lambda':>9} {'Lambda/B_safe':>14}")
for (h, q, hp, qp, hpp) in ((3, 2, 8, 5, 19), (19, 12, 65, 41, 84),
                            (84, 53, 485, 306, 1054), (1054, 665, 24727, 15601, 50508),
                            (50508, 31867, 125743, 79335, 176251)):
    N = h + hp - 2
    M = qp * ((1 << (hp - 2)) - 2 * q)
    B = (M - 1).bit_length() - 1
    Lam = N + hpp + hp - 1
    print(f"{'(' + str(h) + ',' + str(q) + ')':>18} {B:>8} {Lam:>9} {Lam / B:>14.2f}")

print("\n" + ("ALL PASS" if not FAIL else f"FAILURES: {FAIL}"))
raise SystemExit(0 if not FAIL else 1)
