---
name: theory/models_computation/annular_gluing/L5012_two_window_information_bound
title: "Necessary information cost of a failing endpoint window"
desc: "A uniform two-block valuation-word bound and an absolute unit-carry refinement; neither counts the low integer representatives."
tags: []
sources: []
id: L5012
statement: "Use the c=16 horizons of L5007. Let m be a positive odd integer, n_t=S^t(m), T=1+J_16(Sm), K=log2(m), A=A_T, and let u attain lambda_16(n_T)=19u-10B, where B=A_(T+u)-A_T. Assume X_16(m)>0, n_t>=33 for 0<=t<=T, and R_16(n_T)>=R_16(m). Then u>0 and, for I(r)=r-r log2(r)+(r-1)log2(r-1), C=T I(A/T)+u I(B/u)>(10179/7220)K-77517/18050>(7/5)K-43/10. If E_T=sum_(i<T)log2(1+1/(3n_i))<1/10, then C>(56675376/36276529)K-4030346484/906913225>(39/25)K-89/20. If no rank R_16(n_t), 1<=t<=T, drops below R_16(m) and floor(log2(m))>=256, then E_T<1/10."
status: proved
tier: 0
depends_on: [L5007]
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Necessary information cost of a failing endpoint window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5012_two_window_information_bound/_proof|_proof]]: Exact horizon inequalities, a convexity estimate, and a source-size bound on the literal additive carry.

[[theory/models_computation/annular_gluing/L5012_two_window_information_bound/evidence/_index|evidence/]]: Exact constants and finite controls for the analytic two-window and absolute unit-carry bounds.

***

The statement uses
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's complete local horizons, defect and rank bounds]].
The value at \(r=1\) uses \(0\log_2 0=0\). The [proof](_proof.md)
holds uniformly over all admissible two-block profiles, without
optimizing a constant-rate approximation.

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is claimed. The conclusion is a necessary word-cost
inequality. It gives no bound on the number of positive integers in a
specific valuation cylinder.

For fixed \((T,A,u,B)\), the independent geometric word law assigns the
two-block type weight at most \(2^{-\mathcal C}\), where \(\mathcal C\)
is the cost in the statement. This auxiliary word law does not replace
the exact orbit in the hypotheses. The
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/transfer|integer-transfer controls]]
show why multiplying this weight by an annulus population is not justified.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5012_two_window_information_bound/evidence/main.py
```

The evidence checks exact constants and the finite integer and control
interfaces. The universal inequality rests on the written proof.

## Roadmap

The word-cost bounds are proved at author standing. The
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|whole-conjecture sketch]]
still needs an estimate on the actual source residue or cumulative cost.
