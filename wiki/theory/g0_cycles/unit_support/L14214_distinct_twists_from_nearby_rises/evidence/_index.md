---
name: theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence
desc: |
  Exact checks of the two cubic labels and the two recovered
  quadratic product classes at 6,128 pairs of nearby rises.
tags: []
sources: []
created: 2026-12-22T23:08:55Z
updated: 2026-12-22T23:14:31Z
---

# theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence

[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_index|..]]

[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use exact integer arithmetic, the Syracuse step and trial division.
No input files are needed.

For [[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_proof|the two rows of the shift table]],
start at each positive $x\equiv3\bmod4$ below $2^{15}$, or below
$2^{11}$ in quick mode. Compute four odd returns. Retain a second
rise at distance one or at distance two with intervening gap
$2\le a\le8$. Check each scaled triple factor by factor, the
identity with the product of the three sites, and the valuation
of the first doubled abscissa. Compare the sets of primes decoded
from the two labels with those obtained by factoring the two
specified pairs of entries. For this comparison exclude primes
dividing six or a difference of shifts. Check distinct shifts
and unequal pair sums as well.

The full counts are $4096$ for distance one and
$1024,512,256,128,64,32,16$ in order of increasing $a$ at
distance two. Quick mode divides each by sixteen. Indeed a rise
prescribes shortcut bits $11$ starting at the odd site. Two
adjacent rises prescribe $111$. At distance two the bits are
$11$, then $a-1$ zeros, then $11$. Each string fixes one class
modulo two to the power of its length, since adding $2^j$ to the
start preserves the first $j$ bits and changes the state after
$j$ steps by a power of three, which is odd. Both ranges contain
whole periods for all eight patterns. The check also fixes the
scaled entries at $x=7$ and $x=19$.

This tests the local arithmetic. Bounded multiplicity, independence
of points and the lower bounds as the length grows require the proof.
