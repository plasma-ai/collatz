#!/usr/bin/env python3
"""Leg B: a single prime-power completion is enterable at orbit grade.

Tier 0.  Corpus-shaped draft (CONVERGE 34.4).  Exact integer arithmetic only,
no inputs, no floating point: the witness is small enough to carry its own data.

Claim checked.  The generalized Collatz function of branch modulus 3

    g(n) = (n + 84)/3   if n = 0 (mod 3)
           (n + 83)/3   if n = 1 (mod 3)
           n            if n = 2 (mod 3)

reproduces, step for step, the whole encoded forward orbit of the two-state
elementary two-counter program

    state 0:  DECJZ(counter 1, nonzero -> 1, zero -> 0)
    state 1:  DECJZ(counter 0, nonzero -> 1, zero -> 0)

from the configuration (state 0, x = 1, y = 1), under the separable offset
encoding E(s, x, y) = Q(C + A^x B^y) + l_s with Q = 2, C = 20, A = 2, B = 3,
l_s = s.  The orbit exercises the zero branch AND the nonzero branch of DECJZ
on each of the two counters.

Scope, stated so the check cannot be over-read: correctness is required on one
designated finite forward orbit only.  This does not close the step-exact
fences (which force 6 | m for a simulator with both zero tests), and it is not
an unbounded universal orbit simulation.

Exit 0 iff every printed check passes.
"""

from __future__ import annotations

import sys
from fractions import Fraction

Q, C, A, B = 2, 20, 2, 3
M = 3                                        # the branch modulus: a prime power
BRANCH = {0: (Fraction(1), Fraction(84)),    # n -> (a*n + b)/M on n = i (mod M)
          1: (Fraction(1), Fraction(83)),
          2: (Fraction(3), Fraction(0))}
PROGRAM = {0: (1, 1, 0), 1: (0, 1, 0)}       # state: (counter, q_nonzero, q_zero)
START = (0, 1, 1)                            # (state, x, y)


def g(n: int) -> Fraction:
    a, b = BRANCH[n % M]
    return (a * n + b) / M


def E(s: int, x: int, y: int) -> int:
    return Q * (C + A**x * B**y) + s


def step(cfg):
    """One DECJZ step; returns (next_cfg, event)."""
    s, x, y = cfg
    counter, q_nz, q_z = PROGRAM[s]
    val = x if counter == 0 else y
    if val > 0:
        nx, ny = (x - 1, y) if counter == 0 else (x, y - 1)
        return (q_nz, nx, ny), f"DECJZ c{counter} nonzero"
    return (q_z, x, y), f"DECJZ c{counter} zero"


checks: dict[str, bool] = {}

# 1. every branch of g is integral on its own residue class (g is a genuine GCF)
checks["every branch of g maps its residue class into Z"] = all(
    (BRANCH[i][0] * n + BRANCH[i][1]) % M == 0
    for i in range(M) for n in range(i, i + 60 * M, M))
checks["the branch modulus 3 is a prime power (one completion, not two)"] = (
    M == 3 and all(M % p for p in (2, 5, 7)))

# 2. the encoded orbit, computed two ways: by g on integers, by step on configs
cfg, n = START, E(*START)
orbit, events = [n], []
for _ in range(4):
    cfg, event = step(cfg)
    gn = g(n)
    checks[f"g({n}) is an integer"] = gn.denominator == 1
    n = int(gn)
    orbit.append(n)
    events.append(event)
    checks[f"E(step) = g(E) at {orbit[-2]}"] = E(*cfg) == n

checks["the orbit is exactly 52 -> 45 -> 43 -> 42 -> 42"] = orbit == [52, 45, 43, 42, 42]
checks["42 is a fixed point of g (the orbit is closed)"] = g(42) == 42
checks["all four DECJZ events occur (both branches on both counters)"] = (
    set(events) == {"DECJZ c0 zero", "DECJZ c0 nonzero",
                    "DECJZ c1 zero", "DECJZ c1 nonzero"})
checks["E is injective on the configurations visited"] = (
    len({E(*c) for c in [START] + [(1, 1, 0), (1, 0, 0), (0, 0, 0)]}) == 4)
checks["the encoding is the lead's separable offset shape Q(C + A^x B^y) + l_s"] = (
    E(0, 0, 0) == Q * (C + 1) and E(1, 2, 1) == Q * (C + 12) + 1)

print(f"g branches (a, b) by residue mod {M}: "
      f"{ {i: (int(a), int(b)) for i, (a, b) in BRANCH.items()} }")
print(f"encoding: E(s, x, y) = {Q}({C} + {A}^x {B}^y) + s")
print(f"orbit: {' -> '.join(map(str, orbit))}")
print(f"events: {events}")
for name, ok in sorted(checks.items()):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
sys.exit(0 if all(checks.values()) else 1)
