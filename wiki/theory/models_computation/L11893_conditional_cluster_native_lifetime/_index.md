---
name: theory/models_computation/L11893_conditional_cluster_native_lifetime
desc: "Evertse Corollary 1 conditionally bounds native lifetimes with a fixed number of minority clusters."
tags: []
sources: []
id: L11893
statement: |
  A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
  Assuming Evertse (1984), Corollary 1 in its held integer-tuple form,
  for every fixed integer k>=1 and epsilon>0 there is a constant C(k,epsilon) such
  that a positive integer binary native word of length N, in which all
  occurrences of a chosen symbol lie in at most k disjoint intervals of
  total length ell, satisfies
  N<=(1+epsilon)[log_8(g_0+1)+log_8(9) ell]+C(k,epsilon).
  For at most k minority digits the ell term can be absorbed in C.
  The constant is ineffective, and no bound on a growing number of clusters
  or a universal native lifetime is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11893_conditional_cluster_native_lifetime

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11893_conditional_cluster_native_lifetime/_proof|_proof]]: Evertse Corollary 1 conditionally bounds native lifetimes with a fixed number of minority clusters.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

This is an author-recorded conditional deduction. The external corollary has claims-checked, proof-not-verified library standing. The two-minority theorem L11885 is independent of this premise.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

## How to verify

Read the primitive-normalization argument and the external corollary at its recorded standing. The executable entry point below checks finite native controls; it does not verify the external premise or replace the conditional proof. From the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated result is complete at author standing. The universal source-certificate supplier remains open.
