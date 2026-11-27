---
name: theory/spine_potential/L10870_even_return_source_identity
desc: "An exact even-return identity retains every original source price, prefix clock and outgoing boundary."
tags: []
sources: []
id: L10870
statement: |
  For T(x)=x/2 on even x and (3x+1)/2 on odd x, write
  lambda_t(z)=3^o_t(z)/2^t and G_N(z)=sum_(t<N)lambda_t(z)^(1/4).
  Put e=2^(-1/4), o=(3/2)^(1/4), C0=1/(o-1), a0=(o-e)/(o-1),
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4). For positive even E define
  l(E)=v_2(E+2)-1, S(E)=3^l(E)(E+2)/2^(l(E)+1)-1,
  b(E)=(3^l(E)/2^(l(E)+1))^(1/4), E_g=S^g(E),
  tau_G(E)=sum_(g<G)(l(E_g)+1), and B_G(E)=product_(g<G)b(E_g).
  For every G>=0, G_tau_G(E)(E)+C0=a0 sum_(g<G)B_g(E)+C0 B_G(E).
  For each original positive z let a(z)=v_2(z+1), E(z)=T^a(z)(z),
  zeta(E)=sum_(z:E(z)=E)w(z)o^a(z), and
  sigma(E)=(3/2)^((7/4)v_3(E+1))/(E+1)^(3/2).
  Then zeta(E)<=7 sigma(E), and, in the extended nonnegative reals,
  sum_z w(z)[G_(a(z)+tau_G(E(z)))(z)+C0]
  =sum_E zeta(E)[a0 sum_(g<G)B_g(E)+C0 B_G(E)].
  The exact transfer of positive masses by S with multiplier b is
  (P f)(Y)=sum_(0<=l<=v_3(Y+1))(3^l/2^(l+1))^(1/4)
  *f(2^(l+1)(Y+1)/3^l-2) for positive even Y.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10870_even_return_source_identity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10870_even_return_source_identity/_proof|_proof]]: Author argument for L10870 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
