---
name: theory/spine_potential/L10854_polynomial_age_head_reduction
desc: "Polynomial age retains exact outgoing boundaries and converts a source-priced two-window defect bound into the complete Green estimate."
tags: []
sources: []
id: L10854
statement: |
  Let p_g, w, B_H and W_H be the original sampled half-head data with
  sigma=7/20; put V_g=sum_(z in B_H)w(z)p_g(z)^q, q in {7/4,2},
  theta_g=((g+64)/64)^2, c=4/5, and
  Q_(H,q)(N)=sum_(g<N)theta_g*max(V_(g+2)-c*V_g,0).
  For every N>=0, sum_(g<N)(theta_g-c*theta_(g+2))*V_g equals
  W_H+theta_1*V_1-theta_N*V_N-theta_(N+1)*V_(N+1)
  +sum_(g<N)theta_(g+2)*(V_(g+2)-c*V_g).
  Moreover (191/1280)sum_(g<N)theta_g*V_g
  <=W_H+theta_1*V_1+(1089/1024)*Q_(H,q)(N).
  At q=7/4 one has V_1<=C*W_H*2^(H/4).
  If Q_(H,7/4)(infinity)<=C*W_H*2^(beta*H) uniformly for H>=12
  for some beta<5/16, then the complete late-head sum is finite,
  and L10851's conditional route gives L529. The decay exponent is
  delta=(4/7)*(5/16-max(1/4,beta))>0.
status: proved
tier: 0
depends_on: [L10851]
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10854_polynomial_age_head_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10854_polynomial_age_head_reduction/_proof|_proof]]: Polynomial age retains exact outgoing boundaries and converts a source-priced two-window defect bound into the complete Green estimate. Complete argument.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

The identity and the implication are proved at author scope. The uniform positive-defect bound is a separate open hypothesis.

**Dependency roles.** [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851 supplies the fixed incoming-law decoupling and conditional L529 consumer]].

The [complete argument](_proof.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
