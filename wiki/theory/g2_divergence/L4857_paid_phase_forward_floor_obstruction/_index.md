---
name: theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction
title: Finite forward floors do not control the paid phase's complete depth
desc: Loop insertion yields convergent ordinary sources with full input envelope 15, arbitrarily long noncontracting prefixes and unbounded paid-output envelopes.
tags: []
sources: []
id: L4857
statement: |
  For the positive shortcut Collatz map, define d_n(t)=v2(T^t(n)+1)
  and D_n(0)=sup_{t>=0}(3d_n(t)-2t). Put
  H=1111101110001111110011000, V=11110111000,
  E=00001001010011100, C=011101, P=01010000,
  and m(n)=(334611n-565407437)/2^25.
  For every q>=1 there are arbitrarily large ordinary positive convergent
  n with literal prefix w_q=H V^86 E C^q, of length L=988+6q,
  such that D_n(0)=15, T^t(n)>=n for every 0<=t<=L, and m(n) is an
  ordinary positive integer less than n/100. This same original m(n)
  has literal prefix V^86 P 1^(9+6q), hence D_m(0)>=18q-1881.
  Consequently no uniform same-cut output-envelope bound follows from
  D_n(0)=15 and the forward floor through this witnessed finite prefix.
  The sources vary with q; the statement gives no infinite forward floor
  or divergent ordinary counterexample and refutes no eventual
  source-dependent H2 transport assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:29:12Z
---

# Finite forward floors do not control the paid phase's complete depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_proof|_proof]]: Exact negative shadows force finite ordinary bursts; complete prefix multipliers and terminal powers of two certify the forward floor and input depth.

[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/evidence/_index|evidence/]]: Recompute the rational shadows, exact threshold 86, five actual positive lifts and their full-depth convergent completions.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_proof|proof]]
constructs symbolic positive convergent completions and retains one fixed
original output for each input. No independent examination is claimed.

## Roadmap

The formula is the original paid phase of
[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|L4855]].
The obstruction defeats a proposed uniform full-envelope estimate even
after requiring an arbitrarily long finite forward floor. It does not
refute that claim's specified infinite language or a later-cut selector.

Full component minimality is stronger than the forward floor:
[[theory/g2_divergence/L4858_original_coalescent_descent/_index|L4858 supplies a different, smaller coalescent original]]
for every source in this family. Thus this obstruction cannot by itself
defeat an argument exploiting all smaller originals. Its role in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap|whole-target sketch]]
is to reject the weaker envelope supplier at its exact quantifiers.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/evidence/main.py
```

The [[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/evidence/_index|evidence]]
checks exact rational shadows, the loop count 86, actual positive finite
lifts and symbolic convergent completions without expanding huge powers.
