---
name: theory/spine_potential/L10844_killed_head_charge_identities
desc: "The threshold-labelled head kernel retains its outgoing boundary and gives exact signed-defect and carry charges."
tags: []
sources: []
id: L10844
statement: |
  Use b, gamma, R, sigma and D from L10843. Put r(x)=lambda_ell(x)(x)^sigma,
  f_0(z,x)=b(z)1_(x=z), Kf(z,y)=1_(y>z/2)sum_(R(x)=y)r(x)f(z,x),
  f_g=K^g f_0, F_N=sum_(g<N)f_g, and U_(H,g)=sum_(z in B_H,x)f_g(z,x).
  Then KF_N=F_N-f_0+f_N. For 0<rho<1 and Delta_(H,g)=U_(H,g+1)-rho U_(H,g),
  (1-rho)sum_(g<N)U_(H,g)=U_(H,0)-U_(H,N)+sum_(g<N)Delta_(H,g).
  Writing C_R(x)=R(x)/(lambda_ell(x)(x)x)>=1, one also has
  sum_(g<N,z,x)f_g(z,x)x^(-sigma)[1-C_R(x)^(-sigma)1_(R(x)>z/2)]
  =sum_z b(z)z^(-sigma)-sum_(z,x)f_N(z,x)x^(-sigma).
  For every fixed rho in (0,1), sum_(H,g)max(Delta_(H,g),0)<infinity
  if and only if D<infinity. This identity supplies no bound on that budget.
status: proved
tier: 0
depends_on: [L10843]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10844_killed_head_charge_identities

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10844_killed_head_charge_identities/_proof|_proof]]: Finite head boundaries give a signed-defect telescope and a positive carry charge without a coercive norm estimate.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 supplies the fixed incoming law and exact head renewal]].

The [complete argument](_proof.md) records the scope and witnesses.

**Significance.** The [[research/spine_potential/late_source_green/sampled_heads/_index|sampled-head construction]] explains
the conditional route to L529 and the exact original-source correlation gap.

**How to verify.** Read the mathematical argument and the
[[research/spine_potential/late_source_green/sampled_heads/evidence/_index|evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/sampled_heads/evidence/main.py
```

Finite checks and floating diagnostics confer no independent tier or uniform estimate.

## Roadmap

The stated result is closed at author scope. The linked research sketch retains the complete late-head gap.
