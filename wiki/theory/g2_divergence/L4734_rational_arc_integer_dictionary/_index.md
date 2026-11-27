---
name: theory/g2_divergence/L4734_rational_arc_integer_dictionary
title: Rational arc confinement and its integer dictionary
desc: A symmetric rational-power arc is exactly a positive integer two-branch recurrence; the GE and two additional alphabets select explicit cosets.
tags: []
sources: []
id: L4734
statement: >-
  Let p>q>=2 be coprime integers, R=p-q and r=p/q. Positive real eta
  with distance(eta*r^j,Z)<=1/p for every j>=0 correspond bijectively to
  positive integer sequences y_j and digits epsilon_j in {0,1} satisfying
  q*y_(j+1)=p*y_j+R*epsilon_j. The correspondence is
  M_j=nearest_integer(eta*r^j), epsilon_j=1 if eta*r^j<M_j and 0 otherwise,
  y_j=q*M_j-epsilon_j; all errors are nonzero and strictly smaller than 1/p.
  The residue of y_j modulo R is constant. Existence of a positive ordinary
  3x+1 source eventually tiled by GE={1110110,1101110}, E1={110,101}, or
  E2={11110111000,11110110100} is respectively equivalent to existence in
  this arc with (p,q,y mod R)=(243,128,106 mod 115), (9,8,0 mod 1), or
  (2187,2048,0 mod 139).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:12:52Z
updated: 2026-10-29T01:22:40Z
---

# Rational arc confinement and its integer dictionary

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4734_rational_arc_integer_dictionary/_proof|_proof]]: A symmetric rational-power arc is exactly a positive integer two-branch recurrence; the GE and two additional alphabets select explicit cosets.

***

**Standing.** Author-recorded proof and exact finite evidence, tier 0.
No independent verification or exclusion of an infinite positive source is
asserted.

Let p>q>=2 be coprime integers, R=p-q and r=p/q. Positive real eta
with distance(eta*r^j,Z)<=1/p for every j>=0 correspond bijectively to
positive integer sequences y_j and digits epsilon_j in {0,1} satisfying
q*y_(j+1)=p*y_j+R*epsilon_j. The correspondence is
M_j=nearest_integer(eta*r^j), epsilon_j=1 if eta*r^j<M_j and 0 otherwise,
y_j=q*M_j-epsilon_j; all errors are nonzero and strictly smaller than 1/p.
The residue of y_j modulo R is constant. Existence of a positive ordinary
3x+1 source eventually tiled by GE={1110110,1101110}, E1={110,101}, or
E2={11110111000,11110110100} is respectively equivalent to existence in
this arc with (p,q,y mod R)=(243,128,106 mod 115), (9,8,0 mod 1), or
(2187,2048,0 mod 139).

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
