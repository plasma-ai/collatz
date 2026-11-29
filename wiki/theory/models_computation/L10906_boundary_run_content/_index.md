---
name: theory/models_computation/L10906_boundary_run_content
title: "Exact boundary content and completed-run price"
desc: "Exact primitive content and endpoint valuations give a switch-uniform conditional source bound and an equivalent completed-run price."
tags: []
sources: []
id: L10906
statement: |
  For every switched complete-root native history in Conventions,
  the unnormalized signed endpoint tuple has gcd q^f p^l and is nondegenerate.
  U is odd, v3(U)<=4, V is 3-free, M=max(A,D), and P=U_*V_*.
  Let alpha=v3(U), beta=v2(V), eta=D/A, theta=max(1,eta),
  Z=M^2/(4096^r P^3) and W=q^(3B+f)/(a^4 p^(B-l)4096^r).
  Then Z/W=theta^2 eta^(-3) 3^(3alpha)2^(3beta).
  Appending floor(beta/7) copies of the last digit is legal and preserves
  the entire primitive tuple, M,P,Z. On the completed history beta<=6 and
  (243/244)W<=Z<=(243/242)^3 3^12 2^18 W.
  For e>0,C>=1, M<=C 2^(kappa r)P^(1+e) implies
  (1+2e)log2(a)>=(7-e ell)B+7ef+(7+ell)el-kappa r-log2(C)-(1+e),
  where ell=log2(p/q).
status: proved
tier: 0
lean: Collatz.L10906.claim
depends_on: []
created: 2026-10-29T05:20:00Z
updated: 2026-11-24T18:27:42Z
---

# Exact boundary content and completed-run price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10906_boundary_run_content/_proof|_proof]]: Exact primitive content and endpoint valuations give a switch-uniform conditional source bound and an equivalent completed-run price.

***

Put p=243, q=128, R=115 and lambda=p/q. A native history is
q t_(j+1)=p t_j-d_j with d_j in {8,9}, all t_j positive integers,
and t_0=s the first point of its complete unique inverse history.
Every endpoint and prefix belongs to this unchanged s. Put

```text
Delta={j:1<=j<B, d_j!=d_(j-1)}, r=|Delta|>=1,
f=min Delta, l=B-max Delta,
a=Rs-d_0, b=Rt_B-d_(B-1), U=a/q^f, V=b/p^l,
A=p^(B-l)U, D=q^(B-f)V,
z_j=-(d_j-d_(j-1))q^(j-f)p^(B-l-j),
M=max(A,D), P=U_* V_*.
```

Here z_* removes the entire powers of 2 and 3 from a positive integer.
The unnormalized signed tuple is
(p^B a,-q^B b,(-(d_j-d_(j-1))q^j p^(B-j))_(j in Delta)).
The signed primitive tuple is (A,-D,(z_j)_(j in Delta)). Its coefficient
maximum and endpoint product are different objects; P retains both
whole nonunit endpoint parts.

## Roadmap

The exact normalization and conditional implication are complete at author standing.
An effective absolute bound for Z or W is still missing; see
[[research/models_computation/source_sensitive_nonvanishing/height_compression|the uniform-height attempt]].

## Verification

Author-recorded, tier 0. The [complete argument](_proof.md) records its exact scope. The declaration named in the `lean:` field, `Collatz.L10906.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and no independent examination is claimed, so the tier stays as recorded. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
