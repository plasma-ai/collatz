---
name: theory/models_computation/L9564_distinct_valuation_reset/_proof
desc: "Distinct positive integer Collatz prefixes permit arbitrarily large two-step replenishment of the valuation v2(x+1)."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-10-28T13:15:00Z
---

# theory/models_computation/L9564_distinct_valuation_reset/_proof

***

Odd $B$ gives $2^{B+2}\equiv2\pmod3$, so $x$ is a positive
integer. Direct substitution gives $T(x)=v$, $T(v)=y_0$, and
$T(y_j)=y_{j+1}$ for $0\le j<B$. The $y_j$ increase strictly;
the first $B$ are odd and $y_B$ is even. Moreover

$$y_0<x<y_1<v<y_2,\qquad y_B>v.$$

These inequalities show that the whole path is distinct. Its odd inputs
are $x,y_0,\ldots,y_{B-1}$, numbering $B+1$. Finally

$$x+1=2(2^{B+1}-1)/3,\qquad y_0+1=2^B,$$

and the first parenthesized quotient is odd. This proves the stated
valuations. The original source already has exponential size in $B$.
The family therefore refutes a bounded local reset rule, not the joint
source floor in [[theory/models_computation/L9551_distinct_residue_fast/_index|L9551]].
Pricing arbitrarily many resets on one fixed original integer remains open.
