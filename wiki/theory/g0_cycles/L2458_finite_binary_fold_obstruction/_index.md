---
name: theory/g0_cycles/L2458_finite_binary_fold_obstruction
desc: "Every finite affine fold closed under the full binary O,Z alphabet in the positive rational unit-slope class contains identity."
tags: []
sources: []
id: L2458
statement: |
  For F_e(x)=(3^e x+e)/2, let a literal affine state be
  sigma(x)=lambda*x+beta, where lambda>0 is a rational 2-adic unit
  and beta is a rational 2-adic integer. A bit transition emits
  f=(lambda*e+beta) mod2 and is defined by sigma_next F_e=F_f sigma.
  Every nonempty finite set of such states closed under both input
  blocks O=1 and Z=10 contains identity. Its O-fixed states are only
  x and 3x+2. If all slopes have the form a/(b*3^d), with a,b positive,
  coprime and prime to six and d integral, then a=b=1. This is a
  construction-class statement, not an exclusion of ordinary cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2458_finite_binary_fold_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2458_finite_binary_fold_obstruction/_proof|_proof]]: The complete author argument, precise coverage and controls.

[[theory/g0_cycles/L2458_finite_binary_fold_obstruction/evidence/_index|evidence/]]: Exact finite obligations and sign or multiplier controls for L2458.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete argument with its exact scope. The [evidence](evidence/_index.md)
recomputes the finite obligations and controls; no independent verification
or Lean warrant is claimed.

The [[research/g0_cycles/integral_return_folding/_index|whole-source
sketch]] uses this result only at its stated language or construction
class. It supplies no complete coverage of L526.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/g0_cycles/integral_return_folding/source_conditioned_targets|source-conditioned
supplier]] retains the missing ordinary cyclic coverage and the tested repairs.
