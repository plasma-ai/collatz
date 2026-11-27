---
name: theory/g2_divergence/L12998_bounded_defect_h2_controls
title: "Expanding depth-two controls with bounded defect spacing"
desc: "Two expanding parity blocks have positive center-five defects and arbitrary positive convergent lifts; formal H2 does not force increasingly long pure 110 stretches."
tags: []
sources: []
id: L12998
statement: |
  Let A=(110)^3 10 and B=(110)^4 10 be shortcut-three parity
  blocks, with 1 an odd step. Their affine maps are
  (2187x+3767)/2048 and (19683x+41071)/16384. Every nonempty
  prefix of either block takes a positive formal value strictly
  above its block-start value, and all odd runs have length at
  most 2. In z=x+5 each block acts as
  z -> (3/4)(9/8)^a z+3/2, for a=3 or 4. Every nonempty finite
  concatenation w of A,B, of length L, odd count O and affine
  constant C, has arbitrarily large positive integer realizations
  n=(2^(L+h)-C)/3^O with endpoint 2^h, h>=2. Their complete
  orbits converge to the 1,2 cycle, have odd runs at most 2,
  start at a full-pd point of depth 2, and stay strictly above
  n throughout w. Any infinite A/B concatenation is a formal
  depth-two H2 word with exponential homogeneous growth and
  finite normalized real carry. It has no occurrence of (110)^5.
  No ordinary positive realization of an infinite word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:15:36Z
---

# Expanding depth-two controls with bounded defect spacing

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12998_bounded_defect_h2_controls/_proof|_proof]]: Exact prefix expansion and a primitive-root lift prove the bounded-defect control construction.

[[theory/g2_divergence/L12998_bounded_defect_h2_controls/evidence/_index|evidence/]]: Exact block maps, prefix expansion, modular lifts and two ordinary forward replays, with an ancillary bounded-bank counterexample.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives the
block maps and ordinary convergent lifts. Its infinite assertion concerns
formal parity words, not a positive integer counterexample.

The [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/carry_price_forcing|carry-compression analysis]]
uses these controls to test forcing from shallow H2 and long expanding
prefixes. They complement [[theory/g2_divergence/L12990_positive_h2_expanding_prefixes/_index|L12990's positive expanding controls]]
by bounding every pure110 stretch and making each center-five block
defect positive. Neither family replaces global leastness of one fixed
divergent source.

## How to verify

Read the [proof](_proof.md), including the modular construction of the
ordinary source. From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12998_bounded_defect_h2_controls/evidence/main.py
```

The [evidence account](evidence/_index.md) distinguishes complete forward
replay of the small controls from exact symbolic certification of larger
ones. The infinite statements rest on the proof.

## Roadmap

Formal H2, finite real completion and bounded defect spacing do not acquire
source-supported paid rows. The open forcing step must use further
ordinary-source information; these controls do not establish that such
a step is impossible.
