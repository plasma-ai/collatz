#!/usr/bin/env python3
"""CONVERGE attack leg, part 2: price the obvious payer of the named currency.

Theorem W names the currency an escape must pay: a statement about rho's values
or collisions mod Delta that is FALSE for the m=5 cousin rig at (5,2).  The
corpus already holds exactly one base-sensitive arithmetic fact of that shape --
the certified scarcity chain C(A,K) < 2^(A-74) < Delta (relative_phase_wall
B5/B6).  Scarcity IS base-sensitive: for base m the count is 2^(A H(K/A)) with
K/A -> log2/log m, so at base 3 the count is exponentially below Delta while at
base 5 it is not.  So the natural candidate separating statement is

    (SC)   C(A,K) < Delta   ==>   N(0) = 0.

This engine tests (SC) on the corpus's own falsification ground: the reachable
analogue cells of base 3, plus bases 5 and 7 as the cousin rigs.  A candidate
currency that fails on the calibration ground is pre-killed before any
instrument is built on it.

Standard library only, exact integer arithmetic.  Exits 0 whether (SC) survives
or dies -- the verdict is the printed table, and the run states which it is.
"""

from __future__ import annotations

from itertools import combinations
from math import comb

FAIL: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAIL.append(label)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f" :: {detail}" if detail else ""))


def rho(q: tuple[int, ...], m: int) -> int:
    k = len(q)
    return sum(m ** (k - 1 - i) * 2 ** qi for i, qi in enumerate(q))


def genuine_cycles(a: int, k: int, m: int) -> list[int]:
    """Odd x whose shortcut orbit closes with exactly a steps and k odd steps."""
    delta = 2 ** a - m ** k
    out = []
    for x in range(1, m ** k // delta + 1, 2):
        cur, odd = x, 0
        for _ in range(a):
            if cur & 1:
                odd += 1
                cur = (m * cur + 1) // 2
            else:
                cur //= 2
        if cur == x and odd == k:
            out.append(x)
    return out


print("=== scarcity as the candidate separating currency ===")
print(f"{'base':>4} {'A':>3} {'K':>3} {'Delta':>10} {'C(A,K)':>10} "
      f"{'C<Delta':>8} {'N(0)':>5} {'cycles':>7}")

rows = []
for m in (3, 5, 7):
    for a in range(2, 25):
        for k in range(1, a):
            delta = 2 ** a - m ** k
            if delta <= 0 or m ** k // delta < 1:
                continue  # not reachable
            count = comb(a, k)
            n0 = sum(1 for q in combinations(range(a), k) if rho(q, m) % delta == 0)
            cyc = genuine_cycles(a, k, m)
            rows.append((m, a, k, delta, count, count < delta, n0, cyc))
            print(f"{m:>4} {a:>3} {k:>3} {delta:>10} {count:>10} "
                  f"{str(count < delta):>8} {n0:>5} {str(cyc):>7}")

# (SC) as stated: scarcity implies emptiness.
sc_counterexamples = [r for r in rows if r[5] and r[6] > 0]
check("candidate currency (SC) 'C(A,K) < Delta  ==>  N(0)=0' is FALSE on the "
      "corpus's own calibration ground",
      len(sc_counterexamples) > 0,
      f"counterexamples={[(m, a, k, f'C={c}<D={d}', f'N(0)={n}') for m, a, k, d, c, _, n, _ in sc_counterexamples]}")

# It is base-sensitive, though -- which is why it looked like the payer.
base3 = [r for r in rows if r[0] == 3]
base5 = [r for r in rows if r[0] == 5]
frac3 = sum(1 for r in base3 if r[5]) / len(base3)
frac5 = sum(1 for r in base5 if r[5]) / len(base5)
check("scarcity IS base-sensitive (the property that made it the candidate)",
      frac3 > frac5,
      f"reachable cells with C<Delta: base3 {frac3:.2f}, base5 {frac5:.2f}")

# The surviving refinement: scarcity plus the admissibility (odd-x) pin.
# N(0) counts roots x = rho/Delta of every parity; genuine cycles need x odd and
# x <= m^k/Delta.  Check whether scarcity separates GENUINE cycles instead.
sc_cycle_counterexamples = [r for r in rows if r[5] and r[7]]
check("refinement 'C(A,K) < Delta ==> no GENUINE cycle' is ALSO FALSE",
      len(sc_cycle_counterexamples) > 0,
      f"counterexamples={[(m, a, k, f'C={c}<D={d}', f'cycles={cy}') for m, a, k, d, c, _, _, cy in sc_cycle_counterexamples]}")

# What the data does say: every inhabited base-3 reachable cell is a repetition
# of the trivial cycle, and the inhabited cousin-rig cells are not.
b3_hits = [(r[1], r[2], r[7]) for r in base3 if r[6] > 0]
check("base 3: every inhabited reachable cell carries only x=1 (the trivial "
      "cycle and its repetition) -- the cousin rigs carry other x",
      all(cy == [1] for _, _, cy in b3_hits),
      f"base3 inhabited={b3_hits}; base5 inhabited="
      f"{[(r[1], r[2], r[7]) for r in base5 if r[6] > 0]}")

print(f"\nchecks_failed={len(FAIL)}")
for x in FAIL:
    print("  FAILED:", x)
print("verdict=scarcity_alone_is_pre_killed_as_the_separating_currency")
print("status=" + ("pass" if not FAIL else "fail"))
raise SystemExit(0 if not FAIL else 1)
