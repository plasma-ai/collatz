---
name: theory/g2_divergence/L4735_full_price_first_meetings
title: Full-price first meetings and gain normalization
desc: Every ordinary first merger factors through an explicit sibling with the complete original price; a paid merger at price at least one admits gain in (1,3/2].
tags: []
sources: []
id: L4735
statement: >-
  Let x_0=n,x_1,... be distinct positive odd states under the odd 3x+1
  map, a_j=v2(3*x_j+1), A_j=sum_(i<j)a_i and P_j=3^j/2^A_j.
  Every other odd predecessor of x_(j+1) is
  z_(j,r)=4^r*x_j+(4^r-1)/3 with integer r!=0 and a_j+2*r>=1.
  If an ordinary positive odd source reaches z_(j,r) with multiplier G,
  its complete price ratio at x_(j+1) is G/(4^r*P_j), so it pays exactly
  when G>4^r*P_j. Together with direct ancestors and original forward
  states, these alternatives exhaust ordinary mergers. Any finite paid
  merger with original price P>=1 has an actual positive odd competitor
  with the same endpoint and relative gain in (1,3/2]. For an actual
  odd-state prefix W(z)=(3^k*z+B)/2^L from n to x and positive odd y,
  copying W onto y is integral exactly when 3^k divides x-y; when integral
  it is literal and positive and preserves relative merger gains. If y<x
  and y!=x, such a copied positive source requires n>2^L.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:12:52Z
updated: 2026-10-29T01:22:40Z
---

# Full-price first meetings and gain normalization

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4735_full_price_first_meetings/_proof|_proof]]: Every ordinary first merger factors through an explicit sibling with the complete original price; a paid merger at price at least one admits gain in (1,3/2].

***

**Standing.** Author-recorded proof and exact finite evidence, tier 0.
No independent verification or exclusion of an infinite positive source is
asserted.

Let x_0=n,x_1,... be distinct positive odd states under the odd 3x+1
map, a_j=v2(3*x_j+1), A_j=sum_(i<j)a_i and P_j=3^j/2^A_j.
Every other odd predecessor of x_(j+1) is
z_(j,r)=4^r*x_j+(4^r-1)/3 with integer r!=0 and a_j+2*r>=1.
If an ordinary positive odd source reaches z_(j,r) with multiplier G,
its complete price ratio at x_(j+1) is G/(4^r*P_j), so it pays exactly
when G>4^r*P_j. Together with direct ancestors and original forward
states, these alternatives exhaust ordinary mergers. Any finite paid
merger with original price P>=1 has an actual positive odd competitor
with the same endpoint and relative gain in (1,3/2]. For an actual
odd-state prefix W(z)=(3^k*z+B)/2^L from n to x and positive odd y,
copying W onto y is integral exactly when 3^k divides x-y; when integral
it is literal and positive and preserves relative merger gains. If y<x
and y!=x, such a copied positive source requires n>2^L.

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
