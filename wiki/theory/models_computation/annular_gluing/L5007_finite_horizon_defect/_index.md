---
name: theory/models_computation/annular_gluing/L5007_finite_horizon_defect
title: "Exact finite-horizon defect"
desc: "A finite valuation horizon gives an exact positive-defect cost; its summability on each integer orbit is equivalent to convergence."
tags: []
sources: []
id: L5007
statement: "For the positive odd 3n+1 map, fix an integer c>=8 and define H_c, Lambda_c, V_c, and X_c by the finite valuation horizons below, with rho=19/10. Then V_c>=0, X_c(1)=0, 0<=X_c(n)<=9(c+1)/10, and X_c(n)>0 implies v2(3n+1)=1. For every orbit prefix before its first hit of 1, T<=V_c(m)-V_c(S^T m)+7 sum_(t<T) X_c(S^t m). For each positive odd m, the series sum_(t>=0) X_c(S^t m) is finite if and only if its orbit reaches 1."
status: proved
tier: 0
lean: Collatz.L5007.claim
depends_on: []
created: 2026-10-26T10:35:53Z
updated: 2026-11-23T20:33:20Z
---

# Exact finite-horizon defect

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_proof|_proof]]: Author-recorded derivation of the defect identity, event bound, and pointwise equivalence with convergence.

[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/evidence/_index|evidence/]]: Re-runnable finite checks for L5007, delegated to the self-contained finite-horizon implementation.

***

## Definitions and statement

Let \(S(n)=(3n+1)/2^{a(n)}\), where \(a(n)=v_2(3n+1)\), on positive
odd integers, including \(S(1)=1\). Fix an integer \(c\ge8\) and put

\[
H_c(n)=\lfloor c\log_2 n\rfloor,\quad
A_s(n)=\sum_{i<s}a(S^i n),\quad
J_c(n)=\max\{s:A_s(n)\le H_c(n)\},
\]
\[
\Lambda_c(n)=\max_{0\le s\le J_c(n)}
\left(\frac{19s}{10}-A_s(n)\right),\qquad
V_c(n)=7\bigl(\log_2 n+\Lambda_c(n)\bigr),
\]
\[
X_c(n)=\left[\frac{19}{10}-a(n)+
\Lambda_c(Sn)-\Lambda_c(n)\right]^+.
\]

These functions are finite without any termination hypothesis, since
\(A_s(n)\ge s\). In particular the exact integer horizon is
`(n**c).bit_length()-1`, with no floating logarithm.

The bounds and equivalence in the statement hold. The true cumulative
inequality, for \(n_t=S^t m\) and no hit of 1 before time \(T\), is

\[
T\le V_c(m)-V_c(n_T)+7\sum_{t<T}X_c(n_t).
\]

This does not bound the sum on its right. A bound on that sum for every
positive odd start would itself prove convergence, including exclusion of
infinite climbs.

## Standing

Author-recorded proof, tier 0, in [_proof.md](_proof.md). The declaration
named in the `lean:` field, `Collatz.L5007.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). The equivalence is an exact
identification of the remaining obligation, not a weakening of Collatz.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5007_finite_horizon_defect/evidence/main.py
```

The [[research/models_computation/annular_gluing/finite_horizon/evidence/_index|finite evidence]]
checks exact costs, controlled examples and failed payment rules; the
universal conclusion rests on the written argument.

## Roadmap

The defect identity and equivalence are proved at tier 0. The
[[research/models_computation/annular_gluing/finite_horizon/_index|finite-horizon gluing sketch]]
seeks a new arithmetic estimate for the cumulative cost.
