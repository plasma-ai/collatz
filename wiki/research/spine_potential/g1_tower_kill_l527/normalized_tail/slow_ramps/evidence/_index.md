---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/evidence
desc: |
  Exact counterexample tests for multiplier-prime assignments, primitive
  elimination, negative offsets, ordinary grids and packet normalization.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/evidence/main.py
```

The exact rational recurrence constructor is imported from L3291's
retained evidence by relative path. The default checks all fixtures in
the owning page's rank, eliminant, negative-offset and ordinary-grid
tables. Assignment minima have primal-dual certificates; forbidding
each selected edge tests uniqueness. Primitive eliminants are rebuilt
by exact coefficient elimination with scalar normalization and direct
bank evaluation. Every offset reduction verifies its integer membership
and unimodularity. The ordinary n=5 test records homogeneous singularity
without claiming that the polynomial determinant is zero.

Packet algebra is checked for h=1,3,5,6, m=2,...,7 and Y=1,7,19,
with last-packet, partial and complete splitting. Composition, full
coefficient content, term count and evaluated gcd are all exact.
These checks do not supply the missing E_N estimate from the research
argument. They also do not establish an infinite integer realizer.

Quick mode keeps the full packet domain, n=10 rank and elimination,
the n=10 start=-30 offset, and ordinary n=5,10. Default coverage is
expected to take minutes. Dependencies are Python exact arithmetic,
python-flint, and the retained L3291 constructor. No cached result,
private input or saved polynomial is read. Precision exhaustion fails
explicitly. Every obligation remains active under Python optimization.
