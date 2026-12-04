---
name: theory/g0_cycles/L8561_actual_canonical_prime_tails
desc: "Width-independent actual binary tails, logarithmic-onset ternary tails, and simultaneous logarithmic branches."
tags: []
sources: []
id: L8561
statement: "For sufficiently large PS periods, a fixed original-canonical or primitive-pair recipe, with realization included in the event, satisfies Pr(T!=0 and v2(DT)>=r and recipe realized)<=C*2^(-r/12) for 200<=r<=K/4. Writing kappa=1+floor(log_3(max(1,w))) for its active height width w, its ternary counterpart is at most C*2^(-r/400) for max(4000,1000*kappa)<=r<=K/4. Consequently, for each fixed p>0, outside a set of probability O(K^(-p-5)), every actual nonzero original canonical form and primitive pair has both branch valuations at most ceil(400(p+8)log2 K), for sufficiently large K. No independence between the two prime events is assumed."
status: proved
tier: 0
depends_on: ["L2317", "L2326", "L2328", "L8560"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8561_actual_canonical_prime_tails

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8561_actual_canonical_prime_tails/_proof|_proof]]: Width-independent actual binary tails, logarithmic-onset ternary tails, and simultaneous logarithmic branches.

***

For sufficiently large PS periods, a fixed original-canonical or primitive-pair recipe, with realization included in the event, satisfies Pr(T!=0 and v2(DT)>=r and recipe realized)<=C*2^(-r/12) for 200<=r<=K/4. Writing kappa=1+floor(log_3(max(1,w))) for its active height width w, its ternary counterpart is at most C*2^(-r/400) for max(4000,1000*kappa)<=r<=K/4. Consequently, for each fixed p>0, outside a set of probability O(K^(-p-5)), every actual nonzero original canonical form and primitive pair has both branch valuations at most ceil(400(p+8)log2 K), for sufficiently large K. No independence between the two prime events is assumed.

[[theory/g0_cycles/L8561_actual_canonical_prime_tails/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326 supplies endpoint content identities and single-prime cylinder atoms]]; [[theory/g0_cycles/L2328_canonical_content_alternative/_index|L2328 supplies canonical shifted exceptions and ordinary leading-content bounds]]; [[theory/g0_cycles/L8560_global_canonical_content/_index|L8560 bounds formal constants and canonical binary leading content]].
