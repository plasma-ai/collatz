---
name: theory/models_computation/L10919_coupled_native_prefix_prices
title: "Coupled native prefix prices"
desc: "Exact prefix-series identities and two-sided full-price bounds retain the unchanged source; the desired upper bound remains open."
tags: []
sources: []
id: L10919
statement: |
  For one complete positive native root s and every switched integral prefix
  q t_(j+1)=p t_j-d_j, p=243,q=128,R=115,d_j in {8,9}, let f,l be the
  first and last run lengths, U=(Rs-d_0)/q^f, V=(Rt_B-d_(B-1))/p^l,
  M=max(p^(B-l)U,q^(B-f)V), P=U_*V_*, where star removes all2,3-powers.
  Let H>=1,n>=0 be the coefficient height and dimension of any finite binning
  of the signed switch terms, as explicitly defined in the proof.
  Put beta=v2(V), sigma=(21-5log2(3))/2, Q=log2 M-1.5log2 P-2log2 H-4n,
  and L=sigma B-2log2(Rs)+0.5l log2 p-2log2 H-4n.
  Then L<=Q<=L+10.5f+1.5beta+1.5log2(81)+3log2(Rs/(Rs-9))
  <L+10.5f+1.5beta+9.87. Across all switched prefixes,
  U+sum_(switch i<B) -(d_i-d_(i-1))q^(i-f)p^(-i)=q^(B-f)V/p^(B-l).
  Its2-valuation is7(B-f)+beta. Every binning is a finite regrouping of this
  same series. No uniform upper bound for Q is asserted.
status: proved
tier: 0
depends_on: ['L10906', 'L10907']
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:18:19Z
---

# Coupled native prefix prices

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10919_coupled_native_prefix_prices/_proof|_proof]]: Exact source-series identities and two-sided endpoint prices give a conditional consumer, not the missing uniform upper estimate.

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
uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py --part coupled_prefixes
```
