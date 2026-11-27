---
name: theory/models_computation/L10913_switch_uniform_source_height
title: "Uniform height for the complete switch staircase"
desc: "A switch charge of six bits and exponent three halves would pay the entire native source and give a common inverse-clock floor."
tags: []
sources: []
id: L10913
statement: |
  There exists an effective absolute C>=1 such that every switched
  complete-root native history in L10906 satisfies M<=C64^r P^(3/2).
  The constant is independent of the root, length and switch count.
status: open
depends_on: ["L10906"]
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Uniform height for the complete switch staircase

[[theory/models_computation/_index|..]]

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

USU-half is open. The exact consumer in L10906 would give
R_*>=-800-50ceil(log2 C). Per-switch bounded growth of its ratio is
false, but that counterexample does not refute this global bound.
The [[research/models_computation/source_sensitive_nonvanishing/height_compression|compressed alternative]]
keeps a separate open statement with different costs.

## Verification

Open. The finite tests do not establish a uniform constant, and no verification tier is claimed. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
