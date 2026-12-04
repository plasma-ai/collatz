---
name: theory/models_computation/annular_gluing/L12838_nonlinear_source_comparisons
title: "Nonlinear source dividends and affordable comparison rows"
desc: "Polynomial comparisons of binary prefixes give exact integral source prices; cheap rows exist without a guaranteed arithmetic root guard."
tags: []
sources: []
id: "L12838"
statement: "Let P>Q>=2 be coprime, Q a power of two, R=P-Q, k>=1 an integer, F_N(X)=sum_(i<N) e_i X^i a binary word, and Psi(X,Z)=sum_(j=0)^k A_j(X)Z^j with integral A_j of degrees at most d<N and Psi(X,F_N(X)) divisible by X^N. Put U_j=P^d A_j(Q/P), D(Y)=sum_(j=0)^k R^(k-j)(-P Y)^j U_j and T=sum_(j=0)^k R^(k-j)P^j sum_(l=0)^d |a_(j,l)|Q^l P^(d-l). For each positive integer Y following this word under Qy_next=Py+R e, Q^N divides D(Y), and if Psi is nonzero then |D(Y)|<(Y+1)^k T. If D has no root in the admissible positive integer source class, (Y+1)^k>Q^N/T. If P<Q^(k+1), then for every fixed theta with 1/(k+1)<theta<log(Q)/log(P), every sufficiently long binary word has such a row of degree d=floor(theta N), polynomial coefficient height in N, nonzero evaluated D, and Q^N/T tending to infinity uniformly over words. No root guard is asserted for those cheap rows."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:02:02Z
---

# Nonlinear source dividends and affordable comparison rows

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12838_nonlinear_source_comparisons/_proof|_proof]]: Exact author-recorded argument, controls and limitations.

***

Let P>Q>=2 be coprime, Q a power of two, R=P-Q, k>=1 an integer, F_N(X)=sum_(i<N) e_i X^i a binary word, and Psi(X,Z)=sum_(j=0)^k A_j(X)Z^j with integral A_j of degrees at most d<N and Psi(X,F_N(X)) divisible by X^N. Put U_j=P^d A_j(Q/P), D(Y)=sum_(j=0)^k R^(k-j)(-P Y)^j U_j and T=sum_(j=0)^k R^(k-j)P^j sum_(l=0)^d |a_(j,l)|Q^l P^(d-l). For each positive integer Y following this word under Qy_next=Py+R e, Q^N divides D(Y), and if Psi is nonzero then |D(Y)|<(Y+1)^k T. If D has no root in the admissible positive integer source class, (Y+1)^k>Q^N/T. If P<Q^(k+1), then for every fixed theta with 1/(k+1)<theta<log(Q)/log(P), every sufficiently long binary word has such a row of degree d=floor(theta N), polynomial coefficient height in N, nonzero evaluated D, and Q^N/T tending to infinity uniformly over words. No root guard is asserted for those cheap rows.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/_index|The exact executable evidence]]
checks the retained finite witnesses; general deductions rely on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/_index|The native-source and original-bank applications]]
retain their separate open obligations.
