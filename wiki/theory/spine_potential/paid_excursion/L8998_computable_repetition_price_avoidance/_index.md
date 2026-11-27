---
name: theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance
desc: "A computable exponentially expanding native code has bounded prefix-repetition source prices."
tags: []
sources: []
id: L8998
statement: |
  There exists a computable, not eventually periodic binary code made
  of blocks 1101 and 1110 such that every coefficient prefix is live,
  lambda_(4n)=(27/16)^n, and for every repeated prefix U V^r, r>=2,
  with N=|U|+|V|>=768, one has |U|+r|V|<7N/6.
  Its unique native-three 2-adic source is computable. Every such repeated
  period has P_V/(P_V-Q_V)<=9, and the supremum of the numerical
  original-source lower prices
  [2^(|U|+r|V|)-(P_V-Q_V)*B_U-Q_U*B_V]/[P_U*(P_V-Q_V)]
  over all its repeated prefixes is finite. No ordinary-positive-source
  assertion is made.
status: proved
tier: 0
depends_on: [L8997]
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance/_proof|_proof]]: Proof of L8998.

***

The price is the lower bound obtained from
[[theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_index|L8997's original-source divisibility]].
This disproves forcing an unbounded repetition price from drift,
computability and native 2-adic coding alone. It neither supplies an
ordinary positive survivor nor defeats other arithmetic certificates.

## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). The [[research/spine_potential/paid_excursion/evidence/_index|shared exact evidence]]
checks the stated finite witnesses and controls; finite checks do not
replace the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
This mode runs all retained witness and repetition checks, while reducing the
separate small-source and symbolic-source scans.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] keeps the
unproved bound for one unchanged positive original separate from this result.
