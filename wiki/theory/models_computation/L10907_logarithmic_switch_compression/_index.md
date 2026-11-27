---
name: theory/models_computation/L10907_logarithmic_switch_compression
title: "Logarithmic switch compression with full prices"
desc: "Grouping switches into logarithmic time bins reduces dimension while preserving endpoint nonunits and charging the exact coefficient height."
tags: []
sources: []
id: L10907
statement: |
  For every switched complete-root native history of L10906, put
  k=ceil(log2(B+1)). In each nonempty bin [ak,(a+1)k), let alpha_j,beta_j
  be the first and last switch. Set X_j=q^(alpha_j-f)p^(B-l-beta_j) and
  C_j=sum_(i in bin) -(d_i-d_(i-1))q^(i-alpha_j)p^(beta_j-i).
  Then D=A+sum C_jX_j, gcd(C_j,6)=1, and 0<|C_j|<=p^(k-1).
  If m is the number of bins, n=m+1, the variable vector (A,X_1,...,X_m)
  is primitive of height A, n<=ceil(B/k)+1, and the n+1 forms consisting
  of coordinates and X_0+sum C_jX_j have exact determinant height
  H=max(1,|C_1|,...,|C_m|)<=p^(k-1).
  Omitting the larger endpoint at infinity, A at 2 and D at 3 gives
  local basis determinants of norm one and product of all selected
  local form values P/M. For B>=4, n log2(n)<=2B.
  The content of the weighted grouped tuple is retained, not divided out.
status: proved
tier: 0
depends_on: ["L10906"]
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Logarithmic switch compression with full prices

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10907_logarithmic_switch_compression/_proof|_proof]]: Grouping switches into logarithmic time bins reduces dimension while preserving endpoint nonunits and charging the exact coefficient height.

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

**Dependency roles.** [[theory/models_computation/L10906_boundary_run_content/_index|L10906 supplies the exact boundary normalization and full endpoint prices]].

## Roadmap

The grouping and all displayed prices are proved. They do not bound
nondegenerate exceptional heights. [[theory/models_computation/L10908_compressed_native_source_height/_index|L10908]] asks for that additional native estimate.

## Verification

Author-recorded, tier 0. No independent examination or Lean proof is claimed. The [complete argument](_proof.md) records its exact scope. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
