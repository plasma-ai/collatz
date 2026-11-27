---
name: theory/models_computation/L11205_quadratic_carry_radical
title: "The original direction is the carry invariant radical"
desc: "An actual-numerator Cassini identity has rank three but loses the original coordinate; positive fixed windows have unbounded height."
tags: []
sources: []
id: L11205
statement: |
  Use A_k,B_k,N_k,X_k(M) of L11204 and put Nhat_k=N_k/5,
  a_k=A_(k+1)-A_k and e_k=B_k-B_(k-1). For k>=1 define the rational
  carry T_k(M)=X_k(M)/(5*2^(A_k+11)*3^e_k). Then for every rational M,
  2^a_k T_(k+1)-3^e_k T_k=Nhat_k. The numerator recurrence is
  Nhat_(k+2)=59Nhat_(k+1)-864Nhat_k, consecutive numerators are coprime,
  and Nhat_(k+1)^2-Nhat_k Nhat_(k+2)=119*2^28*3^16*864^k.
  For L_i(t)=2^a_(k+i)t_(i+1)-3^e_(k+i)t_i on four coordinates,
  Q_k=L_1^2-L_0 L_2 has rank three and radical ker(L_0,L_1,L_2),
  which is exactly the direction d(T_k,...,T_(k+3))/dM.
  Under xi=M>0 integer, all carries are positive integers prime to 6
  and any three consecutive carries are coprime. These same finite-window
  conditions do not bound M: for P=A_(k+3)+12 and M_0=xi mod 2^P,
  every M=M_0+l*2^P, l>=0, is positive integral and satisfies them on
  k,...,k+3, with the same residuals and invariant. This is a family of
  finite originals, not an infinite ordinary original.
status: proved
tier: 0
depends_on: [L11204]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:07:08Z
---

# The original direction is the carry invariant radical

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11205_quadratic_carry_radical/_proof|_proof]]: An actual-numerator Cassini identity has rank three but loses the original coordinate; positive fixed windows have unbounded height.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

[[theory/models_computation/L11204_complete_interval_nonunit_banks/_index|The complete endpoint bank]]
supplies the carry normalization and its exact local valuations. The
[proof](_proof.md) shows that the nonlinear invariant annihilates the
whole original direction, so it cannot supply a height bound by itself.

**How to verify.** Run `--part carry_invariant` of the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared entry point]]. It checks 64 numerator
identities and eighteen positive windows, including exact ranks and
radicals. The universal assertions follow by the algebraic proof.

## Roadmap

The invariant and its fixed-window limitation are proved. Retaining one
carry coordinate restores the complete recurrence but leaves its height
unbounded. A different nonlinear relation retaining the original remains
open in the [[research/models_computation/source_arithmetic_tools/mahler/interval_arithmetic|source-arithmetic sketch]].
