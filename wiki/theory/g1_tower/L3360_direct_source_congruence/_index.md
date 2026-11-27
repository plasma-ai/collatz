---
name: theory/g1_tower/L3360_direct_source_congruence
desc: "Independent parity congruence permits full rational source lifts; complete content, endpoint minima and actual-root pinning have exact formulas."
tags: []
sources: []
id: L3360
statement: |
  Let a>=3 be odd, eta in {1,-1}, and e>=1. The complete e-step
  parity prefix of the associated shortcut map
  certifies a chart residue rho and Gamma_e={(u,v):u*rho+v=0 mod 2^e}.
  Any rational source lift P of nonzero w=(u,v) in Gamma_e can be cleared and
  fully divided by endpoint content g=gcd(u,v), with normalized cost
  D(P)/g and precision e-v2(g) when positive. Its gain equals
  2^e*odd(g)/(D(P)*price). No old integral image membership is needed.
  For a positive nonconstant source with extreme partial sums s0<sn,
  the unconstrained lift cost is
  |(sn*u-v)/(sn-s0)|+|(v-s0*u)/(sn-s0)|.
  At an actual bank B=Y+s0>0, S=sn-s0, Z=B+S and m=2^e,
  the nonzero-value minimum D_min satisfies
  m<=Z*D_min<=m+Z*(1+2B/S); for prime a=3 or 5 the a-prime guard replaces the
  upper additive term by a times itself. Exact integer optimization
  is the finite k algorithm in the proof. For its endpoint Euclidean
  metric, m*S>B^2+Z^2 pins the shortest vectors to +/- (1,-B).
  The retained finite degree-181 certificate has over seventy paid bits
  at an incompatible formal bank; no arbitrary-H1 supplier is claimed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3360_direct_source_congruence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3360_direct_source_congruence/_proof|_proof]]: Independent parity congruence permits full rational source lifts; complete content, endpoint minima and actual-root pinning have exact formulas.

[[theory/g1_tower/L3360_direct_source_congruence/evidence/_index|evidence/]]: Exact complete-content certificate, direct-family comparisons and endpoint geometry.

***

Author-recorded, tier 0. The written argument and executable author checks have not received independent review. No whole-pillar proof is asserted.

The [proof](_proof.md) gives the stated scope and its limitations. The [evidence](evidence/_index.md) recomputes the declared finite checks.

## Roadmap

[[theory/g1_tower/L3357_adaptive_contact_payment/_index|Adaptive contact supplies optional rational lift metrics, with their own paid changes]].
The independent source congruence permits a larger integral direction family.
[[theory/g1_tower/L3361_sparse_source_value_countermodels/_index|The analytic countermodels delimit attempted bank-mismatch proofs]] and [[theory/g1_tower/L3362_formal_word_continuations/_index|the full-word continuation theorem prevents a uniform cutoff from being assumed]].
