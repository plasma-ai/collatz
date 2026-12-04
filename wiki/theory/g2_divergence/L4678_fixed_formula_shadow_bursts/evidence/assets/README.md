# theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/assets

Exact finite circuit words, original integers and reset obligations consumed by the carry checker.

`circuits.json` holds the six-circuit word and one original; the other
ternary class is reconstructed by the same completion. `margins.json`
holds the raised-target word and both originals. Their circuit rows give
exact return clocks, signed carries, defects, burst lengths and cover
margins. `reset_witnesses.json` holds the literal original pairs and
floor/depth obligations of the immediate-reset, extra-growth and
shortened-burst tests. These are finite witnesses, not success logs;
the checker replays the asserted properties.
