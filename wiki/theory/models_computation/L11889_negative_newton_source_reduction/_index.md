---
name: theory/models_computation/L11889_negative_newton_source_reduction
desc: "An eternal positive native source must have negative Newton coefficients at infinitely many orders."
tags: []
sources: []
id: L11889
statement: |
  A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
  Suppose one positive integer source has an eternal binary native path,
  put f_j=g_(j+1)-g_j, and put a_k=Delta^k f_0 at the unchanged origin.
  Then a_k<0 for infinitely many k. E9 denotes the nonexistence of an
  eternal positive integer binary native path.
  Consequently E9 is equivalent to finite native lifetime for every
  positive source in every finite set K_k of sources with at least k+1
  valid native digits and a_k<0. Each K_k lies below L_k-8^(k+1), with
  L_k=[16^(k+1)+(-1)^k-17]/34.
status: proved
tier: 0
depends_on: [L11887]
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11889_negative_newton_source_reduction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11889_negative_newton_source_reduction/_proof|_proof]]: An eternal positive native source must have negative Newton coefficients at infinitely many orders.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

**Dependency role.** [[theory/models_computation/L11887_newton_source_defect_budget/_index|L11887 bounds each negative source set while retaining the original]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated result is complete at author standing. The universal source-certificate supplier remains open.
