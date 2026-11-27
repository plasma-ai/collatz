---
name: theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment
title: "A source-quarter payment above twelve actual ancestors"
desc: "A fixed pair of length-28 words yields an infinite guarded class with all twelve actual ancestors above the original and an incoming source of rank R/4."
tags: []
sources: []
id: L5282
statement: "Let i>=23 be odd, w>0, gcd(w,6)=1, R=2^i*w and U=3^i*w=8680203 mod2^29. For W=EOEEEOEOOOEEEEOEEEOOEOEEEEEO and V=EOEOOEOEEEOOEEEOEOEEOOEEOOEE, both length 28 with constant 422849469, the literal heads R-1 and R/4-1 meet by O^i W and O^(i-2) V. W traverses twelve complete actual P returns, all of ranks strictly above R, with original even cost 18; V gives M_16(P^12(R))<=R/4. For every d>=1, infinitely many such R also satisfy R=2 mod3^(2d) and hence M_(d+1)(P(R))=R."
status: proved
tier: 0
depends_on: [L5273, L5274, L5280, L5281]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# A source-quarter payment above twelve actual ancestors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_proof|_proof]]: A fixed pair of length-28 words yields an infinite guarded class with all twelve actual ancestors above the original and an incoming source of rank R/4.

***

The [proof](_proof.md) is author-recorded, tier 0. The stated
scope does not settle the universal smaller-source supplier or Collatz.

**Dependency roles.** [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies faithful canonical endpoints and the unique parent return]]; [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274 supplies the complete weighted child grammar]]; [[theory/models_computation/source_elimination/L5280_positive_ghost_minimum_bounds/_index|L5280 supplies the congruence lower bound at the first actual ancestor]]; [[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281 supplies the affine word decoder and exact native integrality]].

## Roadmap

The stated proposition is proved here. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
explains its role and the remaining unchanged-source coverage gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The evidence scope]] distinguishes finite
witness checks from the written proofs for all parameters.
