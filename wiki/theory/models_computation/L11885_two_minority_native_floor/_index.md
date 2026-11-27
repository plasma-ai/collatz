---
name: theory/models_computation/L11885_two_minority_native_floor
desc: "Two minority digits already force a positive native increment sum of at least eight to the depth."
tags: []
sources: []
id: L11885
statement: |
  A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
  Let a positive integer binary native window have N=m+n digits,
  m>=1 and n>m. If at most two digits are ones or at most two are zeros,
  then g_n-g_0>=8^m. Consequently
  B_(m,n)=8^m/[((9/8)^n-1)(g_0+1)+2n]<1.
  The statement applies to every positive source of the whole cylinder.
status: proved
tier: 0
depends_on: [L11873]
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:55:03Z
---

# theory/models_computation/L11885_two_minority_native_floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11885_two_minority_native_floor/_proof|_proof]]: Two minority digits already force a positive native increment sum of at least eight to the depth.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

[[theory/models_computation/L11883_sparse_native_affordability/_index|L11883 is the one-minority special case]]. The graph proof covers all scales and both minority symbols.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

**Dependency role.** [[theory/models_computation/L11873_overlap_native_filter_family/_index|L11873 supplies divisibility of the filtered increment by eight to the depth]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated result is complete at author standing. The universal source-certificate supplier remains open.
