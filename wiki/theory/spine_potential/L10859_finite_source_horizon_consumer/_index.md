---
name: theory/spine_potential/L10859_finite_source_horizon_consumer
desc: "A finite original-source polynomial-age defect budget implies eventual periodicity by an integer endpoint-floor and carry argument."
tags: []
sources: []
id: L10859
statement: |
  For the positive shortcut map T, let R(x)=T^ell(x)(x),
  ell(x)=max(1,floor(log_2 x)), tau_g(z) be the actual sample times,
  gamma(z)=min{g>=1:R^g(z)<=z/2}, with infinity allowed,
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  W_H=sum_(B_H)w, r=49/80, theta_g=((g+64)/64)^2,
  V_(H,g)=sum_(z in B_H)w(z)1_(g<gamma(z))lambda_tau_g(z)^r,
  lambda_t(z)=3^o_t(z)/2^t, and N_H=2^ceil(5H/8).
  If there exist C<infinity, beta<7/8 and H0 such that, for every H>=H0,
  sum_(1<=g<N_H)theta_g*max(V_(H,g+2)-(4/5)V_(H,g),0)
  <=C*W_H*2^(beta*H), then gamma(z)<N_floor(log_2 z) for every
  sufficiently large positive integer z, and every positive integer
  T-orbit is eventually periodic.
status: proved
tier: 0
depends_on: [L10851, L10854, L10860]
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# theory/spine_potential/L10859_finite_source_horizon_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10859_finite_source_horizon_consumer/_proof|_proof]]: Complete author proof that a finite source-priced defect estimate forces half-descents and eventual periodicity.

***

**Standing.** Proved, author tier 0. The complete argument is author-recorded; no independent examination or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md). The conclusion is conditional on [[theory/spine_potential/L10861_finite_source_tail_defect/_index|the open finite-source tail estimate]]. It does not prove the original fixed-v norm or the complete diagonal Green sum finite.

**Dependency roles.**
[[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851 supplies the exact original-weight upper and lower band bounds]].
[[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|L10854 supplies the finite polynomial-age identity and first-window source bound]].
[[theory/spine_potential/L10860_two_window_source_moment/_index|L10860 pays the omitted g=0 positive defect]].

**Significance.** [[research/spine_potential/late_source_green/finite_horizon/_index|The finite-horizon source argument explains the consumer and remaining arithmetic gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|the exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py
```

Finite diagnostics prove no uniform estimate and confer no independent tier.

## Roadmap

The stated implication is proved at author standing. The uniform hypothesis remains open.
