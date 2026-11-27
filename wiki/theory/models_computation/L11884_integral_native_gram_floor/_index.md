---
name: theory/models_computation/L11884_integral_native_gram_floor
desc: "An integral augmented Gram gives a source-sensitive lower bound for the last primitive native kernel direction."
tags: []
sources: []
id: L11884
statement: |
  A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
  For a positive integer binary native window of N=m+n digits, let
  Q_(i,j)=e_(i+j+1)-e_(i+j), i<m,j<n, Lambda=ker(Q) intersect Z^n,
  f=(g_(j+1)-g_j)_(j<n), and pi the orthogonal projection onto ker Q.
  If pi f is nonzero, then det(Lambda)||pi f||_2>=8^m. Hence
   det(Lambda)||f||_2<8^m implies f in rowspace(Q).
  If one eternal positive native source had det(Lambda_(m,ceil(A m)))
  <=C D^m for all sufficiently large m, with C,D>0, A>1 and D(9/8)^A<8,
  it would give a contradiction by connected rational-recurrence stitching.
  The construction of such a determinant bound is not asserted.
status: proved
tier: 0
depends_on: [L11880]
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11884_integral_native_gram_floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11884_integral_native_gram_floor/_proof|_proof]]: An integral augmented Gram gives a source-sensitive lower bound for the last primitive native kernel direction.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

**Dependency role.** [[theory/models_computation/L11880_affordable_kernel_recurrence_stitching/_index|L11880 supplies the row-space continuation and strict-overlap consumer]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated result is complete at author standing. The universal source-certificate supplier remains open.
