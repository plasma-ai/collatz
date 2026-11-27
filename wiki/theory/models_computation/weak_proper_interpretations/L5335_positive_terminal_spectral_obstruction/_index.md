---
name: theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction
desc: "Weak nonnegative canonical values with a positive terminal column have reachable block-sum radius at most two."
tags: []
sources: []
id: L5335
statement: |
  Let F,T be finite nonnegative real square matrices, alpha a nonzero nonnegative row and beta a strictly positive column. Assume every row of T is nonzero. Delete states not reachable from alpha by words in F,T. If W(n)=alpha*A_b(n)*beta satisfies W(n)>=W(C(n)) for every n>=2, then the spectral radius of F+T on the retained states is at most 2. In particular no tuple satisfying the L5327 criterion, including its strict row-growth condition, exists in any finite dimension.
status: proved
tier: 0
lean: Collatz.L5335.claim
depends_on: ["L5334", "L5327", "L5326"]
created: 2026-10-27T00:20:00Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_proof|_proof]]: Author proof with exact hypotheses, integral comparisons, and stated limits.

[[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/evidence/_index|evidence/]]: Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument.

***

## Statement and consequence

Use row products in actual most-significant-first order, with F for 0,
T for 1, and b(n) omitting the leading 1. The theorem requires positive
beta and no zero row of T, but no carry relation, irreducibility,
invertibility, rank bound or growth premise. If strict row growth
F1,T1>=lambda1 with lambda>1 is imposed, the reachable block sum has
radius at least 2lambda. Thus L5327 has no model.

This rules out the nonnegative carry-construction branch, including its
singular and reducible strata. It leaves polynomial properness at radius
2 and terminal columns with zeros outside its conclusion. It does not
exclude all nonnegative rational series or prove boundedness.

Reachability is essential: F=T=diag(1,100), alpha=(1,0), beta=(1,1)^T
gives W=1 while the untrimmed radius is 200. Terminal positivity is also
essential: W(n)=1+n*1_(3 divides n) is weak and nonnegative rational,
with block-sum radius 4 in its natural representation and zeros in the
terminal column. It is not proper on units. The proof describes that
representation and the [[research/models_computation/weak_proper_interpretations/inverse_period_boundaries|boundary examples]]
record the false shortcuts that the proof avoids.


## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent
whole-statement examination. The declaration named in the `lean:` field,
`Collatz.L5335.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states
both parts of the statement field, the spectral bound on the retained states
and the nonexistence of L5327 tuples. Its proof follows the periodic bound
through the normal periods of
[[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|L5334]],
reaches a critical class through a Cesàro limit of the normalized masses
rather than through longest critical chains, and uses the row-series
definitions of
[[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|L5326]].
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. Its finite
evidence tests the explicitly described identities and examples; it does not
verify the asymptotic proof.
From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/evidence/main.py`.
The checker also works under `python -O` and resolves inputs relative to
its own file. It uses no solver or cached success record.

## Roadmap

The stated result has no remaining mathematical gap at author standing.
The [[research/models_computation/weak_proper_interpretations/_index|boundedness construction]] remains open.
