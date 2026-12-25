---
name: theory/spine_potential/paid_excursion/L8996_calibrated_linear_source_price
desc: "Open linear-in-source coefficient price with clock exponent 41/40 and a uniform constant."
tags: []
sources: []
id: L8996
statement: |
  There exists C>0 such that for every positive integer m and every
  nonnegative integer u divisible by four before its first native shortcut-three coefficient
  dip below one, lambda_u <= C*(m+1)*(u+1)^(41/40).
status: open
depends_on: []
created: 2026-10-28T04:56:08Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/paid_excursion/L8996_calibrated_linear_source_price

[[theory/spine_potential/paid_excursion/_index|..]]

***

This is a sufficient quantitative supplier for the
[[research/spine_potential/paid_excursion/_index|whole-target upper estimate]], not a claim known to be
necessary for L529. A uniform constant is required across sources;
finite tests cannot replace that quantifier. The threshold 1/40 is
strictly below the consumer's 1/39. The stronger clock-one claim
[[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|L8989]] also remains open.

## Verification

Open; no verification tier is asserted. The [[research/spine_potential/paid_excursion/evidence/_index|shared exact evidence]]
checks the stated finite witnesses and controls; finite checks do not
replace the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
This mode runs all retained witness and repetition checks, while reducing the
separate small-source and symbolic-source scans.

## Roadmap

The stated uniform arithmetic estimate remains open. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] keeps the
unproved bound for one unchanged positive original separate from this result.

The price implies the clock-free price L9002, by
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0), which removes the clock factor]],
with exponent 1579/21 and a constant explicit in C, or with exponent 25
and an ineffective constant.
