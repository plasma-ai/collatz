---
name: theory/g2_divergence/L4925_deep_graph_original_budget
title: "Original-pd control through a changed-clock deep return"
desc: "A paid graph crosses any deep unit gap with an explicit relative cost; original present domination restores a weaker power bound but not a uniform full-depth exit."
tags: []
sources: []
id: L4925
statement: |
  Use L4924's notation and fixed original source. For d>=7 put
  v_d=00101 0^(d-7), Gamma_d(z)=1+17(2z-1)/3^d.
  Then Gamma_d F_(R_d)=F_(v_d) G. At a literal burst X=2^d u,
  u positive odd, the input and source exits are
  X_e=(3^d u+1)/2 and Y_e=17u+1. The source relative deposit
  is (2^(d-2)+19)/(17*2^(d-2)u-19)<=17/(175u).
  If the original prefix is U R_3 I^r R_d and D(n)=6, then
  d<=2r+17, u>=c(3/2)^d, and Y_e^4/X_e>=17^4 c^3,
  where c=32/(33*3^15). No suffix of unit-gap returns of depths
  at least two can transport Gamma_d to a positive-slope state fixing -4,
  for any output word. Nevertheless there are originally paid positive
  families with D(n)=D(T^(23+3r+d+1)n)=6 and unbounded source
  exit full depth; hence these local cost bounds do not supply a uniform D exit.
status: proved
tier: 0
depends_on: ["L4924"]
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T21:00:46Z
---

# Original-pd control through a changed-clock deep return

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4925_deep_graph_original_budget/_proof|_proof]]: A paid graph crosses any deep unit gap with an explicit relative cost; original present domination restores a weaker power bound but not a uniform full-depth exit.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The changed-clock tile, original-pd bounds and uniform-exit counterexample are proved at author standing. Arbitrary later cost renewal and later cofinal full-depth exits remain open.
