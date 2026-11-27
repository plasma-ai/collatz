---
name: theory/models_computation/L11863_sparse_positive_filter_measure_barrier
desc: "Under fair bits or the no-000 Parry law, changing positive filters with bounded support have almost surely bounded paid floors."
tags: []
sources: []
id: L11863
statement: |
  Under the fair independent binary law, and under the stationary Parry
  law on the binary subshift avoiding 000, the following holds almost surely.
  For every integer J>=1, the values 8^(m+1)/c(9/8)-1 are bounded over
  all m>=0 and all nonzero nonnegative integer polynomials c with at
  most J nonzero coefficients whose filtered outputs are constant for
  0<=i<=m. The coefficient heights and support positions are unrestricted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11863_sparse_positive_filter_measure_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11863_sparse_positive_filter_measure_barrier/_proof|_proof]]: Under fair bits or the no-000 Parry law, changing positive filters with bounded support have almost surely bounded paid floors; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

This limits a bounded number of taps even when the polynomial changes.
It does not concern every ordinary integer tape, or filters with unbounded support.

The argument is in [_proof.md](_proof.md). Its finite witnesses and checks
belong to the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/_index|integer-source evidence owner]].
The analytic proof, rather than a finite sample, supports any infinite or
almost-sure conclusion.

## How to verify

Read the statement and proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py
```

The evidence page identifies the exact finite coverage and limitations.

## Roadmap

The stated result has an author-recorded proof. Independent review remains
outstanding. Its use in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]]
does not discharge original-integer coverage or the full boundedness consumer.
