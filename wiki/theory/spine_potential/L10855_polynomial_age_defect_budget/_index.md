---
name: theory/spine_potential/L10855_polynomial_age_defect_budget
desc: "The complete original-band polynomial-age defect budget is a sufficient uniform estimate whose arithmetic input remains open."
tags: []
sources: []
id: L10855
statement: |
  For the positive shortcut map, sigma=7/20,
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  R(x)=T^max(1,floor(log_2 x))(x), gamma(z)=min{g>=1:R^g(z)<=z/2},
  with gamma=infinity when there is no exit,
  tau_g the actual sample times, and q=7/4, put
  V_(H,g)=sum_(z in B_H)w(z)*1_(g<gamma(z))*lambda_tau_g(z)^(49/80),
  W_H=sum_(B_H)w, theta_g=((g+64)/64)^2, and
  Q_H=sum_(g>=0)theta_g*max(V_(H,g+2)-(4/5)*V_(H,g),0).
  There exist C<infinity and beta<5/16 such that
  Q_H<=C*W_H*2^(beta*H) for every H>=12.
status: open
depends_on: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10855_polynomial_age_defect_budget

[[theory/spine_potential/_index|..]]

***

**Standing.** OPEN. No proof or refutation of the uniform estimate is recorded.

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x; lambda_t(z)=3^o_t(z)/2^t. Put sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)), and
W_H=sum_(B_H)w. Let ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
and tau_g(z) be its actual successive sample times. Set

```text
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z),
V_(H,g,q)=sum_(z in B_H)w(z)p_g(z)^q.
```

The threshold belongs to the original z. Every source keeps its complete
actual future; an infinite head and its cycle tail are not removed.

[[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|The proved conditional reduction]] shows that this estimate would imply L529. Its finite first test is not a proof, and no K claim applies. [[theory/spine_potential/L10851_head_moment_decoupling/_index|The existential HEAD equivalence]] explains its polynomial pointwise demand. The signed full-b alternative L10849 is neither retired nor refuted.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

Prove or refute the stated uniform estimate while retaining every original source price and the complete head.
