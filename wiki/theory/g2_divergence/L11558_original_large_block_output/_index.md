---
name: theory/g2_divergence/L11558_original_large_block_output
title: "A paid dyadic output for the 2187 over 2048 language"
desc: "A whole eleven-step binary input supplies one unchanged cheaper source with full depth at most twelve and its original gain retained."
tags: []
sources: []
id: L11558
statement: "For a positive ordinary input with entire word in {C=11110111000,E=11110110100}^N and N=n+1, set M=m+1=(N-4080)/256 if its first letter is C and (N-4208)/128 otherwise. Then m is positive integral, J9(m)/J9(n)<2^-72 or2^-47 respectively, m diverges, and D(T^s m)<=12 at every source clock. With r=2 or1 respectively and t=11j,s=t-r,j>=1, the original gain ratio is2^-r. Its original completion increment is at most(9315/139-(2^r-1))/2^r."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:13:17Z
---

# A paid dyadic output for the 2187 over 2048 language

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11558_original_large_block_output/_proof|_proof]]: Complete author argument with ordinary guards and original-source scope.

***

The [complete author argument](_proof.md) has tier0 standing. No
independent review, target proof or all-positive alphabet exclusion is asserted.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.


## Roadmap

The stated result has a complete author argument. The remaining research
obligation is the whole-source acquisition and joint full-depth bound under
the complete minimum, beyond these restricted hypotheses and finite witnesses.
