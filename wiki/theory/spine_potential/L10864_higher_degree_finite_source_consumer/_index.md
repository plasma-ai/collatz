---
name: theory/spine_potential/L10864_higher_degree_finite_source_consumer
desc: "A higher polynomial age weight enlarges the finite source allowance, and estimates on infinitely many bands suffice for nondivergence."
tags: []
sources: []
id: L10864
statement: |
  Let T be the positive shortcut map, ell(x)=max(1,floor(log_2 x)),
  R(x)=T^ell(x)(x), x_g=R^g(z), tau_g its actual times,
  gamma(z)=min{g>=1:2x_g<=z}, infinity allowed, lambda_t=3^o_t/2^t,
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  W_H=sum_(B_H)w, r=49/80, V_(H,g)=sum_(z in B_H)w(z)
  1_(g<gamma(z))lambda_tau_g(z)^r, D_(H,g)=[V_(H,g+2)-(4/5)V_(H,g)]_+,
  and N_H=2^ceil(5H/8). Fix integers p>=2,G>=1 with
  (4/5)((G+2)/G)^p<1, and put theta_g=(1+g/G)^p.
  If there are C<infinity, beta<5(p+1)/8-1 and an infinite set S of
  positive band indices such that sum_(g<N_H)theta_g D_(H,g)
  <=C W_H2^(beta H) for H in S, then all sufficiently large H in S
  have gamma(z)<N_H for every z in B_H, and L529 holds.
  If S contains all sufficiently large indices, every orbit enters a
  fixed finite set and only finitely many positive cycles exist.
status: proved
tier: 0
depends_on: [L10851, L10854, L10859]
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10864_higher_degree_finite_source_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10864_higher_degree_finite_source_consumer/_proof|_proof]]: Author argument for L10864 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Dependency roles.** [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851 supplies the original-weight band upper and atomic lower bounds]]. [[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|L10854 supplies the finite two-age identity and first-window price]]. [[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|L10859 supplies the endpoint-floor and finite-horizon carry estimate]].

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
