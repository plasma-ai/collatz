---
name: theory/models_computation/L10904_binary_window_quotient_index
title: "Rank-two image of a binary window lattice"
desc: "The complete source functional has an exact rank-two image and index; its norm still requires an integer lift."
tags: []
sources: []
id: L10904
statement: |
  Put p=243,q=128,R=115,lambda=p/q. Let a binary prefix epsilon
  of length T+L, with L>=1,T>=L+1, have nonzero determinant
  det(epsilon_(i+j))_(0<=i,j<=L). Define Gamma, D, Phi=(A,B), g_A and
  k_D as in Conventions. Then rank Gamma=T-L+2,
  ker(Phi|Gamma)=(qX-p)ker_Z D has rank T-L, and
  det Phi(Gamma)=q^(T+L)g_A k_D. For every c in Gamma and any one positive integral
  source realizing the prefix, N(c)=(A(c)y_0+B(c))/q^T satisfies
  q^L|N(c) and |N(c)|<=(y_0+1)H_lambda(c), while
  |A(c)|,|B(c)|<=q^T H_lambda(c).
  There are two c in Gamma with independent Phi images, each of height
  at most (L^(L/2)/2^(L-1))*sum_(i=0)^(L+1)lambda^i.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Rank-two image of a binary window lattice

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10904_binary_window_quotient_index/_proof|_proof]]: The complete source functional has an exact rank-two image and index; its norm still requires an integer lift.

***

## Conventions

Put delta_i=epsilon_(i+1)-epsilon_i and

```text
Gamma={c in Z^(T+1):sum_i c_i delta_(i+j)=0, 0<=j<L-1},
D=(delta_(i+j))_(0<=j<L,0<=i<T),
E_0=0,   E_(i+1)=p E_i+R q^i epsilon_i,
t(c)=sum_i c_i epsilon_i,
A(c)=sum_i c_i p^i q^(T-i),
B(c)=sum_i c_i E_i q^(T-i)+q^T t(c),
H_lambda(c)=sum_i |c_i|lambda^i,
g_A=gcd{A(c):c in Gamma},
v=(q^(L-1),p q^(L-2),...,p^(L-1)),
k_D=min{k>=1:kv in D Z^T}.
```

The determinant of the rank-two image means its covolume in Z^2.
Both g_A and k_D are positive. The actual source-zero kernel has rank
T-L+1: its extra image direction is the line B=-y_0 A. Quotienting
only by qX-p therefore does not remove every zero evaluation.

## Roadmap

The index and displayed cofactor bound are proved at author standing.
The bound is superexponential in L, so it does not prove the
[[research/models_computation/source_sensitive_nonvanishing/quotient_lifts|fixed-base mixed-sign lift estimate]].
The image index alone gives no norm bound on a lift. The source-paid
quantitative clock and the three consumer suppliers remain open.

**Verification.** Author-recorded, tier 0. No independent examination or
Lean proof is claimed. The [proof](_proof.md) gives the mathematical
argument. The finite inputs and checks are retained in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the shared exact evidence]]. From the repository
root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`.
The executable checks supplement the argument; they do not construct an
infinite positive ordinary source.
