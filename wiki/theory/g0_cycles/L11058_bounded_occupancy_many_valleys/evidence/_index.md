---
name: theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence
desc: "Exact constructions at three parameter values check closure, the root of the minimum, valley counts and the geometric occupancy bounds."
tags: []
sources: []
created: 2026-10-28T23:40:00Z
updated: 2026-10-28T23:44:47Z
---

# theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence

[[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_index|..]]

[[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence/main.py|main.py]]: ...

***

`main.py` constructs $(AB)^kA^d$ for $k=10,100,1000$ with the exact rule
in the statement. It checks $J=31,287,2843$, respectively, rational closure,
the formula for z, the minimum after the first A, exactly k strict valleys,
the uniform constants and the geometric bound on reciprocal occupancy.
Each rational source omits ordinary S. The construction and parameters are
explicit in the driver; no private inputs or cached results are read.

Run from the repository root:
`uv run --no-sync python -O wiki/theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence/main.py`.
The exact integer and gmpy2 rational checks take a few seconds and write no
files. They support the stated first tests; the proof, not these finitely
many parameters, supplies the unbounded family.
