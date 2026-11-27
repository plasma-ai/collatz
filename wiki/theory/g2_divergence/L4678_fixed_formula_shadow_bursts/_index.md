---
name: theory/g2_divergence/L4678_fixed_formula_shadow_bursts
title: Fixed-formula expanding shadow bursts with paid preload
desc: Arbitrarily long expanding finite bursts retain one paid source formula and full initial depth twelve; their explicit preload cannot be covered by those bursts.
tags: []
sources: []
id: L4678
statement: |
  For every R>=1 and either n=0 or n=1 modulo 3 there is a positive
  integer n and its original m=(43n-21221)/64 with d(n)=4, d(m)=5,
  D(n)=12 and J_9(m)<J_9(n), where d(x)=v2(x+1) and
  D(x)=sup_(s>=0)(3*d(T^s(x))-2s). Put K=9+9R. There is j in a
  specified residue class modulo 2^(K-8), with j>=4K+10, such that
  at u=27+33j the actual slope and carry are
  a=43/(64*3^(5+j)), b=-33+6a. The next K output bits are odd,
  the input bits are 101101010(111111110)^R, and the input expands
  with homogeneous multiplier 3^(5+8R)/2^K>1. A following output-even
  reset returns -b to (399/2,400] in at most K steps. The entire
  input forward J_9 floor holds through u+2K+6. Every j giving this
  burst satisfies j=148 modulo 1024 and K<2j+41, hence 3K<66j:
  this burst cannot cover the preceding 33j-clock preload in D.
  These are varying finite positive completions, not one divergent orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:26:31Z
---

# Fixed-formula expanding shadow bursts with paid preload

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/_proof|_proof]]: Exact guards, positive completions, finite floors, a bounded negative reset, and an all-parameter charge for a fixed rational center.

[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|evidence/]]: Reconstructs positive originals, full depth cutoffs, finite floor failures, symbolic preload classes, center contacts and native controls.

***

The [construction and arithmetic charge](_proof.md) are author-recorded,
tier 0. The originals vary with the parameter; the floor is asserted only
through the specified finite clock. No all-ancestor minimum, divergent
integer, or arbitrary-H2 source supplier is constructed.

**Area frame.**
[[theory/g2_divergence/_index|The divergence chapter distinguishes ordinary completions from infinite source supply]].

## How to verify

Read the symbolic proof and run, from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/main.py
```

The [[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|evidence states its exact finite coverage]],
including modular exponent classes, two literal positive completions,
whole depth cutoffs, and the retained finite charge counterexamples.

## Roadmap

The family and its preload obstruction are complete at author standing.
[[research/g2_original_source_carry/center_accounting|A charge for changing negative centers is the remaining generalization]];
the fixed center used here does not supply that charge for arbitrary H2.
