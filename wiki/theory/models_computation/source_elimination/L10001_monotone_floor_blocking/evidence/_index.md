---
name: theory/models_computation/source_elimination/L10001_monotone_floor_blocking/evidence
desc: "Identity and threshold on actual orbits, the meeting criterion against direct constants, center limits and blocked counts."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10001_monotone_floor_blocking/evidence

[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|..]]

[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10001_monotone_floor_blocking/evidence/main.py

The entry point uses the fixed random seed 10001. It checks part (i) along actual orbits of 3^A-10 for
A=6,10,...,258, of random positive and negative integers and of rational
O^kE centers; parts (ii) and (iii) on the same orbits; the interval
property on300 random 2-adic sources; part (iv) against directly
composed affine constants on4000 random residues and offsets and on the
retained meetings at j=0,8,31 of the terminal progression; part (vi) for
k=4..29; and part (vii) through fourteen blocks, with an exact rational
lower bound for the dimension. Part (viii)'s unbounded entropy estimate
is proved on the proof page, not inferred from the finite counts. The evidence also recomputes the
number of residues Y=9 modulo16 modulo2^T blocked through clock T for
T=8,10,...,20: 16, 63, 244, 889, 3193, 11597, 40577. All arithmetic is
exact. The checks supplement the proof and award no independent
verification. Dependencies are the standard library and the repository
tools package. Expected runtime is under ten seconds. All checks remain
active under `python -O` and a failure exits nonzero.
