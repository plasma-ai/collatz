---
name: theory/spine_potential/L10863_flat_energy_fraction
desc: "The shifted flat-age orbit-ratio energy can exceed the proposed zero-allowance contraction fraction on a complete source band."
tags: []
sources: []
id: L10863
statement: |
  For the positive shortcut map, let R(x)=T^max(1,floor(log_2 x))(x),
  x_g(z)=R^g(z), gamma(z)=min{g>=1:x_g(z)<=z/2}, with infinity allowed,
  r=49/80, w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  theta_g=((g+64)/64)^2, and Psi_g(z)=1_(g<gamma(z))*(x_g(z)/z)^r.
  Put E_H(M)=sum_(g<M)theta_g*sum_(z in B_H)w(z)*Psi_g(z).
  Let F_H(N) be the sum of theta_g*w(z)*(x_(g+2)(z)/z)^r over
  z in B_H and 0<=g<N satisfying g+2<gamma(z) and
  (R^2(x_g(z))/x_g(z))^r>4/5.
  For every H>=12 and N>=1, F_H(N)<=(764/5445)*E_H(N+2).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# theory/spine_potential/L10863_flat_energy_fraction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10863_flat_energy_fraction/_refutation|_refutation]]: Complete B_12 rational radical intervals refute the zero-allowance flat-energy fraction.

***

**Standing.** Refuted, author tier 0. The exact counterexample and reproducible checks have no independent examination.

The [_refutation.md](_refutation.md) gives the exact counterexample. This scoped failure does not refute the fixed-source Green construction or an estimate with a source-paid additive allowance.

**Significance.** [[research/spine_potential/late_source_green/finite_horizon/_index|The finite-horizon source argument explains the consumer and remaining arithmetic gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|the exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py
```

Finite diagnostics prove no uniform estimate and confer no independent tier.

## Roadmap

The displayed statement is refuted; no proof obligation remains for this refutation. The linked research preserves the valid repair and its open estimate.
