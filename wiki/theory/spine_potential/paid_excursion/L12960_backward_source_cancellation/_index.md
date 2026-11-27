---
name: theory/spine_potential/paid_excursion/L12960_backward_source_cancellation
title: "L12960: Backward carry cancellation pays a different scalar until the multiplier vanishes"
desc: "Backward carry cancellation pays a different scalar until the multiplier vanishes."
tags: []
sources: []
id: L12960
statement: |
  For an actual integer shortcut orbit, let c be integral and supported
  on [J,J+K], S=sum c_j X_j, P=sum c_j lambda_j, and
  B_k=sum_(j>=k)c_j b_(j-k)3^(O_j-O_(j-k+1)). Then
  S=mP+sum_(k>=1)16^(-k)B_k. If J>=s and B_1,...,B_s vanish,
  v3(S-mP)>=min_(J<=j<=J+K)(O_j-O_(j-s))=:r. Forward h carry rows
  give 16^h|S. If P=0, the same nonzero S is divisible by 16^h 3^r.
  But on a nonnegative finite-Gamma carry sequence, source-normalized
  beta with those forward rows and sum beta=0 satisfies
  ||beta||_1>=1/(Gamma-Gamma_(h+J)); thus this cancellation cannot
  provide uniformly bounded critical energy as h tends to infinity.
  An l1 vector annihilating all left and zero-extended right shifts of
  a nonzero nonnegative summable carry sequence has source pairing zero.
status: proved
tier: 0
depends_on: [L12959]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T04:53:20Z
---

# L12960: Backward carry cancellation pays a different scalar until the multiplier vanishes

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12960_backward_source_cancellation/_proof|_proof]]: Backward carry cancellation pays a different scalar until the multiplier vanishes.

***

The [complete author argument](_proof.md) is recorded at tier 0.
There is no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959 supplies the actual-source normalization and forward binary payment]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact evidence and its finite scope]] retain
the required original sources, vectors, endpoints and controls. The analytic
proofs are textual; finite checks do not prove an asymptotic estimate.

## Roadmap

The stated assertion is proved at author scope. It supplies no native
asymptotic upper payment. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/_index|The full source-payment argument]]
states the remaining gap and the tested repairs.
