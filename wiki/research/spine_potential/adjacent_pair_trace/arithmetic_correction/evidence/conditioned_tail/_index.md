---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/conditioned_tail
desc: "Recomputed original-annulus survivor counts, exact binary projections, and positive and negative affine height cutoffs."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T01:38:01Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/conditioned_tail

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/conditioned_tail/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/conditioned_tail/main.py
~~~

The full check takes a few seconds. It uses the repository checker,
Python integer and rational arithmetic, and a local C compiler named
`cc` supporting `__uint128_t`. No package installation is required.
The retained C source is compiled on every run; its exact census checks
for overflow before every odd step. Compiler output is disposable in
`output/` here, or in a directory supplied with `--work-dir`.
All required inputs are embedded in the retained sources. A cached
executable or success log is never used as evidence.

The checked finite clauses are the residue/projection/backward-DP
identities for N=4,16 and horizons 12,16,20; the signed-depth
counterexamples; the conditional counts at N=16 and horizons 60,80;
the distinct descent and majorant-rejection times of 27 and 31; the
literal affine ceilings for all starts in (16,32] through time 80;
and the negative cycle's lower cutoff. The census covers every start
in (2^27,2^28] through time 259, stopping each at its first descent,
and checks the failed coefficient-three model with exact rational
probabilities. Every failed check exits nonzero, also under Python -O.

The owning research page proves the general identities and states
the surviving gaps. These finite checks establish no uniform mixing,
tail-cancellation, cumulative energy or convergence theorem.
