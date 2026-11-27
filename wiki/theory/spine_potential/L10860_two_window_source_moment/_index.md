---
name: theory/spine_potential/L10860_two_window_source_moment
desc: "The complete original-source second-window r-moment is bounded with source-band exponent 55/64, without a second parity average."
tags: []
sources: []
id: L10860
statement: |
  For the positive shortcut map, let R(x)=T^ell(x)(x),
  ell(x)=max(1,floor(log_2 x)), tau_2(z)=ell(z)+ell(R(z)),
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  W_H=sum_(z in B_H)w(z), and lambda_t(z)=3^o_t(z)/2^t.
  There exists an absolute C<infinity such that, for every H>=1,
  sum_(z in B_H)w(z)*lambda_tau_2(z)^(49/80)
  <=C*W_H*2^(55*H/64). The bound retains every original source
  and does not impose a first-half-exit survival condition.
status: proved
tier: 0
depends_on: [L10851, L10854]
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# theory/spine_potential/L10860_two_window_source_moment

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10860_two_window_source_moment/_proof|_proof]]: Complete original-weight Holder proof of the second sampled-window estimate.

***

**Standing.** Proved, author tier 0. The complete argument is author-recorded; no independent examination or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md). The estimate pays the initial positive defect in [[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|the finite-horizon consumer]]; it does not control the third or later sampled windows.

**Dependency roles.**
[[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851 supplies the normalization bounds for W_H]].
[[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|L10854 supplies the original-weight Holder moment and complete first-parity count]].

**Significance.** [[research/spine_potential/late_source_green/finite_horizon/_index|The finite-horizon source argument explains the consumer and remaining arithmetic gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|the exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py
```

Finite diagnostics prove no uniform estimate and confer no independent tier.

## Roadmap

No mathematical obligation remains for this estimate; later-window source correlations remain open.
