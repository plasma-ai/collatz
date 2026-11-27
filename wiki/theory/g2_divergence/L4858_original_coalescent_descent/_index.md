---
name: theory/g2_divergence/L4858_original_coalescent_descent
title: A smaller original with the same future after a variable odd run
desc: An explicit half-source merger excludes the whole paid phase-entry cylinder, while exact late prices and ternary denominators delimit its extension.
tags: []
sources: []
id: L4858
statement: |
  Let T(x)=x/2 for even positive x and (3x+1)/2 for odd positive x.
  If an odd x>=3 has literal initial word 1^r00, r>=1, then h=(x-1)/2
  has literal initial word 1^(r-1)01 and T^(r+1)(h)=T^(r+2)(x).
  In particular, let J=111110111000. If an ordinary positive original n
  begins J1^r00, then h=(6561n+2817)/8192 is an ordinary integer with
  0<h<n and T^(r+1)(h)=T^(r+14)(n). Thus this entire source class contains
  no least positive divergent H2 source. For r=6 the input cylinder is
  n=1026719 modulo 1048576 and the output word is 1111101.
  In that cylinder d(n)=d(h)=5, so the proper integer height
  J_9(x)=2^d(x)*oddpart(x+1)^9 also satisfies J_9(h)<J_9(n),
  where d(x)=v2(x+1) and oddpart removes all factors of two.
  If this r=6 cylinder instead occurs at x=T^t(n), after a word u of
  weight s and carry C_u, the local original h_x is below n exactly when
  (2^(t+13)-3^(s+8))n>6561C_u+2817*2^t. Its formal pullback through
  that unchanged u has ternary valuation -s whenever s>=1, so is not
  an ordinary integer. These late-entry limits do not exclude different
  output prefixes or other originally paid operations.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:29:12Z
---

# A smaller original with the same future after a variable odd run

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4858_original_coalescent_descent/_proof|_proof]]: Literal word formulas prove the merger and complete twelve-step acquisition; a ternary unit blocks the proposed late pullback.

[[theory/g2_divergence/L4858_original_coalescent_descent/evidence/_index|evidence/]]: All-cylinder word identities, exact original prices, signed and quinary controls, and the retained half-source continuation tests.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g2_divergence/L4858_original_coalescent_descent/_proof|proof]]
establishes ordinary integrality, the complete original price and an exact
common future. No independent examination or whole-L528 proof is claimed.

## Roadmap

The first twelve actual input steps pay a half-source merger after any
nonempty odd run followed by two zeros. This excludes every original
covered by the acquisition guard in
[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|L4855]],
regardless of its later phase exits. It uses a different smaller original;
it does not assert unrestricted depth transport for L4855's output.

At a later occurrence, the original price can fail and the unchanged-prefix
pullback is never integral after an odd input step. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_half_source|half-source continuation]]
keeps the surviving actual branch, its terminal family and its open
divergence and full-depth obligations explicit. Occurrence of a paid merger
on an arbitrary hypothetical bad source remains unproved.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4858_original_coalescent_descent/evidence/main.py
```

The [[theory/g2_divergence/L4858_original_coalescent_descent/evidence/_index|evidence scope]]
distinguishes the all-cylinder identities from finite actual-orbit controls
and the continuation's symbolic convergent counterfamilies.
