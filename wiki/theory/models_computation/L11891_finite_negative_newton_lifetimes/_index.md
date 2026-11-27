---
name: theory/models_computation/L11891_finite_negative_newton_lifetimes
desc: "Negative Newton differences through order twenty have fully covered finite native lifetimes."
tags: []
sources: []
id: L11891
statement: |
  A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
  For every integer 0<=k<=20 and every positive integer binary native
  source, if the first k+1 digits exist and the initial kth increment
  difference is negative, its native lifetime is at most 2k.
  Equivalently, survival through 2k+1 digits forces that difference to
  be nonnegative in this finite range of orders.
status: proved
tier: 0
depends_on: [L11887]
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11891_finite_negative_newton_lifetimes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11891_finite_negative_newton_lifetimes/_proof|_proof]]: Negative Newton differences through order twenty have fully covered finite native lifetimes.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

**Dependency role.** [[theory/models_computation/L11887_newton_source_defect_budget/_index|L11887 proves the low-order cone and the finite source budget]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated finite range has an author-level exact source-cover certificate. No unbounded-order lifetime bound is proved; the full termination supplier is L11890.
