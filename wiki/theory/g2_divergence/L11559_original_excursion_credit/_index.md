---
name: theory/g2_divergence/L11559_original_excursion_credit
title: "Full original credit for a contracting graph excursion"
desc: "Exact original-gain normalization bounds all positive relative charges in a repeated contracting excursion by the inverse final entry."
tags: []
sources: []
id: L11559
statement: "For an actual positive pair at native G:y=(17x-95)/36, the paired words input1111100000000001110111110 and source0011100001111110111000100 return to G. With shifted X=x+1,Y=y+1, rho=(Y-aX)/(aX), the sum V of max(0,log((1+rho_next)/(1+rho))) over the tile is at most C/X, C=191884184/1003833. Over any finite consecutive run of these actual tiles it is at most C/((1-r)X_last)<283/X_last, where r=5410585/16777216 and X_last is the final tile entry. For the original AA pair M=(459N-312)/1024 at clocks t-s=8, every affine state satisfies a P_input/Q_source=459/1024 and the complete deposit-product identity given in the proof."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:13:17Z
---

# Full original credit for a contracting graph excursion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11559_original_excursion_credit/_proof|_proof]]: Complete author argument with ordinary guards and original-source scope.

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
