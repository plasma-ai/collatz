---
name: theory/models_computation/L11886_uv_finite_gram_cutoff
desc: "A retained U/V word violates the finite Gram cutoff even after row-lattice saturation."
tags: []
sources: []
id: L11886
statement: |
  For every concatenation of U=(0011)^3 and V=(001011)^2 of length 3m with m>=1,
  put Q_(i,j)=e_(i+j+1)-e_(i+j), i<m,j<2m, and
  Lambda=ker(Q) intersect Z^(2m). Then det(Lambda)^2<=(8^6/9^4)^m.
status: refuted
tier: 0
depends_on: [L11884]
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11886_uv_finite_gram_cutoff

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11886_uv_finite_gram_cutoff/_refutation|_refutation]]: A retained U/V word violates the finite Gram cutoff even after row-lattice saturation.

***

**Standing.** Author-recorded refutation, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_refutation.md](_refutation.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

**Dependency role.** [[theory/models_computation/L11884_integral_native_gram_floor/_index|L11884 supplies the primitive orthogonal-lattice covolume identity]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The finite all-word cutoff is refuted. Eventual, prefactor, favorable-scale and original-source-qualified variants remain open.
