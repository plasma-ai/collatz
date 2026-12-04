---
name: theory/models_computation/annular_gluing/L9328_cofinal_balanced_comparisons
title: "Cofinal balanced windows and their conditional price"
desc: "Infinite positive native paths force cofinal balanced windows; integer comparison costs remain a separate sufficient input."
tags: []
sources: []
id: "L9328"
statement: "Let Q be a power of 2 and P>Q an odd integer coprime to Q. For any infinite positive integer native path Qy_(i+1)=Py_i+(P-Q)e_i, its binary series F is nonrational and its comparison modules have arbitrarily large even windows N whose reduced row degrees are both N/2. At each such window put d=floor(3N/4), n=d+1, r=N-d-1, k=n-r, and let kappa=lambda_k/lambda_1 for the Euclidean successive minima of the saturated integer kernel of (e_(a-j))_(d<a<N,0<=j<=d). Every positive native source of that word satisfies y+1>Q^N/[2 kappa P^(d+1)sqrt(kn)n^(r/(2k))]. More generally, an infinite fixed positive source is impossible if cofinally many of its windows admit either a sign-guarded integral comparison or an evaluated independent integral pair with Q^N/T, respectively Q^N/max(T_1,T_2), tending to infinity."
status: "proved"
tier: 0
depends_on: ["L9318", "L9326"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Cofinal balanced windows and their conditional price

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9328_cofinal_balanced_comparisons/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Let Q be a power of 2 and P>Q an odd integer coprime to Q. For any infinite positive integer native path Qy_(i+1)=Py_i+(P-Q)e_i, its binary series F is nonrational and its comparison modules have arbitrarily large even windows N whose reduced row degrees are both N/2. At each such window put d=floor(3N/4), n=d+1, r=N-d-1, k=n-r, and let kappa=lambda_k/lambda_1 for the Euclidean successive minima of the saturated integer kernel of (e_(a-j))_(d<a<N,0<=j<=d). Every positive native source of that word satisfies y+1>Q^N/[2 kappa P^(d+1)sqrt(kn)n^(r/(2k))]. More generally, an infinite fixed positive source is impossible if cofinally many of its windows admit either a sign-guarded integral comparison or an evaluated independent integral pair with Q^N/T, respectively Q^N/max(T_1,T_2), tending to infinity.

## Conventions

For a comparison of pair degree d<N put u=Q/P, U=P^d B(u),
V=P^d A(u), R=P-Q and T=P sum_j |b_j|Q^jP^(d-j).
A source-floor sign guard is U(PU+RV)>0 or U=0,V!=0; the
robustness and completion conditions in L9326 also qualify. An
evaluated independent pair has U_1V_2-U_2V_1!=0. Each row uses
its own degree and coefficient cost. These are sufficient guards,
not necessary characterizations of nonzero dividends.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
