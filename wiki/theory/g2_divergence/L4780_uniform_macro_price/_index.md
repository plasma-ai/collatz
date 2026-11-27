---
name: theory/g2_divergence/L4780_uniform_macro_price
title: "Uniform price for the common-slope power bank"
desc: "D12 is the open uniform arithmetic estimate for literal 23/32 macro futures with their original power source."
tags: []
sources: []
id: L4780
statement: |
  There exists a real C such that for every ordinary N>=20 with
  N congruent to 20 modulo 30 and v_2(N) in {1,2}, and every
  accepted literal word w from Z_N=7(3^N-1)/22 of the form of m>=1
  consecutive macros in {23,32}, under
  f_d(z)=(3^d*z+2^d)/2^(d+1), with all departures and endpoint
  depths in {2,3}, one has
  7m<=(1/20)*log_2(805*3^(N+5m))+12*min(n_23,n_32)+C.
  Here n_23+n_32=m, and C is independent of N, m, the macro code,
  arity, coefficient patterns, and all exceptional subspaces.
status: open
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:27:54Z
---

# Uniform price for the common-slope power bank

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open; no uniform C is proved. No strict-weakening
classification relative to L528 is claimed.

[[theory/g2_divergence/L4778_common_slope_power_bank/_index|The common-slope bank]] has
a fixed denominator and fixed places, with dimension k+2 for
k=min(number of 23 macros, number of 32 macros). Its source
remains 805*3^(N+5m). Rank and arity still grow with k.

If D12 holds, writing L=log_2(3) and using k<=m/2 gives

```text
7m <= (L/20)N+(6+L/4)m+C',
7m <= [7L/(5(4-L))]N+C'' < (23/25)N+C''.
```

The final strict inequality follows from 3^29<2^46. This conclusion
is restricted to the macro language; it is not W6 on arbitrary
depth words and does not cover growing pasts or H2.

## Roadmap

[[theory/g2_divergence/L4779_repeated_word_original_power/_index|The repeated-word estimate handles fixed period-defect complexity]],
with all period lengths paid. Unbounded residual complexity remains.
The [[theory/g2_divergence/L4781_uniform_extra_place_price/_index|formal extra-place counterfamily]]
refutes a generic enlarged-product price, not D12, because its
formal code is not a literal future of its source.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/_index|live attempt]] is to quotient structured bank-only
relations with exact coefficients, then bound their accumulated cost
and the heights of source-involving exceptions. A fixed alphabet,
the classical fixed-dimensional Subspace Theorem, or a solution
count from ESS does not supply that uniform height estimate.

## How to test proposed repairs

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/evidence/_index|shared evidence]] retains both common-slope
baselines, literal source guards, the formal counterfamily and
ordinary nonpowers. A repair must preserve their distinct scopes.
