---
name: theory/spine_potential/L10879_flat_multiplier_fraction
desc: "Complete B12 multiplier energies refute the zero-allowance flat fraction for both quadratic and quartic age weights."
tags: []
sources: []
id: L10879
statement: |
  Use w,r=49/80,R,x_g,tau_g,gamma,lambda_t and B_H from L10864. For p in {2,4} set
  theta_g=(1+g/64)^p, rho_p=(66/64)^p,
  E_(H,N,p)=sum_(z in B_H)w(z)sum_(g<N,g<gamma(z))theta_g lambda_tau_g(z)^r,
  F_(H,N,p)=sum_(z in B_H)w(z)sum_(g<N,g+2<gamma(z))theta_g
  1_((x_(g+2)/x_g)^r>4/5)lambda_tau_(g+2)(z)^r.
  For every H>=12,N>=1 and p in {2,4},
  F_(H,N,p)<=(1/rho_p-4/5)E_(H,N+2,p).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10879_flat_multiplier_fraction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10879_flat_multiplier_fraction/_refutation|_refutation]]: Author argument for L10879 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_refutation.md](_refutation.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
