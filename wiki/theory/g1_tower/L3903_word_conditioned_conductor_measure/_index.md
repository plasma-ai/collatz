---
name: theory/g1_tower/L3903_word_conditioned_conductor_measure
desc: Conditioning on the original parity word changes inverse-head guard mass and prevents an unconditional tail estimate from excluding its actual source.
tags: []
sources: []
id: L3903
statement: |
  For shortcut T in Y=x+1 coordinates write F_w(Y)=(3^s Y+C_w)/2^t
  for a chronological parity word w. An inverse word v of length L and S
  odd letters has endpoint guard B_v=C_v*2^(-L)+3^S Z_3. Normalized Haar
  measure on the original endpoint ball B_w gives mass zero to an
  incompatible B_v, and mass 3^(-max(S-s,0)) to a compatible one.
  For c>=1 the unconditional Haar measure of endpoints admitting some
  inverse prefix with 3^S/2^L>=c is at most c^(-2); after conditioning on
  B_w the resulting upper bound is only min(1,3^s*c^(-2)). There is no
  uniform conditional decay in the original clock A_w=3^s/2^t:
  for every D>=3, all positive realizers n of w=1^D00 admit the
  smaller source u=(n-1)/2 through v=1^(D-1)01, of relative slope 1/2,
  with conditional guard mass one although A_w tends to infinity.
status: proved
tier: 0
lean: Collatz.L3903.claim
depends_on: []
created: 2026-10-27T20:16:18Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3903_word_conditioned_conductor_measure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3903_word_conditioned_conductor_measure/_proof|_proof]]: Proof of the exact statement and its scope for ordinary positive sources.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
is not independently reviewed. The declaration named in the `lean:`
field, `Collatz.L3903.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded.

This corrects the scope of endpoint counting. The valid unconditional
bound does not yield a cofinal admission estimate for a fixed original.
Even summable masses of disjoint new admissions would not show that any
source remains unadmitted; a partition can have total mass one.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|growing-bank construction]] explains how this
statement enters the whole-source descent sketch. Its
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/_index|finite evidence]] checks the displayed
identities and controls; the proof supplies the quantified statement.

## Roadmap

The stated result is closed at author standing. The construction still
needs a fully integral, paid head on the same hypothetical H1 source.
No occurrence theorem or solution of L527 is claimed.
