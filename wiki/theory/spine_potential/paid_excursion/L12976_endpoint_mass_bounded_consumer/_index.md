---
name: theory/spine_potential/paid_excursion/L12976_endpoint_mass_bounded_consumer
title: "L12976: Endpoint mass and the bounded-offset consumer"
desc: "Endpoint mass and the bounded-offset consumer."
tags: []
sources: []
id: L12976
statement: |
  For one positive native shortcut-three source m, let p_n=3^o_n,
  lambda_n=p_n/2^n and p_n(m+1)+c_n=2^n(x_n+1). For a nonempty
  initial offset cylinder (L_n,U_n) in the window (0,B), put
  beta_n=lambda_n(U_n-L_n) and Z_n=2^n[1/(m+1+L_n)-1/(m+1+U_n)].
  Then L_n=c_n/p_n and Z_n=p_n beta_n/[(x_n+1)(x_n+1+beta_n)].
  For B>=3/2 a forced parity choice leaves both endpoints unchanged.
  If an infinite admitted offset sequence satisfies 0<t_n<=M, then
  for every B>7M/3+1, beta_n>1 and
  Z_n>(4/3)^n/(m+1+B)^2. Thus a uniform finite bound on Z_n for
  that unchanged source and window excludes every bounded-offset survivor.
  On coefficient-live prefixes, the conjectured upper bound Z_n<=2^(4B)
  for all B>=3/2 would also exclude offsets with max_(k<=n)t_k=o(n).
status: proved
tier: 0
depends_on: [L12965]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:18:04Z
---

# L12976: Endpoint mass and the bounded-offset consumer

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12976_endpoint_mass_bounded_consumer/_proof|_proof]]: Author argument for the stated scope of L12976.

***

The [complete author argument](_proof.md) has tier 0 standing.
There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion/_index|L12965 supplies the exact lower bound on every coefficient ratio of a bounded-offset word]].

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact local evidence]] reconstructs the finite witnesses
and mathematical inputs. It awards no independent tier or asymptotic conclusion.

## Roadmap

The stated finite or conditional result has a complete author argument.
[[research/spine_potential/paid_excursion/offset_admission/endpoint_mass|The complete payment argument]] explains its role, controls
and the remaining whole-target gap.
