---
name: theory/models_computation/annular_gluing/L9291_stopped_core_payment
title: "Stopped minimum and finite-core tail payment"
desc: "Exact stopped certificates pay smaller endpoints and complete finite-core tails with the source scaling carried from the original."
tags: []
sources: []
id: L9291
statement: "At a prefix t of one positive odd 3n+1 original m let q=n_t, x=2^A_t/3^t, S=xq and integer reserve H. Use the definitions K_L,u_L,Z_r,C_L,X_L in the proof for odd 3<=r<=q and L>=1. If H>=max(C_L,X_L), every prefix through the earlier of L further steps and the first value below r satisfies H-s-8(j(n_(t+s))-j(q))>=x_(t+s)*(n_(t+s)+1). For r=q>63, replacing X_L by the maximum of X_L^out and X_L^core from the proof also prepays the whole tail whenever the crossing enters the odd core 1<=z<=63. Initially H=10m passes this tail-inclusive certificate for every odd m>63 and L=floor(7m/5). No positive horizon at later prefixes is asserted."
status: proved
tier: 0
depends_on: [L9283, L9284]
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T05:27:32Z
---

# Stopped minimum and finite-core tail payment

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9291_stopped_core_payment/_proof|_proof]]: Endpoint maxima and exact carried finite tails give stopped solvency certificates; renewed availability is not assumed.

[[theory/models_computation/annular_gluing/L9291_stopped_core_payment/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9291, with finite coverage distinguished from the written argument.

***

## Scope

The formulas are sufficient certificates. They keep the original scaling and reserve possible endpoints by a maximum. A certificate can fail on a fully funded actual path.

**Dependency role.** [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] realizes the solvent reserve by integral centers and liabilities. The initial-window proof uses only the elementary exponential and height estimates in [[theory/models_computation/annular_gluing/L9284_paid_prefix_families/_index|L9284]], not an unproved renewal premise.

The complete [argument](_proof.md) states the hypotheses and limits.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is claimed.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9291_stopped_core_payment/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

Every stated certificate implication and the initial window are proved. A supplier of positive later horizons or funded exact branches from one finite bank remains open.
