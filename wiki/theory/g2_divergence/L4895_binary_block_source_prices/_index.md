---
name: theory/g2_divergence/L4895_binary_block_source_prices
title: "Binary block cylinders and their original-source prices"
desc: "Two expanding parity blocks give an exact least-source criterion; periodic addresses are excluded but aperiodic ordinary realization remains open."
tags: []
sources: []
id: L4895
statement: |
  For the shortcut 3x+1 map let M0=1101110 and M1=1110110.
  Their affine block maps are (243x+287)/128 and (243x+251)/128.
  A positive ordinary orbit with parity word in {M0,M1}^N would
  diverge and have every odd run of length at most three.
  For a k-block address sigma, k>=1, define B_empty=0 and
  B_(sigma i)=243 B_sigma+2^(7k) B_i, where B_0=287,B_1=251.
  Its cylinder is r_sigma modulo 2^(7k), with
  r_sigma=(-B_sigma)*(243^k)^(-1) modulo 2^(7k) and
  0<r_sigma<2^(7k). Each extension has
  r_(sigma i)=r_sigma+2^(7k)j for an integer 0<=j<=127.
  The minima m_k=min_(|sigma|=k)r_sigma are nondecreasing.
  No positive ordinary infinite realization exists if and only if
  m_k tends to infinity. Every eventually periodic address is excluded.
  If any positive ordinary divergent orbit has eventually bounded odd
  runs, the least such source has unbounded half-source lag. Indeed
  for a divergent input, under eventual |a|<=K and eventual odd-run
  bound R, companion runs are eventually at most (2K+1)R+2K and
  the companion diverges.
  Exclusion of aperiodic positive ordinary binary-block sources,
  denoted GE_bin, remains open.
status: proved
tier: 0
depends_on: [L4873]
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T14:34:30Z
---

# Binary block cylinders and their original-source prices

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4895_binary_block_source_prices/_proof|_proof]]: Nested cylinder minima exactly encode the ordinary-source obstruction; periodic addresses have a negative rational source.

[[theory/g2_divergence/L4895_binary_block_source_prices/evidence/_index|evidence/]]: Enumerate every address through fourteen blocks and replay each least minimizing positive source.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the block algebra, exact source-price criterion, periodic exclusion and
bounded-lag reduction. **GE_bin remains open:** exclude a positive ordinary
integer whose full shortcut parity word is an infinite concatenation of
1101110 and 1110110. The equivalence with m_k tending to infinity is an
exact reformulation of this extra target, not a strictly weaker supplier.

**Dependency role.**
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873's ordinary divergence transfer]]
is used only in the bounded-lag descent reduction. The cylinder arithmetic
and periodic exclusion are elementary and do not use a completion-defect
selection or a Subspace Theorem premise.

## Roadmap

The remaining input is unbounded original-source price along every
aperiodic address, or a descent argument for the unbounded-lag remainder
in the broader bounded-odd-run class. Choosing its least member does not
preserve the binary block language. A larger finite census gives no
all-depth source bound. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_binary_blocks|binary-block research page]]
records the precise open alternative and its finite first test.

## How to verify

Read the proof and run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4895_binary_block_source_prices/evidence/main.py

The exact evidence enumerates every address through 14 blocks and replays
each minimizing source. It proves no lower bound for all k.
