---
name: theory/models_computation/fixed_source_rigidity/L11278_cheap_hankel_nonroot
title: "L11278: a short carry-kernel row not vanishing at the ratio"
desc: "A uniform pigeonhole row and integral root peeling give polynomial coefficient height; source evaluation can still vanish."
tags: []
sources: []
id: L11278
statement: "Let p>q>=2 be coprime, M>=1, L>=1, and n in {3L,3L+1}. For any integer carries 0<=c_i<=M at indices 0<=i<=n+L-2, let T[k,i]=c_(k+i), 0<=k<L, 0<=i<n. Set H=floor(sqrt(Mn))+1 and B=nH. If MB<q^L, ker_Z(T) contains a nonzero coefficient row A of degree <=n-1 with A(p/q)!=0 and ||A||_1<=B, hence ||A||_(p/q)<=B(p/q)^(n-1). This conclusion is uniform in the word and its placement and makes no assertion that its evaluation on an integer orbit is nonzero."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11278: a short carry-kernel row not vanishing at the ratio

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11278_cheap_hankel_nonroot/_proof|_proof]]: Author proof of a short carry-kernel row not vanishing at the ratio.

***

For a polynomial A, write ||A||_lambda=sum_i |a_i|lambda^i.
The bound is O_M(L^(3/2)), with the convenient common bound
B<=8(M+1)L^2. It concerns A(p/q), not sum_i a_i u_i.

At the three ratios 9/8, 243/128 and 2187/2048, q^4>p^3.
Thus for 3 log(p/q)<theta<log q these rows have weight at most exp(theta L)
eventually. The full-digit ceiling orbit from u0=1 has such rows with
source value zero; the two-digit hypothesis is not used by this result.

**Standing.** Proved at author-recorded tier 0; no independent or Lean verification.

## How to verify

Read [_proof.md](_proof.md), including the strict inequality used in peeling.
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

No author-proof obligation remains for this statement.
[[theory/models_computation/fixed_source_rigidity/L11281_positive_integer_row_escape/_index|Positive-integer source escape is the additional open requirement]].
