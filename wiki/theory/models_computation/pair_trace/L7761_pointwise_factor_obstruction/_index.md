---
name: theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction
desc: "A weighted identity on one actual source cancels every noncyclotomic digit factor and refutes a pointwise factor potential with nonnegative cyclotomic costs."
tags: []
sources: []
id: L7761
statement: |
  For the positive shortcut Collatz orbit x_u=T^u(27), put
  lambda_u=3^o_u/2^u, s_u=log(lambda_u), and
  sigma=min{u>=1:lambda_u<1}. For any positive x write
  x+1=2^k*n with n odd, and B_x(t)=sum_j b_j(n)t^j, where b_j(n)
  are its binary digits. Consider functions
  F(x)=a*log(n)+b*k+sum_P c_P*nu_P(B_x), with a,b>=0, finitely
  many real c_P indexed by monic irreducible integer polynomials,
  and c_P>=0 for every cyclotomic P. Here nu_P is polynomial
  multiplicity and absent coefficients are zero. For every theta<=3/2,
  no such F satisfies
  s_(u+1)-s_u+F(x_(u+1))-F(x_u)<=theta*log((u+2)/(u+1))
  at every u>=0 with sigma>u+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:44:16Z
---

# theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction/_proof|_proof]]: An explicit weighted polynomial product leaves only two cyclotomic factors, with coefficient gain larger than the logarithmic allowance.

***

The coefficients can depend on source 27. Arbitrary signed noncyclotomic
costs do not remove the obstruction. The [proof](_proof.md) supplies a
finite weighted identity, rather than an optimizer's infeasibility report.

The weights do not assemble into consecutive four-step blocks. Thus the
[[research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector|ordered block repair with priced unit-circle terms]]
is outside this theorem. Its uniform coefficient bound remains open.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|exact replay]]
checks polynomial products directly, reconstructs all selected ordinary
states, and clears denominators in the strict comparison. It uses no
linear-programming verdict. No independent verification is asserted.

## Roadmap

The stated pointwise class is excluded. Nonlinear multiplicity prices,
time dependence, and consecutive block inequalities remain outside it.
