---
name: theory/g1_tower/L8886_logarithmic_formal_h1_words
title: "Logarithmic complete words separate two H1 height tests"
desc: "Explicit formal H1 words with balanced or quadratic-decaying source scales separate pointwise size, ordinary packing, and the remaining bank problem."
tags: []
sources: []
id: L8886
statement: |
  For beta in {0,2}, let d_j=8+floor(log2(j+1)/2), S_0=0,
  S_(j+1)=S_j+d_j, G_j=floor(log2(3^{S_j}/(2^{S_j}(j+1)^beta))),
  and g_j=G_(j+1)-G_j. Then d_j,g_j>=1 and the complete word
  product_j 1^{d_j}0^{g_j} satisfies formal H1 with attained discounted
  maxima. Its C_j=2^{G_j}(2/3)^{S_j} lies in
  (1/(2(j+1)^beta),1/(j+1)^beta].
  For beta=0 the real source diverges, its R_j is bounded, and its
  dyadic source is not a negative ordinary integer. Nevertheless one
  fixed positive integer x satisfies every pointwise inequality
  x>=2^{d_j}C_j-F_j. For beta=2 the real source converges and
  (x+F_j)/C_j is Theta(j^2) for each fixed positive x; neither the
  linear-height exclusion nor those pointwise inequalities decides
  whether its dyadic bank is a negative integer.
status: proved
tier: 0
depends_on: [L8883]
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# Logarithmic complete words separate two H1 height tests

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8886_logarithmic_formal_h1_words/_proof|_proof]]: Explicit formal H1 words with balanced or quadratic-decaying source scales separate pointwise size, ordinary packing, and the remaining bank problem.

***

Here $F_j$ and $R_j$ have the complete-source definitions in
[[theory/g1_tower/L8883_h1_source_ratio_exclusion/_index|the ordinary H1 height theorem]]. Formal H1 is a property of
the entire tape, not a claim that an ordinary integer realizes it.
The final undecided bank question is not a counterexample to L527.

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) contains the full argument.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining proof gap at its recorded
standing. Its limitations and the remaining whole-target obligations are
explicit in the linked research sketch.
