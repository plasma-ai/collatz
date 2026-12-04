---
name: theory/g0_cycles/L8568_mixed_window_gap_decay
desc: "Qualified real-linear-form forcing for narrow mixed windows, retaining the closing defect."
tags: []
sources: []
id: L8568
statement: "Assume the LF3 consequence of the published Matveev premise imported by L2320, exactly as stated in this proof. There is an absolute c>0 such that the expected number of close PS canonical gaps with active labels in a climb window and a descent/closing window of band [H,H+W] tends to zero when W<=c*h/log(H+12)-10 for H<=(log K)^2 and W<=c*H/log(K+2)-10 above that cutoff. The constants are effective conditional on LF3 but no useful numerical onset is supplied. The wider intermediate-height mixed-resonance inequality remains open."
status: proved
tier: 0
depends_on: ["L2317", "L2320", "L2322", "L2328", "L8560", "L8561", "L2327"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8568_mixed_window_gap_decay

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8568_mixed_window_gap_decay/_proof|_proof]]: Qualified real-linear-form forcing for narrow mixed windows, retaining the closing defect.

***

Assume the LF3 consequence of the published Matveev premise imported by L2320, exactly as stated in this proof. There is an absolute c>0 such that the expected number of close PS canonical gaps with active labels in a climb window and a descent/closing window of band [H,H+W] tends to zero when W<=c*h/log(H+12)-10 for H<=(log K)^2 and W<=c*H/log(K+2)-10 above that cutoff. The constants are effective conditional on LF3 but no useful numerical onset is supplied. The wider intermediate-height mixed-resonance inequality remains open.

[[theory/g0_cycles/L8568_mixed_window_gap_decay/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted. The LF3 premise remains the qualified imported input of L2320; its proof is not reconstructed here.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2320_ps_strict_member_barrier/_index|L2320 supplies only the explicitly qualified LF3 and peak-transfer inputs]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L2328_canonical_content_alternative/_index|L2328 supplies canonical shifted exceptions and ordinary leading-content bounds]]; [[theory/g0_cycles/L8560_global_canonical_content/_index|L8560 bounds formal constants and canonical binary leading content]]; [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies actual prime tails and simultaneous branch truncation]]; [[theory/g0_cycles/L2327_narrow_band_gap_tails/_index|L2327 supplies deterministic regional arcs and affine offset bounds]].
