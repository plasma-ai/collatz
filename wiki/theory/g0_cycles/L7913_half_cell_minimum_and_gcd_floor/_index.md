---
name: theory/g0_cycles/L7913_half_cell_minimum_and_gcd_floor
desc: "Fixed half-word cells, a joint minimum bound and an explicitly conditional reduced-period floor."
tags: []
sources: []
id: L7913
statement: |
  For positive t-words v of total a with 3^t<2^a<4^t, put
  D=2^a-3^t and rho(v)=sum_j 3^(t-1-j)2^(sum_(i<j)v_i).
  The ordinary positive forcing-d target words, for positive odd d,
  are exactly those with D dividing d*rho(v); their set depends only
  on (t,a,gcd(d,D)). For literal unit forcing, both a (t,a) cycle
  and a (2t,2a) cycle have minimum at most
  B(t,a)=1/[3((2^a/3^t)^(1/t)-1)]. Both unit cells are empty for
  every admitted odd t<=401. Conditional on H(2^68) and the L46
  dead inequalities, any nontrivial positive unit cycle with K odd
  values and n shortcut steps obeys K/gcd(K,n)>=72057431991.
status: proved
tier: 0
depends_on: [L7900, L46]
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:54:03Z
---

# theory/g0_cycles/L7913_half_cell_minimum_and_gcd_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7913_half_cell_minimum_and_gcd_floor/_proof|_proof]]: Fixed half-word cells, a joint minimum bound and an explicitly conditional reduced-period floor.

***

The fixed set of target words does not prevent a source-dependent
construction or selection. In particular, empty target cells do not refute
a conditional supplier when their unit source cells are empty too.

**Dependency roles.**
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 supplies the canonical target parametrization and full ordinary-integrality criterion]].
[[theory/g0_cycles/L46_records_are_rungs/_index|L46 supplies the finite dead inequalities used in the conditional gcd floor]].
H(2^68), convergence of every positive integer below 2^68, remains an explicit
input here; it is not proved by the small finite descent check.

**Standing.** Author-recorded proof, tier 0;
no independent verification is claimed. See the [argument](_proof.md).

**How to verify.** Read the argument and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact executable evidence]].

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/complete_bounds|complete-bound formulation]] explains the
remaining ordinary unit target-existence obligation. This result does not
discharge it.
