---
name: theory/g1_tower/L3164_two_vector_squarefree_selection
desc: |
  Two independent short lattice vectors and a bounded squarefree-pencil criterion, with the common-factor condition explicit.
tags: []
sources: []
id: L3164
statement: |
  If Lambda is a full-rank subgroup of Z^N of index d, N>=2, and
  B>=1 is an integer satisfying (B+1)^(N-1)>d, then Lambda contains
  two linearly independent vectors of coefficient sup norm at most B.
  If p,q in Z[X] are linearly independent, have degree at most n>=1,
  and their gcd over Q is squarefree, then p+tq is squarefree for some
  integer t in {0,...,2n-2}; its coefficient 1-norm is at most
  (2n-1) max(||p||_1,||q||_1). A common repeated factor cannot be
  removed by any such pencil. The lattice assertion alone does not
  imply the squarefree-gcd hypothesis.
status: proved
tier: 0
lean: Collatz.L3164.claim
depends_on: []
created: 2026-10-26T08:39:05Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3164_two_vector_squarefree_selection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3164_two_vector_squarefree_selection/_proof|_proof]]: Two independent short lattice vectors and a bounded squarefree-pencil criterion, with the common-factor condition explicit.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
is not independently reviewed. The declaration named in the `lean:` field,
`Collatz.L3164.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. The finite
exact checks exercise the formulas and their controls; no asymptotic
conclusion is inferred from a finite table.

**Application.** The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|aligned-lattice argument]]
uses this criterion with the volume bound of L3000 and first-derivative
loss of L3001. Cofinal full rank and arithmetic escape from a common
repeated factor remain separate missing hypotheses. No strict-weakness
or keystone classification is asserted.

**How to verify.** Read the proof and run the common
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/_index|exact evidence for the normalized-tail constructions]]
from the repository root as documented there. It includes both positive and
negative controls and retains the same original bank throughout.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|whole-target sketch]] keeps primitive-content growth,
cofinal selection, and arbitrary-H1 coverage separate from this proposition.
