---
name: theory/spine_potential/L10499_ge_affine_cofactor_certificate
title: "Affine cofactors and their complete height bound"
desc: "A determinant supplies an exact coset escape condition, while its general size bound fails at large fitted length."
tags: []
sources: []
id: L10499
statement: |
  Let n>=0, d>=s>=1 be integers. For the s-by-(d+1) binary residual matrix A[j,i]=epsilon_(n+j+i), choose
  s+1 distinct columns and append a row of ones to form M. Let c be the
  last-row cofactor vector on those columns and zero elsewhere. Then
  Ac=0 and P(1)=det M for P(X)=sum c_i X^i. Each |c_i| is at most
  D_s=(s+1)^((s+1)/2)/2^s. If det M is nonzero mod115, a hypothetical
  infinite positive coset-106 source would be contradicted by
  D_s[(y_0+1)(243/128)^(n+d+1)/((243/128)-1)+(s+1)]<128^s.
  The optimistic source ceiling from this general estimate tends to
  zero as s tends to infinity even at n=0,d=s.
status: proved
tier: 0
depends_on: ["L10493"]
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# Affine cofactors and their complete height bound

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10499_ge_affine_cofactor_certificate/_proof|_proof]]: A determinant supplies an exact coset escape condition, while its general size bound fails at large fitted length.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

A suitable minor modulo 115 and a better source-dependent price remain unsupplied; rational rank or a general determinant bound is insufficient.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
