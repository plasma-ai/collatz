---
name: theory/models_computation/L13280_quadratic_source_full_spark
title: "Nonzero minors and the binary pivot of the quadratic source matrix"
desc: "Every square minor of the quadratic source matrix is nonzero with a unique reversing 2-adic valuation, and its leftmost block is the binary pivot."
tags: []
sources: []
id: L13280
statement: |
  For a binary tape epsilon_k in {0,1} (k>=0) put
  E_k=sum_(i=0..k)epsilon_i, r=2/3, q=2^10/3^8, z0=2^38/3^27,
  z1=(32/27)z0, c0=-51/5, c1=(56/5)(32/27)^5 and
  h_k=r^E_k(c0*z0^k+c1*z1^k), the source coefficients of L11178.
  For an integer J>=0 put A_(t,j)=q^(tj)h_(J+t+j) for all integers
  t,j>=0. Then v2(A_(t,j))=10tj+38(J+t+j)+E_(J+t+j). For every k>=1,
  rows t_1<...<t_k and columns j_1<...<j_k, the reversing assignment
  t_i->j_(k+1-i) is the unique assignment of least 2-adic valuation
  in the determinant of that square submatrix, so the determinant is
  nonzero with that valuation. For n>=1 the block B on rows and
  columns 0,...,n-1 has v2(det B)=10A_n+38n(J+n-1)+n*E_(J+n-1), where
  A_n=n(n-1)(n-2)/6, and every other n-minor on rows 0,...,n-1 has
  strictly larger 2-adic valuation. Hence B^(-1)A_j lies in Z_2^n for
  every column A_j, j>=0.
status: proved
tier: 0
lean: Collatz.L13280.claim
depends_on: []
created: 2026-10-31T20:25:57Z
updated: 2026-11-24T18:27:42Z
---

# Nonzero minors and the binary pivot of the quadratic source matrix

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13280_quadratic_source_full_spark/_proof|_proof]]: Exact 2-adic valuations of the source coefficients and a strict swap argument give a unique reversing assignment in every square minor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is uniform
in every binary tape and every J>=0. No real or ternary size of these
minors is asserted. The declaration named in the `lean:` field,
`Collatz.L13280.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

**Role.** [[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178]]
builds its local kernel basis from the same assignment argument inside its
proof. This claim states the minor and pivot facts for any rows and
columns, so that consumers read them from a statement. These facts give
four consequences: the kernel is empty once rows outnumber columns, every
n columns are independent, the leftmost pivot is nonzero, and its Cramer
basis is integral over Z_2.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part profiles
```

On four tapes, its finite grid checks every n-minor on rows 0,...,n-1 of
the actual matrix for n=1,...,5 and d=n+2. Each minor is checked to be
nonzero with the reversing binary valuation. The proof carries the
universal statement.

## Roadmap

The stated lemma is complete at author standing.
