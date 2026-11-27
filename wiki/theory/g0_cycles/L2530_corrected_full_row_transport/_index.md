---
name: theory/g0_cycles/L2530_corrected_full_row_transport
desc: "A constant correction to simultaneous source-phase transport preserves every literal edge and the cyclic return."
tags: []
sources: []
id: L2530
statement: |
  Let m>=3 and b be odd integers, b nonzero, and let e and v be positive
  exponent words of the same length K and sum A. Let x be the rational
  mx+b cycle of e. Write E_j(i)=sum_{t=0}^{i-1} e_{j+t}, with cyclic source
  indices, and V(i)=sum_{t=0}^{i-1} v_t. If rational c_j and gamma satisfy
  sum_j c_j 2^{E_j(i)} = 2^{V(i)}[1+(m-2^{v_i})gamma/b] for 0<=i<K,
  then y_i=sum_j c_j 2^{E_j(i)-V(i)} x_{j+i}+gamma is the literal rational
  mx+b cycle of v, including its closing edge. If x is ordinary, gamma is
  an integer, and every reduced coefficient denominator is coprime to
  D=2^A-m^K, then every y_i is an odd integer. Positivity and rank decrease
  require separate hypotheses.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# theory/g0_cycles/L2530_corrected_full_row_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2530_corrected_full_row_transport/_proof|_proof]]: Proof of corrected simultaneous transport, literal closure and the localization integrality test.

***

The mass equations couple both incident returns at every actual source
phase. They give a closed target, rather than an integer seed followed by
an uncontrolled trajectory. The correction can remove an obstruction to
representing a chosen word; it does not choose that word or force descent.

**Standing.** Author-recorded proof, tier 0. No independent verification
or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/higher_support_literal_descent/evidence/_index|exact evidence]]
checks four full-support certificates, including cancellation of 186793
on the retained fifteen-phase source, and ordinary controls.

## Roadmap

The conditional transport identity is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/_index|ordinary-source descent sketch]]
still requires a source-conditioned choice of a nontrivial target of
smaller primitive rank.
