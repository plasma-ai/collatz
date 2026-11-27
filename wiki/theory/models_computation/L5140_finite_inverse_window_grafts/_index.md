---
name: theory/models_computation/L5140_finite_inverse_window_grafts
title: "Finite cutoffs for inverse-window grafts"
desc: "One- and two-reset inverse families above a specified finite integer tail have explicit finite parameter bounds when their shifted windows avoid the core."
id: L5140
statement: "Let y>=33 be a positive odd integer with a finite first entry into {1,3,...,31} under S(n)=(3n+1)/2^v2(3n+1), with total valuation E. Put F_(r,a)(y)=2^(r+1)(2^(a-1)y+1)/3^(r+1)-1, A_s(n)=sum_(0<=i<s)v2(3S^i(n)+1), H(n)=floor(log2(n^8)), and J(n)=max{s>=0:A_s(n)<=H(n)}. For integers r>=1 and a>=2, every integral m=F_(r,a)(y)>=33 whose shifted window through T=1+J(Sm) avoids that core satisfies 1<=r<=floor((E-7)/5) and max(2,7r+10-E)<=a<=floor((9r+E+14)/7). For integers s>=0, r>=1 and a,b>=2 with integral z=F_(s,b)(y)>=33 and m=F_(r,a)(z)>=33, the same core-avoidance condition implies log2(m)<(25E+80-25log2(y))/71. In particular, with B0=ceil((25E+80)/71) and B1=ceil(8B0/5), every such pair satisfies m<2^B0, z<2^B1, 0<=s<B1, and 2<=b<=2B1+1, and the one-reset bounds apply to the outer graft with E_z=s+b+E."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Finite cutoffs for inverse-window grafts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5140_finite_inverse_window_grafts/_proof|_proof]]: Integer divisibility and core-entry valuation budgets bound one- and two-reset inverse constructions.

[[theory/models_computation/L5140_finite_inverse_window_grafts/evidence/_index|evidence/]]: Complete fixed-tail inverse-family replay.

***

The [proof](_proof.md) gives finite parameter bounds for one or two exact
inverse burst/reset blocks above a specified integer tail. It uses the
[[research/models_computation/coupled_window_refutation/definitions|actual integer window conventions]],
and assumes that the given \(y\) has a finite first entry into
\(\{1,3,\ldots,31\}\). No assertion that every integer has such an entry
is a premise.

Here \(A_s(n)=\sum_{i=0}^{s-1}v_2(3S^i(n)+1)\),
\(H(n)=\lfloor\log_2(n^8)\rfloor\), and
\(J(n)=\max\{s\ge0:A_s(n)\le H(n)\}\). Core avoidance means
\(S^t(m)\ge33\) for every integer \(0\le t\le1+J(Sm)\).

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is asserted.

**Scope.** The cutoffs make each stated fixed-tail family finite. They do
not bound all possible tails, imply G3, or constitute a convergence proof.
The positive integer quotient in the inverse formula is essential; the
argument is not a statement about arbitrary rational or 2-adic starts.

## How to verify

Read the [cutoff derivation](_proof.md). From the repository root, the
following also reruns the complete finite families declared in the
[[research/models_computation/coupled_window_refutation/families|construction tests]]:

~~~sh
uv run --no-sync python wiki/theory/models_computation/L5140_finite_inverse_window_grafts/evidence/main.py
~~~

The default enumerates both complete families. The --quick mode checks
only fixed controls and fixtures, not the family census. These finite
tests supplement the proof and do not establish its universal statement.

## Roadmap

The cutoff statements have no remaining proof obligation at their
author-recorded standing. Their
[[research/models_computation/coupled_window_refutation/_index|use in searching for G3 counterexamples]]
is limited by the specified tail set; actual G3 counterexamples lie
outside the retained families.
