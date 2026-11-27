---
name: theory/models_computation/L1000_fair_pair_absorption/evidence
desc: "Exact finite clock, endpoint-transition, accessibility-word, sign-control and drift-constant checks."
tags: []
sources: []
created: 2026-10-24T15:03:39Z
updated: 2026-10-24T15:03:39Z
---

# theory/models_computation/L1000_fair_pair_absorption/evidence

[[theory/models_computation/L1000_fair_pair_absorption/_index|..]]

[[theory/models_computation/L1000_fair_pair_absorption/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root as stated on the claim card. It uses
exact integer and rational arithmetic and the existing transition helper at
`wiki/research/spine_potential/adjacent_pair_trace/evidence/util/state.py`.
Each transition is also compared with independently constructed positive
integer endpoints, so the clock check does not silently assume its recurrence.

The default and quick modes both check the complete declared finite scope:
all d from -24 through 24 and I from -256 through 256, plus high-valuation
fixtures with d in {-64,-32,-8,-1,0,1,8,32,64}, exponents in
{1,2,7,32,65,66,128,256}, and offsets -1,0,1 under both intercept signs.
Absorbing words are constructed for the central d=-12,...,12,
I=-128,...,128 grid and the fixtures with abs(I)>256. The word lengths also
satisfy a declared loose size bound on these finite fixtures; no global
word-length bound is inferred from this extra diagnostic or used in the tail proof.

The clock Poisson equation and c=-1 conjugacy are exact, including I=0 and
the valuation threshold. Explicit exceptions and the shared Checker preserve
failure under Python optimization. Products go to ignored `output/`.
No finite check proves the asymptotic result: the holding-clock, accessibility
and stopped-drift arguments on the proof page supply that theorem.
