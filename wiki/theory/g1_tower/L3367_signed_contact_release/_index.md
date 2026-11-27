---
name: theory/g1_tower/L3367_signed_contact_release
desc: "Exact signed root, transverse and shear evolution under contact and degree release, with a finite actual deep-block counterexample."
tags: []
sources: []
id: L3367
statement: |
  For a positive-definite two-dimensional minimum-lift metric Q at
  bank Y, put r=(1,-Y), t=(0,1), alpha=Q(r,r), theta=Q(r,t)/alpha,
  gamma^2=detQ/alpha. A new contact functional with positive free
  energy delta and old minimum-lift values p=b(r),q=b(t) has
  R=p^2/(delta*alpha), B=(q-theta*p)^2/(delta*gamma^2), and updates
  alpha by 1+R, gamma^2 by (1+R+B)/(1+R), theta by the signed
  increment in the proof. An isometric degree release with independent
  retained rows has Q_new^-1=Q^-1+v*v^t/kappa and updates alpha
  by (1+B)/(1+R+B), gamma^2 by 1/(1+B), with its signed shear
  increment specified in the proof. These identities compose on
  arbitrary admissible mixed paths. For the full actual seed-4095
  source, fixed n=16 and contact N=17 to 29, the factor in
  alpha/gamma^2 lies strictly between 1/8 and 1/6. A complete
  deep-run contact block therefore need not have nonnegative ratio
  gain. No cofinal H1 conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:17:06Z
---

# theory/g1_tower/L3367_signed_contact_release

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3367_signed_contact_release/_proof|_proof]]: Exact signed root, transverse and shear evolution under contact and degree release, with a finite actual deep-block counterexample.

[[theory/g1_tower/L3367_signed_contact_release/evidence/_index|evidence/]]: Exact re-runnable author evidence for L3367, with full source and primitive payment.

***

Author-recorded, tier 0. The complete argument and exact author checks
have not received independent review. No proof of L527 is asserted.

The [proof](_proof.md) states the conventions, controls and exact
limitations. The [evidence](evidence/_index.md) recomputes the finite
checks from the full source.

## Roadmap

The signed metric evolution is proved. Universal nonnegative deep-block gain is false. The live estimate must use H1 on cofinal blocks while controlling root, transverse and shear terms together and paying primitive congruence precision.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/_index|The ordered-block sketch retains the actual bank, full primitive price and unresolved cofinal estimate]].
