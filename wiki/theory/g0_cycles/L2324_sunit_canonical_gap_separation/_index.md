---
name: theory/g0_cycles/L2324_sunit_canonical_gap_separation
desc: "Restricted asymptotic canonical-gap separation from a relative S-unit bound, with actual divisors and vanishing subsums retained."
tags: []
sources: ["evertse_1984_sums_of_s_units"]
id: "L2324"
statement: "Assume Evertse (1984), Theorem 2, in its published rational S-unit specialization. In the parity-separated source law with 0<Lambda=E-K*log2(3)<1, put h=floor(log2 xmin), let W be the maximum active support height of two nonzero original canonical forms minus h, and let V=max_i(v2(D*T_i)+log2(3)*v3(D*T_i)). For fixed a,b>=0 with b+4a<1, uniformly over sources with sufficiently large h, W<=a*h and V<=b*h exclude a distinct canonical norm gap below two. Zero leading subsums are allowed. If a zero-subsum-free residual of the prescribed at-most-24-unit expansion retains at least a 2^(-d*h) fraction of its largest original term, the stronger conditions a+d<1 and b+d<1 suffice. The onset is not effective here; no all-height probability estimate is asserted."
status: "proved"
tier: 0
depends_on: ["L2317", "L2322"]
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# theory/g0_cycles/L2324_sunit_canonical_gap_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_proof|_proof]]: Restricted asymptotic canonical-gap separation from a relative S-unit bound, with actual divisors and vanishing subsums retained.

***

Assume Evertse (1984), Theorem 2, in its published rational S-unit specialization. In the parity-separated source law with 0<Lambda=E-K*log2(3)<1, put h=floor(log2 xmin), let W be the maximum active support height of two nonzero original canonical forms minus h, and let V=max_i(v2(D*T_i)+log2(3)*v3(D*T_i)). For fixed a,b>=0 with b+4a<1, uniformly over sources with sufficiently large h, W<=a*h and V<=b*h exclude a distinct canonical norm gap below two. Zero leading subsums are allowed. If a zero-subsum-free residual of the prescribed at-most-24-unit expansion retains at least a 2^(-d*h) fraction of its largest original term, the stronger conditions a+d<1 and b+d<1 suffice. The onset is not effective here; no all-height probability estimate is asserted.

[[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_proof|The complete author argument]] supplies the definitions and scope. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/_index|shared exact replay]] checks the finite witnesses and first tests.

Standing: author-recorded, tier 0; no independent verification or solution of L526 is claimed.

## Roadmap

The stated result is proved at author standing. Its target-side limitations and the exact remaining inputs are in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/remaining_links|the canonical-gap sketch]].
