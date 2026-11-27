---
name: theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure
desc: "Finite transfer closures characterize arbitrary proper readouts, and recurrent integer lifts give exact obstructions."
tags: []
sources: []
id: L5989
statement: |
  Fix deterministic state maps p(2n+b)=G_b(p(n)) from one initial
  state p(1), and let n~m mean equal binary length and equal state.
  Let Cl(n) be the least set containing n and closed under ~ and under
  the shortcut Collatz map at arguments at least 2. There exists a real
  readout R(L,p), finite on every reached state, for which W(n)=R(L(n),p(n))
  has finite sublevel sets and is weak on all those edges, if and only
  if every Cl(n) is finite. If one genuine finite segment v->c=T^s(v)
  has o odd steps and A=3^o>2^s, and some H has
  delta=bitlength(AH)-bitlength(H)-s>0, then the identities
  p(AH*2^(b-s)+c)=p(H*2^(b+delta)+v) for all sufficiently large b
  force an infinite closure and exclude every such readout.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:22:20Z
---

# theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/_proof|_proof]]: A least-closure criterion and a literal affine lift isolate the missing repeatability condition.

[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/evidence/_index|evidence/]]: Exact finite interface checks; the infinite mathematical arguments retain author standing.

[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/specializations|specializations]]: Common-reset counter maps and digit statistics admit explicit repeatable transfer pumps.

***

## Scope and argument

The [proof](_proof.md) includes the finite-closure equivalence and an
exact repeatable lift of one finite segment. The converse readout is
unrestricted and supplies no finite formula or algorithm. An infinite
transfer closure need not be a divergent native orbit: each equality
step may replace the represented integer.

[Reset and statistic specializations](specializations.md) give explicit
pumps for two retained rational state maps, for a uniform weight chamber
in every finite dimension, and for the combined statistic consisting of
popcount, exact trailing ones, and residue modulo 1728. The rational
maps are inputs from L5985, not a use of its asymptotic support theorem.

## Standing and verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks exact
segments, fixed states, prefix reset times and lifted integer equalities.
The symbolic all-b argument is separately supplied; finite samples alone
would not prove the repeated transfer. No independent examination is
retained, and no whole-target conclusion follows.

## Roadmap

The criterion and stated pumps have author proofs. A general repeatable
transfer for arbitrary sparse counter maps remains open. The
[[research/models_computation/weak_proper_interpretations/transfer_barriers/_index|barrier analysis]]
explains why state counting, a generic parameter draw, and large fibre
cardinality do not supply it.
