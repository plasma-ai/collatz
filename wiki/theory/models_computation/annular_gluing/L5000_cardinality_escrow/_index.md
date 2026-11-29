---
name: theory/models_computation/annular_gluing/L5000_cardinality_escrow
title: "Cardinality escrow for non-return excursions"
desc: "A scale-dependent boundary value pays all finite non-return excursions, while retaining exact return deficits."
tags: []
sources: []
id: "L5000"
statement: "For the odd 3n+1 map, on the domain where the required annular charts and upward climbs are finite, let q(p), L(p), tau(p), E(p) have the first-exit meanings in the card and set beta(p)=L(p)+2^(j(q(p))+1)-2. Then beta(p)=tau(p)+beta(E(p)) for an upward exit; for a downward exit from D_J with h=j(q(E(p)))<J, beta(p)>=tau(p)+beta(E(p)); for h>=J the deficit is tau(p)+L(E(p))+2^(h+1)-2^(J+1)>0."
status: "proved"
depends_on: []
tier: 0
lean: Collatz.L5000.claim
created: 2026-10-26T06:28:43Z
updated: 2026-11-24T18:27:42Z
---

# Cardinality escrow for non-return excursions

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_proof|_proof]]: Author-recorded argument for L5000, with its hypotheses and limits explicit.

[[theory/models_computation/annular_gluing/L5000_cardinality_escrow/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5000, delegated to the self-contained annular evidence implementation.

***

## Statement

Under the finite-chart and finite-climb hypotheses in the definitions below,
put F(j)=2^(j+1)-2 and beta(p)=L(p)+F(j(q(p))). Every upward port equation
is exact, and every non-return downward port satisfies
beta(p)>=tau(p)+beta(E(p)). At a return the deficit is exactly
tau(p)+L(E(p))+F(j(q(E(p))))-F(j(p))>0.

This is a conditional local-to-boundary result. It neither proves that all
climbs are finite nor pays returns. Its value may grow rapidly with the integer.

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

## Standing

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L5000.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded. The exact
finite checks support the displayed witnesses and checked ranges; the
mathematical conclusion rests on the written argument.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5000_cardinality_escrow/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

The stated conditional inequalities are proved. The
[[research/models_computation/annular_gluing/_index|whole-conjecture sketch]] still needs a finite correction for
returns and a bound at infinity. [[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/_index|L5001]] records that exact
remaining tightness obligation.
