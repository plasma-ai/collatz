---
name: theory/g0_cycles/L8560_global_canonical_content
desc: "Global formal-constant and binary leading-content bounds for original canonical forms."
tags: []
sources: []
id: L8560
statement: "On a once-unrolled literal 3x+1 arc, a nonzero form with at most three active integer coefficients of magnitude at most B and zero homogeneous coefficient has support exponent sum S <= (1+log2 3)b+1 and absolute value at most 2^(3b+3), where b=max(1,ceil(log2 B)). On a closed source whose denominator is prime to six it is an integer. On the PS law with all states at least one, an original canonical form of active height width w has either zero homogeneous coefficient, the shifted-state exception of L2328, or v2(R2) <= w+73 at every once-unrolled support cut. The zero-homogeneous canonical case has w<=13 or is an equal-height fallback, and every nonzero such constant has absolute value at most 2^42."
status: proved
tier: 0
depends_on: ["L2317", "L2326", "L2328"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8560_global_canonical_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8560_global_canonical_content/_proof|_proof]]: Global formal-constant and binary leading-content bounds for original canonical forms.

***

On a once-unrolled literal 3x+1 arc, a nonzero form with at most three active integer coefficients of magnitude at most B and zero homogeneous coefficient has support exponent sum S <= (1+log2 3)b+1 and absolute value at most 2^(3b+3), where b=max(1,ceil(log2 B)). On a closed source whose denominator is prime to six it is an integer. On the PS law with all states at least one, an original canonical form of active height width w has either zero homogeneous coefficient, the shifted-state exception of L2328, or v2(R2) <= w+73 at every once-unrolled support cut. The zero-homogeneous canonical case has w<=13 or is an equal-height fallback, and every nonzero such constant has absolute value at most 2^42.

[[theory/g0_cycles/L8560_global_canonical_content/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326 supplies endpoint content identities and single-prime cylinder atoms]]; [[theory/g0_cycles/L2328_canonical_content_alternative/_index|L2328 supplies canonical shifted exceptions and ordinary leading-content bounds]].
