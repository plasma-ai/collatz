---
name: theory/models_computation/L11892_rotation_interval_kernel_gram
desc: "Rotation codings by a fixed number of intervals admit explicit primitive kernel Gram bounds."
tags: []
sources: []
id: L11892
statement: |
  Let a binary word be obtained by coding a circle rotation by a union
  of at most t>=1 half-open intervals, allowing rational slopes and boundary
  phases. For its difference Hankel matrix Q with m>=1 rows and n>=1 columns,
  s=rank Q>=1, and Lambda=ker(Q) intersect Z^n,
  det(Lambda)^2<=s^2(4t^2)^s binom(n,s)<=n^2(1+4t^2)^n.
  At rank zero the covolume is one. For t=1,n=2m one has
  det(Lambda)<=m4^m. These bounds exclude eternal positive native sources
  of this form for t<=3 using the stated Gram consumer.
status: proved
tier: 0
depends_on: [L11884]
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11892_rotation_interval_kernel_gram

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11892_rotation_interval_kernel_gram/_proof|_proof]]: Rotation codings by a fixed number of intervals admit explicit primitive kernel Gram bounds.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

The proof also records the simpler factor-return argument, which already covers t<=8. This matrix certificate is not a new arbitrary-tape coverage theorem.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

**Dependency role.** [[theory/models_computation/L11884_integral_native_gram_floor/_index|L11884 supplies the saturated determinant comparison and connected source consumer]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated result is complete at author standing. The universal source-certificate supplier remains open.
