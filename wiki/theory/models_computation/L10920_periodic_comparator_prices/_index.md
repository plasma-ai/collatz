---
name: theory/models_computation/L10920_periodic_comparator_prices
title: "Separated periodic comparator prices"
desc: "Full native contents and common-past transport leave exact saturated determinants, despite separation of the run-cap-two real coding."
tags: []
sources: []
id: L10920
statement: |
  Put p=243,q=128,R=115,mu=q/p. A binary tail with no three equal
  consecutive symbols starts in0 only if its real shadow is at most
  c=47488/106537, and starts in1 only if its shadow is at least1-c.
  For two distinct mixed periodic words with reduced shadows E_i/D_i, put
  c_i=gcd(RD_i,E_i-9D_i), A_i=RD_i/c_i, b_i=(E_i-9D_i)/c_i,
  g=gcd(A_1,A_2), J=(A_2b_1-A_1b_2)/g and W=RD_1D_2/(c_1c_2g).
  If their maximal common future and past have lengths B and S, then
  v2(J)=7B, v3(J)=5S and q^B p^S<=abs(J)<=W(q/p)^B, so W>=p^(B+S).
  For words with run cap2, abs(J)>=(1-2c)W(q/p)^B.
  For the periods01 and(01)^k0, L=2k+1, a shift h along their common block
  gives J_h=q^(L-h)p^h. Along one positive native source realizing(01)^k00,
  transporting either primitive shifted comparison back to the original gives
  q^h F_(i,h)(t_h)=p^h F_(i,0)(s), with entire coefficient content p^h.
  No source-conditioned height estimate or infinite ordinary source is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:18:19Z
---

# Separated periodic comparator prices

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10920_periodic_comparator_prices/_proof|_proof]]: Full native contents and common-past transport leave exact saturated determinants, despite separation of the run-cap-two real coding.

***

The [complete proof](_proof.md) retains all primitive and endpoint costs.
This is a scoped identity and price result; the native sourcewise height
estimate remains open. No impossibility theorem for other correlated
constructions is asserted.

## Roadmap

The [[research/models_computation/source_sensitive_nonvanishing/coupled_prices|coupled-price analysis]]
explains the remaining source-conditioned input and all residual consumers.

## Verification

Author-recorded, tier 0. No independent examination or Lean proof.
The finite calibration is separate from the general elementary argument.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py --part periodic_prices
```
