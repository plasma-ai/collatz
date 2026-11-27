---
name: theory/g1_tower/L3610_ideal_ranked_birth_storage
desc: Even lossless separate storage of every birth in a diffuse positional H1 word has finite value at any positive endpoint price.
tags: []
sources: []
id: L3610
statement: |
  Consider the formal odd-run word with d_i=16+i, i>=0, and one
  even letter between consecutive runs. It is positional H1:
  every run anchor is present dominated and the depths of all pd
  positions tend to infinity. Relative to the first exit, the i-th
  later birth has cumulative odd phase a_i=(i-1)*(i+32)/2, i>=1.
  Give that birth a lossless separate interval of length d_i, and
  allow all of the first j intervals to be stored with one endpoint
  price p*a_j. For every nonnegative nonincreasing sequence
  of finite weights w_r tending to zero, every fixed s>=0 and p>0,
  Q_j=sum_(r=1..j)w_r*(d_(j+1-r)-s)_+ satisfies
  Q_j-p*a_j tending to minus infinity. Thus the ideal priced
  resource over all j, including the empty collection, is finite.
  For w_r=2^(1-r), s=12, p=1/100 its exact maximum is
  4409/25-6/2^185, attained at j=185.
  This is a formal-word storage statement, not an integer H1 orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:26:52Z
updated: 2026-10-27T01:46:26Z
---

# theory/g1_tower/L3610_ideal_ranked_birth_storage

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3610_ideal_ranked_birth_storage/_proof|_proof]]: Decreasing pd scores certify the formal word, while vanishing rank averages give subquadratic reward against a quadratic phase price.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary formal-word calculation. It does not produce an infinite
positive integer orbit, or refute an arithmetic estimate restricted to one.

**Role.** This tests the proposed
[[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|birth-to-capacity
assignment]] even after every erasure and repeated-prefix price has been
removed. Vanishing global weights can themselves make the reward too
small to pay the single endpoint price. Merely preserving each birth
separately does not guarantee a growing original-source lower bound.
The [[theory/g1_tower/_index|G1 area]] supplies the target context.

The [[theory/g1_tower/L3609_common_cut_packing_reset/evidence/_index|shared
finite evidence]] checks the exact formula and pd scores. The theorem
for arbitrary vanishing weights follows from its written limit argument,
not from the checked finite cases.

## Roadmap

The obstruction is closed for the displayed ideal storage model. It
does not cover an arithmetic assignment combining several generations
into longer intervals, creating additional independent capacity, using
a different price, or excluding this diffuse regime on actual integer
H1 orbits. Each such repair needs a separate inequality and its own
first test; none is provided by lossless separate transport alone.
