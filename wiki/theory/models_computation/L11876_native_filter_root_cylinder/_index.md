---
name: theory/models_computation/L11876_native_filter_root_cylinder
desc: "The sole signed-filter root can be tested against the complete positive integer source cylinder without selecting a new lift."
tags: []
sources: []
id: L11876
statement: |
  For a binary word e of length N and a constant-output integer filter c
  of degree d with N>=m+d+1 and c(9/8)!=0, put z_0=0,
  z_(j+1)=(9z_j+e_j)/8, lambda=c(9/8)/8 and
  eta=sum_j c_j*(z_(j+1)-z_j). If beta=-eta/lambda is not a positive integer
  in the word cylinder modulo 8^N, then every positive integer source
  realizing e satisfies g_0>F(c,m). The cylinder residue is
  -P_e*9^(-N) modulo 8^N, P_e=sum_i e_i*8^i*9^(N-1-i).
status: proved
tier: 0
depends_on: ["L11858"]
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T17:07:27Z
---

# theory/models_computation/L11876_native_filter_root_cylinder

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11876_native_filter_root_cylinder/_proof|_proof]]: The sole signed-filter root can be tested against the complete positive integer source cylinder without selecting a new lift. Argument.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E_9 exclusion or proof of L529 is asserted.

The sole signed-filter root can be tested against the complete positive integer source cylinder without selecting a new lift.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/_index|overlap-filter research owner]] explains its role and the
remaining original-integer coverage obligation.

## How to verify

Read the precise statement and argument. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/evidence/_index|exact evidence owner]] replays the retained finite
inputs with integer and rational arithmetic. It does not prove a universal
coverage theorem.

## Roadmap

The stated finite result is complete at author standing. The related
all-integer supplier remains open as explained by the research owner.

**Dependency roles.** [[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858 supplies the conditional signed source price]].
