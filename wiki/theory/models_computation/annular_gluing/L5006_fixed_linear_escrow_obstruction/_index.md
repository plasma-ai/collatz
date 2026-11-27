---
name: theory/models_computation/annular_gluing/L5006_fixed_linear_escrow_obstruction
title: "Fixed linear annulus prices fail on non-returns"
desc: "Arbitrarily long actual integer dwell words defeat every fixed payment per lost annulus, before return gluing is reached."
tags: []
sources: []
id: "L5006"
statement: "For every real kappa>0 there is an actual incoming positive odd port p with a finite first-exit chart which drops exactly one dyadic annulus and whose landing chart exits downward immediately, such that tau(p)>kappa. Consequently beta_kappa(p)=L(p)+kappa*j(q(p)), with the finite climb definitions in the card, fails its required boundary inequality on a non-return."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Fixed linear annulus prices fail on non-returns

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5006_fixed_linear_escrow_obstruction/_proof|_proof]]: Author-recorded argument for L5006, with its hypotheses and limits explicit.

[[theory/models_computation/annular_gluing/L5006_fixed_linear_escrow_obstruction/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5006, delegated to the self-contained annular evidence implementation.

***

## Statement

Write

\[
S(n)=\frac{3n+1}{2^{v_2(3n+1)}},\qquad
j(n)=\lfloor\log_2 n\rfloor,\qquad
D_j=[2^j,2^{j+1})\cap(2\mathbb Z+1)
\]

on positive odd integers. For a finite chart, let \(\tau(n)\) be the first
exit time from \(D_{j(n)}\) and \(E(n)=S^{\tau(n)}n\) its actual exit address.
Set \(\tau(1)=0\), \(E(1)=1\). An interior cycle is retained as an obstruction,
not assigned a finite exit time. A chart with no cycle visits distinct integers,
so \(\tau(n)\le 2^{j(n)-1}\) for \(n>1\).

Starting at a port p, concatenate charts whose exits are upward, stopping at
the first chart whose exit is downward, or at 1. If this climb is finite,
write q(p) for its final port and L(p) for its total number of odd-map steps.
Thus L(p)=0 and q(p)=p when the chart at p already exits downward.
Upward exits for S are skip-free in the annular index. A downward port p in
D_J, with e=E(p), is a non-return when h=j(q(e))<J, and a return when h>=J.
These definitions concern one actual positive integer trajectory.

For every kappa>0 there is an incoming port p whose chart exits down exactly
one annulus after more than kappa steps and whose landing chart exits
downward immediately. Thus beta_kappa(p)=L(p)+kappa*j(q(p)) does not pay
every non-return. The proof realizes finite strict homogeneous itineraries
by exact integer valuation residues.

## Standing

Author-recorded, tier 0. No independent review or Lean proof is claimed.
The exact finite checks support the displayed witnesses and checked ranges;
the mathematical conclusion rests on the written argument.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5006_fixed_linear_escrow_obstruction/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

The fixed-price rule is refuted uniformly in kappa. [[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_index|L5000]]
repairs this specific failure with a scale-dependent allowance; returns
remain open in the [[research/models_computation/annular_gluing/_index|whole-conjecture sketch]].
