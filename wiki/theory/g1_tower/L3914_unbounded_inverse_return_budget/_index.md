---
name: theory/g1_tower/L3914_unbounded_inverse_return_budget
desc: A positive endpoint congruent to one modulo a large power of three needs a longer odd budget for any smaller ancestor.
tags: []
sources: []
id: L3914
statement: |
  For shortcut 3x+1, let Q>=1 and x be a positive integer with
  x=1 mod3^Q. No positive u<x reaches x through a finite literal
  parity word having at most Q odd letters, at any clock. Such
  endpoints with a smaller positive ancestor exist for every Q:
  put a=3^(Q-1), choose S>=Q with 3^S>2^(S+a), let m be the
  positive residue 3^(-S) modulo 2^a, and set
  u=2^S*m-1, x=(3^S*m-1)/2^a. Then 0<u<x and the word
  1^S0^a maps u to x. Consequently there is no universal odd-count
  bound for a first numerical inverse return below a positive endpoint
  that has a smaller ancestor.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# theory/g1_tower/L3914_unbounded_inverse_return_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3914_unbounded_inverse_return_budget/_proof|_proof]]: Whole inverse divisibility transfers to endpoint one, while explicit long odd runs supply the counterfamily.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete
and elementary but not independently reviewed or formally verified.

The endpoint changes with Q. This is not an infinite H1 construction,
and it does not rule out a bound using additional H1 hypotheses.
The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/first_returns|complete first-return formulation]] uses the result to keep
the inverse alphabet unbounded rather than infer completeness from a
fixed search budget. Its evidence checks the displayed family for
Q=1 through 6 and an independent 33-odd finite control at endpoint 61.

## Roadmap

The stated obstruction is closed at author standing. A bound or admission
theorem specialized to the actual H1 window resource remains open.
