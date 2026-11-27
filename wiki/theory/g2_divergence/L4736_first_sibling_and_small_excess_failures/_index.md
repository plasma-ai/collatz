---
name: theory/g2_divergence/L4736_first_sibling_and_small_excess_failures
title: First-sibling domination and small odd-excess banks fail
desc: Complete small-source maxima certify a second-sibling winner and a unit-source paid entry whose normalized winners all need at least 42 extra odd steps.
tags: []
sources: []
id: L4736
statement: >-
  For the positive odd 3x+1 map, let M(z) be the maximum ordinary ancestor
  multiplier including the empty path, with each complete path priced 3^k/2^A.
  For an original n, let x_j be its jth odd state, A_j its complete halving
  count and P_j=3^j/2^A_j. Then M(2247)=M(8989)=1, whereas
  M(3371)=3^34/2^53>3/2, attained by source 1819. The first common odd
  state of sources 2247 and 1819 is 3371; the competitor's last predecessor
  is the second sibling 35957=16*2247+5. Thus first-positive-sibling
  domination fails. For original 1567 through its first six odd steps,
  the complete paid odd-source set is {703,937,1055,1249,1407}; the normalized
  sources with relative ratio in (1,3/2] are exactly 1055,1249,1407, with
  relative exponents (h,d)=(42,66),(45,71),(43,68) in 3^h/2^d. Every earlier
  odd anchor of 1567 has M(x_j)=P_j. For original 2247 through its first odd
  step, the complete normalized sources are 1819,1915,2047,2155 with
  (h,d)=(33,52),(38,60),(31,49),(36,57). These finite statements have no
  inverse-depth or individual-exponent cutoff.
status: proved
tier: 0
depends_on: [L4735]
created: 2026-10-29T01:12:52Z
updated: 2026-10-29T01:22:40Z
---

# First-sibling domination and small odd-excess banks fail

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4736_first_sibling_and_small_excess_failures/_proof|_proof]]: Complete small-source maxima certify a second-sibling winner and a unit-source paid entry whose normalized winners all need at least 42 extra odd steps.

***

**Standing.** Author-recorded proof and exact finite evidence, tier 0.
No independent verification or exclusion of an infinite positive source is
asserted.

For the positive odd 3x+1 map, let M(z) be the maximum ordinary ancestor
multiplier including the empty path, with each complete path priced 3^k/2^A.
For an original n, let x_j be its jth odd state, A_j its complete halving
count and P_j=3^j/2^A_j. Then M(2247)=M(8989)=1, whereas
M(3371)=3^34/2^53>3/2, attained by source 1819. The first common odd
state of sources 2247 and 1819 is 3371; the competitor's last predecessor
is the second sibling 35957=16*2247+5. Thus first-positive-sibling
domination fails. For original 1567 through its first six odd steps,
the complete paid odd-source set is {703,937,1055,1249,1407}; the normalized
sources with relative ratio in (1,3/2] are exactly 1055,1249,1407, with
relative exponents (h,d)=(42,66),(45,71),(43,68) in 3^h/2^d. Every earlier
odd anchor of 1567 has M(x_j)=P_j. For original 2247 through its first odd
step, the complete normalized sources are 1819,1915,2047,2155 with
(h,d)=(33,52),(38,60),(31,49),(36,57). These finite statements have no
inverse-depth or individual-exponent cutoff.

The [_proof.md](_proof.md) supplies the argument and its controls. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/_index|first-meeting research sketch]] explains the
remaining full-price coverage obligation.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/evidence/main.py
```

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/evidence/_index|evidence index]] states the
finite coverage and the separate mathematical reductions it checks.

## Roadmap

The stated result is proved at author scope. Constructing a paid ordinary
source for every hypothetical potential minimum remains open; this result
does not discharge that obligation.

**Dependency roles.** [[theory/g2_divergence/L4735_full_price_first_meetings/_index|L4735]] supplies the positive-forcing source bound and first-meeting price comparison used in the complete finite enumeration.
