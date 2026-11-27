---
name: theory/spine_potential/L10861_finite_source_tail_defect
desc: "The signed original-source defect after the paid initial windows remains open through the source-dependent finite horizon."
tags: []
sources: []
id: L10861
statement: |
  For the positive shortcut map, let R(x)=T^ell(x)(x),
  ell(x)=max(1,floor(log_2 x)), tau_g(z) be the actual sample times,
  gamma(z)=min{g>=1:R^g(z)<=z/2}, with infinity allowed,
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  W_H=sum_(B_H)w, r=49/80, theta_g=((g+64)/64)^2,
  V_(H,g)=sum_(z in B_H)w(z)1_(g<gamma(z))lambda_tau_g(z)^r,
  lambda_t(z)=3^o_t(z)/2^t, and N_H=2^ceil(5H/8).
  There exist C<infinity, beta<7/8 and H0 such that for every H>=H0,
  sum_(1<=g<N_H)theta_g*max(V_(H,g+2)-(4/5)V_(H,g),0)
  <=C*W_H*2^(beta*H).
status: open
depends_on: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# theory/spine_potential/L10861_finite_source_tail_defect

[[theory/spine_potential/_index|..]]

***

**Standing.** OPEN. No proof or refutation of the uniform estimate is recorded.

[[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|The finite-horizon consumer proves that this estimate would imply L529]]. Its finite first tests do not prove uniformity. Necessity for L529 is unknown; no K claim applies.

**Significance.** [[research/spine_potential/late_source_green/finite_horizon/_index|The finite-horizon source argument explains the consumer and remaining arithmetic gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|the exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py
```

Finite diagnostics prove no uniform estimate and confer no independent tier.

## Roadmap

Prove or refute the stated bound on the actual original-source law, beginning with the third sampled window at g=1.
