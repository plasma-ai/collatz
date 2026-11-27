---
name: theory/g2_divergence/L4524_weighted_original_source_pullbacks
title: "Literal pullbacks that descend the weighted source height"
desc: "Two original arithmetic guards give larger ordinary sources with strictly smaller depth-weighted height and a literal join to the B companion."
tags: []
sources: []
id: L4524
statement: |
  Let T be the positive shortcut Collatz map, d(n)=v2(n+1),
  J(n)=2^d(n)((n+1)/2^d(n))^9, and
  B(x)=x+T(x)+T^2(x)-T^4(x)-T^5(x).
  If n>0, n=1439 mod2048 and n=115 mod243, then
  m=(272n-419)/243 is an integer larger than n,
  T^15(m)=B(T^6(n))=(4131n-1213)/2048 with literal word
  111111010100110, and J(m)<J(n)/64.
  If k>=0 is an integer, n=15775+2^14*3^30*k and
  m=2932735+17*2^65*k, then m>n,
  T^65(m)=B(T^9(n))=(37179n-677)/16384 with literal word
  11111111111111010010010001010000001110100110010101111010100110110,
  and J(m)<J(n)/16.
  For either row, if the indicated input tail T^6(n) or T^9(n)
  has an entire unit-gap return sequence of depths in {2,3},
  then the constructed m is divergent H2. Thus a minimum-J
  divergent H2 source cannot satisfy that row's joint hypotheses.
status: proved
tier: 0
depends_on: [L4500, L4523]
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T08:09:05Z
---

# Literal pullbacks that descend the weighted source height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/_proof|_proof]]: Exact word identities and odd-part inequalities give two uniform source-height descents on original arithmetic cylinders.

[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/_index|evidence/]]: Symbolic word identities, exact original guards, literal finite futures, depth-minimum calibration and cousin-map controls.

***

**Standing.** Author-recorded proof with exact executable checks, tier 0.
No independent review or whole-target proof is asserted.

**Dependency roles.**
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies the literal divergent bounded-depth B output on the entire specified tail]].
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523 supplies the well-founded minimum contradicted by smaller J]].
The arithmetic rows themselves need only their displayed congruences.

The first row accepts a larger ordinary source after four additional
inverse odd steps. The five-step version is already the ordinary descent
in [[theory/g2_divergence/L4501_original_prefix_phase_pullback/_index|L4501's initial-depth-five, next-depth-two row]].
The new order extends the usable original ternary guard from modulus
$729$ to modulus $243$; it does not remove that guard.

## How to verify

Read the [proof](_proof.md) and run the
[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/_index|exact coefficient, integrality, literal replay and control checks]]
from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/main.py
~~~

## Roadmap

Both guarded rows are complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted-source sketch]]
leaves original-source coverage and arbitrary-H2 continuation open.
