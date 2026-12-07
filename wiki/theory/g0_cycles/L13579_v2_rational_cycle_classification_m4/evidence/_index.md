---
name: theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence
desc: |
  Pure-Python exact integer classification of all primitive (V2) positive
  rational cycles for m = 1, 2, 3, 4 across all surviving (K, n) pairs under
  L328, with explicit divisibility, closure, oddness, and a_j >= 1 checks.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence

[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|..]]

[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs a pure-Python exact-integer classification and
100-digit `Decimal` bound verification for
[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|L13579]]:

1. **`L328` upper bounds on $K$ and surviving $(K,n)$ pairs.** Certifies
   in 100-digit `Decimal` arithmetic that $20 S_m<K_m+1$ and
   $g_m(K_m+1)>0$ for $(m,K_m)=(1,96),(2,310),(3,693),(4,1356)$, and
   counts the exact surviving $(K,n)$ pairs (`2, 11, 33, 84`) and
   maximum surviving $K$ (`1, 10, 29, 46`).
2. **Exact integer enumeration for $m=1,2,3,4$.** Enumerates all
   candidate tuples across every surviving $(K,n)$ pair using the sound
   pruning bounds with safety slack, verifies exact divisibility,
   recurrence closure, oddness, and $\Delta a_j\ge\Delta$ in arbitrary-precision
   `int` arithmetic, and confirms exact primitive counts `1, 5, 35, 1833`,
   non-primitive counts `0, 1, 1, 6`, max realized $(K,n)$ equal to
   `(1, 2), (5, 8), (17, 27), (41, 65)`, and the exact 9-cell breakdown
   and `n <= 25` count (`122`) for $m=4$.
3. **Unpruned cross-check (full mode).** Also scans all $m=2$ pairs
   with $0<\Lambda<2.01$ up to $K\le320$ and runs an unpruned $m=2$
   enumeration for $K\le100$, confirming the exact same $6$ cycles
   ($5$ primitive plus `(2, 4)`).

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence/main.py
