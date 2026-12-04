---
name: theory/models_computation/L7973_local_return_potential_obstruction
desc: |
  L7973: Logarithmic size, binary and ternary valuations, and bounded memory cannot supply a uniform local return decrease.
tags: []
sources: []
id: L7973
statement: |
  Let U,V and their critical return phase be as in L7972. There
  are no real numbers a,b,c, epsilon>0, and uniformly bounded
  real function psi(z,t), for which Phi(z,t)=a log(z)+b v_3(z)
  +c v_2(z)+psi(z,t) decreases by at least epsilon at every
  successful native U/V step with integer z>=3 and phase
  t in [1,4/3). The same conclusion holds when psi also carries
  any bounded history variable. Here v_p is the p-adic valuation
  of a positive integer, and the inequality is required on the
  full post-A source domain, without original-endpoint restrictions.
status: proved
tier: 0
depends_on: [L7972]
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:15:44Z
---

# theory/models_computation/L7973_local_return_potential_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7973_local_return_potential_obstruction/_proof|_proof]]: Three native source families force incompatible signs and contradict uniform local decrease.

***

**Standing.** Author-recorded proof, tier 0. No independent or formal
verification is claimed. The [three explicit families](_proof.md) defeat
this certificate even with arbitrary signs for its three coefficients.

**Dependency role.**
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972 supplies the exact U/V maps and phase]].
The counterfamilies are in its post-A integer source domain; they need
not obey additional prefix constraints from an original inverse endpoint.

The obstruction does not refute logarithmic lifetime. Its long finite
paths start from exponentially large integers, consistently with that
bound. A nonlocal arithmetic charge remains possible.

**How to verify.** Read the proof and run the
[[research/record_depth_duality/evidence/_index|finite evidence]], whose
`util/ordered_returns.py` checks the valuation and zero-correction families.

## Roadmap

The stated impossibility is proved at author standing. The
[[research/record_depth_duality/annular_cycles/return_rank|native rank-loss approach]]
retains unbounded source information; its quantitative estimate remains open.
