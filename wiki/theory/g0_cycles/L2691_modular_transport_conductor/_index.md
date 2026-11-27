---
name: theory/g0_cycles/L2691_modular_transport_conductor
desc: "The missing M conductor is an exact invariant obstruction to binary modular edits interleaved with literal transport."
tags: []
sources: []
id: L2691
statement: |
  Let e be a positive exponent word of length 2t and sum 2a, with
  D=2^a-3^t>0 and M=2^a+3^t. Let x be its closed rational unit source,
  f its reduced denominator, h_i=sum_(j=i)^(i+t-1)e_j-a,
  ell_i=max(-h_i,0), r_i=max(h_i,0), H_i=abs(h_i),
  alpha_i=e_i-ell_(i+1)+ell_i, P_i=2^ell_i*x_i,
  Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i and U_i=P_i-Q_i.
  Put N(q)=sum_(j=0)^(t-1)3^(t-1-j)*2^(sum_(k<j)alpha_k+q_j).
  A legal q is periodic modulo t, with 0<=q_i<=H_i and
  alpha_i+q_(i+1)-q_i>=1; its actual target satisfies
  2^alpha_i*R_(i+1)=3R_i+f*2^q_i with ordinary positive phases.
  Then f=f_D*f_M with f_D=gcd(f,D), f_M=gcd(f,M),
  den(S_i)=f_D and den(U_i)=f_M at every phase.
  In actual integer coordinates S_i^f=f*S_i, the operations
  (i,R)->(i,2R mod S_i^f) and literal legal transport
  (i,R)->(i+1,(3R+f*2^v_2(R))/2^alpha_i)
  preserve gcd(R,f_M)=1 when started at either actual source endpoint.
  Every actual legal periodic half target instead has
  R_0=f_M*N(q)/(D/f_D), with D/f_D dividing N(q).
  Consequently f_M>1 forbids any such construction from reaching a target.
  This also holds with modular sign, multiplication by three, or legal
  inverse literal steps adjoined. When f_M=1 the obstruction is empty;
  target acceptance does not follow.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T17:47:49Z
---

# theory/g0_cycles/L2691_modular_transport_conductor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2691_modular_transport_conductor/_proof|_proof]]: Prime-power conductor separation and an invariant for the actual modular/literal operations.

***

The [proof](_proof.md) establishes the denominator split and invariant for
the specified operations. **Standing:** author-recorded, tier 0.

**Conventions.** Physical indices are modulo 2t; target phases are modulo t.
The unit source satisfies 2^e_i*x_(i+1)=3x_i+1. Modular states have
integer 0<R<S_i^f. A literal edge is used only when its input and
output are integers in their phase intervals with valuations at most H
at both ends. An inverse literal edge means the reverse of such an edge.

The [shared evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index.md)
reconstructs all phases of sixteen controls and replays seven accepted
constructions. The finite checks do not prove universal acceptance when
the invariant disappears.

## Roadmap

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/modular_transport|The modular transport construction]] uses this exact gate to distinguish
missing full U from the still-open ordinary-S acceptance step. In
particular, the denominator-11 and denominator-24917 fixtures fail the
new operation for a proved invariant reason, not because their cofactors
exhaust M.
