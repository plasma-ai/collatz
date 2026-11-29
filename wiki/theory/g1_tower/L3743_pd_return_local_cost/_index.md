---
name: theory/g1_tower/L3743_pd_return_local_cost
desc: Two literal positive sources have successive globally present-dominated deep run starts and a complete return whose original logarithmic mass increases by more than one third.
tags: []
sources: []
id: L3743
statement: |
  For the positive shortcut ternary map, put d_t=v2(x_t+1) and
  sigma_t=3d_t-2t. A time t is present-dominated when sigma_t>=sigma_j
  for all j>=t. For (D,n) equal to (16,9785245695) or
  (64,28421783759099645432693444557934690303), the run starts
  0 and D+1 are successive present-dominated odd-run starts of the
  same source n, both of depth D. Their intervening even gap is one
  and clearance 3D-2 is respectively 46 or 190. For
  M_N=integral log(1+|sum_(t<N)s^t u^x_t|^2), their complete return
  from cut 1 to cut D+2 satisfies
  M_(D+2)-M_1>=log((15+sqrt(221))/20)>1/3.
  These actual sources reach 1 at times 268 and 1193, respectively.
  Thus the stated finite pd and clearance conditions do not imply
  nonpositive local mass increments. No divergent H1 orbit, arbitrary-D
  pd family, or failure of cumulative source-dependent payment is asserted.
status: proved
tier: 0
lean: Collatz.L3743.claim
depends_on: []
created: 2026-10-28T07:45:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3743_pd_return_local_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3743_pd_return_local_cost/_proof|_proof]]: A modular construction gives the two deep runs, a ternary envelope certifies their entire pd futures, and the first three complete causal rows force positive return mass.

[[theory/g1_tower/L3743_pd_return_local_cost/evidence/_index|evidence/]]: Two exact modular sources, their finite discounted-depth maxima and a rigorous all-future envelope, with the causal energy calculation.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) combines
exact finite orbits with an infinite tail inequality and a causal-row
mass bound. The [evidence](evidence/_index.md) rechecks the orbit and
tail obligations, without numerical Haar integration or independent
verification. The declaration named in the `lean:` field,
`Collatz.L3743.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states and proves every assertion of the claim,
including the Haar-integral lower bound. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

**Relation to the construction.**
[[theory/g1_tower/L3742_zero_row_schur/_index|L3742 retains full mixed corrections and their signed source update]].
The present examples require that update to allow local losses. They
do not refute its cumulative estimate under divergent H1.

**Roadmap.** The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/coset_transport|remaining source mass estimate]]
must use more than the displayed finite pair conditions, or compensate
their cost across returns. No whole-target conclusion is claimed.
