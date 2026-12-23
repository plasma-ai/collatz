---
name: theory/g0_cycles/L14470_ramified_cyclic_norms/evidence
desc: |
  Test all rotations and compute an upper bound matching
  the forced prime power in each of four words.
tags: []
sources: []
created: 2026-12-23T04:43:39Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14470_ramified_cyclic_norms/evidence

[[theory/g0_cycles/L14470_ramified_cyclic_norms/_index|..]]

[[theory/g0_cycles/L14470_ramified_cyclic_norms/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14470_ramified_cyclic_norms/evidence/main.py
~~~

Both modes use integer arithmetic and take a few seconds.
The optional --quick flag gives the same coverage.
For each word the program checks primitivity, every phase numerator,
the minimum rounded down and the three valuations. It computes
up to five scaled norms by fraction-free elimination, checking
each division for exactness. Their odd gcd gives the upper bound.
The [proof](../_proof.md) supplies the lower bound for all phases.
