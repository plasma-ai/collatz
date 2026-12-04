---
name: theory/spine_potential/L10506_ge_source_pencil
title: "The finite source pencil and its base locus"
desc: "Exact source evaluation, residual-kernel quotient and Wronskian identities, with a qualitative two-scalar sign certificate."
tags: []
sources: []
id: L10506
statement: |
  Put p=243, q=128, R=115. For d>=1, s>=1, binary digits e_0,...,e_(d+s-1),
  and P(X)=sum_(i=0)^d c_i X^i with integer coefficients, write
  r_j(P)=sum_i c_i e_(j+i), K_(d,s)={P:r_0=...=r_(s-1)=0},
  N(P)=sum_i c_i p^i q^(d-i), and
  S(P)=sum_(k<d) e_k sum_(i>k) c_i p^(i-k-1)q^(d-i+k).
  Every sequence q y_(j+1)=p y_j+R e_j satisfies
  q^d sum_i c_i y_i=N(P)y_0+R S(P).
  On K_(d,s), ker(N,S)=(qX-p)K_(d-1,s+1).
  For P_1,P_2 in K_(d,s), put B_i(z)=z^d P_i(1/z) and
  A_i=[B_i sum_j e_j z^j]_(degree<d). Then
  W=(B_1 A_2-B_2 A_1)/z^(d+s) is an integer polynomial of degree
  at most d-s-1, and N_1 S_2-N_2 S_1=q^(d+s)p^(d-s-1)W(q/p).
  If d<=s the numerator is zero and W=0. If the digit matrices for
  K_(d,s) and K_(d-1,s+1) have full row rank, the image (N,S) spans Q^2,
  and K_(d,s) contains an integral P with N(P)>0 and S(P)=0.
status: proved
tier: 0
depends_on: [L10501]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# The finite source pencil and its base locus

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10506_ge_source_pencil/_proof|_proof]]: Exact source evaluation, residual-kernel quotient and Wronskian identities, with a qualitative two-scalar sign certificate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/short_forms|source-conditioned selection argument]]
explains the role and limits of this result in GE_bin, which remains open.

## Roadmap

There is no open deduction in the stated result. It does not supply an affordable nonvanishing form on every hypothetical positive source.

## How to verify

Read the statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]]
checks retained finite witnesses and algebra, not the infinite exclusion.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
