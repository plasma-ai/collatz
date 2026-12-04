---
name: theory/spine_potential/L10504_ge_normal_tail_cone
title: "Normal Hankel blocks force eventual positive-tail forms"
desc: "Finite convex separation gives tail-positive integer forms at each normal block, with general degree and height bounds that do not pay for GE exclusion."
tags: []
sources: []
id: L10504
statement: |
  Let d>=s>=1 be integers, beta=a/b>1 rational with positive integers a,b,
  and let w be a binary word of length at least d+s. Let
  B=(w_(i+j))_(0<=i,j<s) be nonsingular and M=s||B^(-1)||_infinity,
  where the matrix norm is the maximum absolute row sum.
  If beta^(d-s+1)>=M, there is a nonzero P in Z[X] of degree at most d
  with all weighted tails T_j(beta)>=0 and P(S)w_j=0 for 0<=j<s.
  Here, for P=sum c_i X^i, T_j(beta)=sum_(i>=j) c_i beta^(i-j)
  and P(S)w_j=sum_i c_i w_(j+i).
  For s>=2 one has M<=s^2 (s-1)^((s-1)/2)/|det B|.
  Under the same degree condition at beta=3/2, a fitting polynomial can be chosen with
  ||P||_1<=5(s+1)(3 sqrt(s))^s.
status: proved
tier: 0
depends_on: ["L10503"]
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:26:43Z
---

# Normal Hankel blocks force eventual positive-tail forms

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10504_ge_normal_tail_cone/_proof|_proof]]: Finite convex separation gives tail-positive integer forms at each normal block, with general degree and height bounds that do not pay for GE exclusion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]] explains this statement's role
in the open GE_bin problem.

## Roadmap

Qualitative cone existence at a normal block is proved. A linear degree bound with a sufficiently inexpensive integer point is open; the general inverse and cofactor estimates do not suffice.

## How to verify

Read the exact statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared finite evidence]]
replays the retained witnesses. It is not a universal supplier theorem.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
