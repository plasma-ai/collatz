---
name: theory/spine_potential/L8964_transported_two_window_identity
desc: "Transport before half descent pays two complete reset windows with every original ancestor and leaves an exact labelled tail."
tags: []
sources: []
id: L8964
statement: |
  Let nu and beta=59/200 be as in L8963, and let sigma,D,Q be the
  completed half-descent construction of L8953. Write
  ||a||_theta=sum_n a(n)n^theta and
  g(1)=(1+(3/2)^(1/4))/(1-(3/4)^(1/4)). Then
  b_tilde=sum_(j>=0)Q^j nu has
  ||b_tilde||_beta<=||nu||_beta/(1-2^(-1/4-beta))<infinity.
  For n>=2 put P2(n)=sum_(0<=t<min(sigma(n),2h(n)))lambda_t(n)^(1/4)
  and R2(n)=sum_(2h(n)<=t<sigma(n))lambda_t(n)^(1/4).
  The sum of b_tilde(n)P2(n) is finite, with reset-band decay exponent
  beta-log_2(3/2)/2>0. For M=sum_m v(m)sum_(t>=0)lambda_t(m)^(1/4)
  and E=sum_m v(m)sum_(t<h(m))lambda_t(m)^(1/4), the exact extended
  identity is M=E+b_tilde(1)g(1)+sum_(n>=2)b_tilde(n)P2(n)
  +sum_(n>=2)b_tilde(n)R2(n). Its first three terms are finite.
  Finiteness of the last term is not asserted.
status: proved
tier: 0
depends_on: [L8963, L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T16:50:37Z
---

# theory/spine_potential/L8964_transported_two_window_identity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8964_transported_two_window_identity/_proof|_proof]]: Transport before half descent pays two complete reset windows with every original ancestor and leaves an exact labelled tail. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination,
formal verification, or solution of L529 is asserted.

**Dependency roles.** [[theory/spine_potential/L8963_transported_seed_moment/_index|L8963 supplies the improved transported moment]]; [[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953 supplies the actual reset partition and source tail]].

The [complete argument](_proof.md) gives the hypotheses, boundaries and
scope. The [[research/spine_potential/late_source_green/transported_seed/evidence/_index|shared executable evidence]]
retains exact inputs, coefficient certificates and selected finite controls.
The finite checks do not replace the universal analytic arguments.

## Roadmap

The stated result is proved at author scope.
The [[research/spine_potential/late_source_green/transported_seed/_index|transported-source sketch]]
keeps the remaining all-horizon source-price estimate explicit.
