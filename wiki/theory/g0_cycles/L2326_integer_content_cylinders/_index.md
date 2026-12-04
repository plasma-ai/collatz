---
name: theory/g0_cycles/L2326_integer_content_cylinders
desc: "Integer endpoint identities and single-prime cylinder tails after deterministic content removal."
tags: []
sources: []
id: "L2326"
statement: "For a literal rational 3x+1 source x_t=n_t/D with gcd(D,6)=1 and an integer form T on a once-unrolled support arc f..l, the cleared integers R2,C2,C3 defined in the proof satisfy 3^(l-f)*D*T=R2*n_l+C2*D and 2^S*D*T=R2*n_f+C3*D. Their magnitudes are at most 2*B*L*3^L*2^S. After dividing out k=v_p(R2), a dynamic tail of j further digits is one unit congruence modulo p^j at the appropriate endpoint. On the PS law, conditional on this form's internal and endpoint blocks and sufficient fresh complementary length, these tails have bounds C*2^(-j/6) for p=2 and C*2^(-j/4) for p=3. No product of prime tails is asserted."
status: "proved"
tier: 0
depends_on: ["L2317"]
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# theory/g0_cycles/L2326_integer_content_cylinders

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2326_integer_content_cylinders/_proof|_proof]]: Integer endpoint identities and single-prime cylinder tails after deterministic content removal.

***

For a literal rational 3x+1 source x_t=n_t/D with gcd(D,6)=1 and an integer form T on a once-unrolled support arc f..l, the cleared integers R2,C2,C3 defined in the proof satisfy 3^(l-f)*D*T=R2*n_l+C2*D and 2^S*D*T=R2*n_f+C3*D. Their magnitudes are at most 2*B*L*3^L*2^S. After dividing out k=v_p(R2), a dynamic tail of j further digits is one unit congruence modulo p^j at the appropriate endpoint. On the PS law, conditional on this form's internal and endpoint blocks and sufficient fresh complementary length, these tails have bounds C*2^(-j/6) for p=2 and C*2^(-j/4) for p=3. No product of prime tails is asserted.

[[theory/g0_cycles/L2326_integer_content_cylinders/_proof|The author argument]] states the definitions and proof. The finite supporting checks are in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]].

Standing: author-recorded, tier 0. No independent verification, keystone, all-height barrier or L526 proof is claimed.

## Roadmap

The stated result is proved at author standing. The target-side gap is recorded in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/_index|the complete local sketch]].
