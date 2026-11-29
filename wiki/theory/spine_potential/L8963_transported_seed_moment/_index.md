---
name: theory/spine_potential/L8963_transported_seed_moment
desc: "Exact weighted parity products give the transported source a finite 59/200 moment and an explicit power-moment ceiling."
tags: []
sources: []
id: L8963
statement: |
  For positive shortcut Collatz put s=1/4, lambda_t(m)=3^o_t(m)/2^t,
  a(m)=2^v_3(m+1), B_K={m in positive integers:2^K<=m<2^(K+1)},
  v(m)=a(m)/(m+1)^(5/4), h(m)=floor(log_2 m), z(m)=T^h(m)(m),
  and nu(y)=sum_(z(m)=y)v(m)lambda_h(m)(m)^s.
  Let phi_p=(2^(-p)+(3/2)^p)/2, R_gamma=2*3^gamma/(1+3^gamma),
  r_gamma=(2/3)R_gamma^(log_2 3). If gamma>=0 and r_gamma<1,
  every K>=0 and deterministic 0<=p_i<=gamma satisfy
  Phi <= 2^(-K)sum_(m in B_K)a(m)product_(i<K)c_i(m)^p_i
  <= [1+R_gamma*r_gamma/(1-r_gamma)]Phi,
  where c_i is the actual branch slope and Phi=product_(i<K)phi_(p_i).
  In particular sum_y nu(y)y^(59/200)<infinity. For every real
  theta>=log_3(2^(3/2)-1)-1/4, sum_y nu(y)y^theta=infinity.
status: proved
tier: 0
lean: Collatz.L8963.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/spine_potential/L8963_transported_seed_moment

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8963_transported_seed_moment/_proof|_proof]]: Exact weighted parity products give the transported source a finite 59/200 moment and an explicit power-moment ceiling. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L8963.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. No independent examination or solution of L529 is asserted.

**Dependency roles.** The proof uses elementary finite integer parity and progression identities, with no unproved Green premise.

The [complete argument](_proof.md) gives the hypotheses, boundaries and
scope. The [[research/spine_potential/late_source_green/transported_seed/evidence/_index|shared executable evidence]]
retains exact inputs, coefficient certificates and selected finite controls.
The finite checks do not replace the universal analytic arguments.

## Roadmap

The stated result is proved at author scope.
The [[research/spine_potential/late_source_green/transported_seed/_index|transported-source sketch]]
keeps the remaining all-horizon source-price estimate explicit.
