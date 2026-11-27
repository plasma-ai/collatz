---
name: theory/models_computation/L5532_seeded_ternary_reset
desc: "A balanced ternary reset has a finite numerator-dependent stopping bound and escapes exactly for nonintegral seed corrections."
tags: []
sources: []
id: L5532
statement: |
  Let D>0 be odd with 3 not dividing D, and let c>0 be even with
  3 not dividing c. Choose epsilon in {-1,1} so D+epsilon*c is
  divisible by 3 and put n_1=(D+epsilon*c)/3. Thereafter choose
  eta_t in {-1,0,1} so n_t+2*eta_t*D is divisible by 3 and set
  n_(t+1)=(n_t+2*eta_t*D)/3. Every n_t is an odd integer.
  By depth 1+bit_length(abs(n_1)+D+1), the orbit reaches abs(n_t)<=D.
  It reaches 0<abs(n_t)<D if and only if D does not divide c;
  otherwise it reaches the boundary abs(n_t)=D and never enters.
  Moreover 3^t*n_t=alpha_t*D+epsilon*c with integer alpha_t.
  No stopping bound depending only on an upper bound for c/D exists:
  for every L>=1, D=3^L+2 and c=4*3^L+4 have 2<c/D<4 and
  first enter abs(n_t)<D at depth L+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# theory/models_computation/L5532_seeded_ternary_reset

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5532_seeded_ternary_reset/_proof|_proof]]: Parity, contraction to the boundary, the exact escape criterion, and a bounded-height delay family.

***

The [proof](_proof.md) separates escape from the numerator-dependent
time needed to reach it. The process makes no divisibility decision to
choose its digits. Its successful outcome nevertheless requires a
nonintegral correction, so it does not by itself exclude an integer cycle.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
proof is claimed. The
[[research/models_computation/constructive_cycle_residuals/evidence/_index|exact first tests]]
include the delay family and integral seeds. The
[[research/models_computation/constructive_cycle_residuals/selection_failures|selection analysis]]
explains why coprime corrections alone do not ensure escape and why the
literal coefficient construction in L5530 is a separate step.

## Roadmap

The stated reset criterion and stopping bound are proved. Producing a
nonintegral correction on every nonterminal word remains open.
