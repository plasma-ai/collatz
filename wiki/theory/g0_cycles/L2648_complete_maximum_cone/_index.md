---
name: theory/g0_cycles/L2648_complete_maximum_cone
desc: "An exact positive-cofactor cone describes all same-count maximum decreases; continuous feasibility does not supply a dyadic integral word."
tags: []
sources: []
id: L2648
statement: |
  Let a>1 and b be odd integers, with b nonzero, let e be a positive
  exponent word of length K>1 and sum A, and let D=2^A-a^K with b/D>0.
  Put S_i=sum_(j<i)e_j, f_i=2^S_i, and use the ordered monomial basis
  Y^(K-1-i) of Q[Y]/(Y^K-2^A). Let H=(Y-a)^(-1) and
  B=b*diag(f)^(-1)*H*diag(f). All entries of B are positive and
  B*1=x, the positive rational cycle states of e at forcing b.
  For any positive u and g=diag(f)*u, the target ratios are
  y_i=(B*u)_i/u_i. Thus max(y)<M=max(x) iff B*u<M*u componentwise.
  If x is nonconstant, lambda=2^(A/K), beta=b/(lambda-a) and
  u_i=lambda^i/f_i satisfy this strict inequality, with
  min(x)<beta<M. A dyadic vector g_i=2^h_i with integers
  0=h_0<h_1<...<h_(K-1)<A decodes to a positive literal integer
  target exactly when E divides rho_v(a), E=abs(D)/gcd(abs(D),abs(b)).
  The cone criterion applies at every count gcd and retains the entire
  coefficient algebra. It does not assert the existence of such an
  integral dyadic word in the strict cone.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2648_complete_maximum_cone

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2648_complete_maximum_cone/_proof|_proof]]: Proof of the exact maximum cone, positive eigenvector and full discrete integrality criterion.

***

For word coefficients f, the strict maximum condition is a positive linear
inequality in the coordinate ratios g/f. It removes the sufficient bounded
height caps without weakening target integrality.

**Standing.** Author-recorded proof, tier 0. Read [_proof.md](_proof.md).
No independent review, ordinary-source selector or whole-cycle exclusion is
claimed. The [[research/g0_cycles/trace_integrality/selection_geometry/_index|selection sketch]] explains the discrete gap.

**Verification.** The proof is algebraic. Exact finite instances and controls
are checked by the [[research/g0_cycles/trace_integrality/selection_geometry/evidence/_index|shared evidence entry point]].

## Roadmap

The stated positive-cofactor cone characterization is closed at author standing (tier 0; no independent review or Lean formalization). Bridging continuous cone feasibility to discrete dyadic integral words on ordinary sources in [[research/g0_cycles/trace_integrality/selection_geometry/_index|the selection-geometry sketch]] remains open.
