---
name: theory/g0_cycles/L2804_half_mean_conductor
desc: "An exact half-mean denominator law prevents period descent on the retained 186793 rational source under integer-offset means."
tags: []
sources: []
id: L2804
statement: |
  Let X_i=N_i/b and X_j=N_j/b be phases of a positive unit-forcing
  rational 3x+1 odd cycle, with common reduced denominator b. If a proper
  source arc has k odd steps and exponent sum a, then for every integer r,
  s=(X_i+X_j)/2+r has reduced denominator b/gcd(b,2^a+3^k).
  If s is a positive 2-adic unit, its literal odd iterates preserve this
  denominator. Starting from word (1^12,2,3,7), of reduced denominator
  2428309=13*186793, any finite sequence of such pair means, integer
  offsets and arbitrary literal transients to positive cycles of no larger
  primitive period retains the factor 186793. Every admitted cycle has
  counts (15,24), so this operation cannot lower its primitive period.
  This statement concerns this rational source domain, not ordinary cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:23:33Z
---

# theory/g0_cycles/L2804_half_mean_conductor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2804_half_mean_conductor/_proof|_proof]]: Proof of the denominator identity, preserved conductor, short-period arithmetic certificate and repeated half-mean obstruction.

***

**Standing.** Author-recorded proof, tier 0. No independent or Lean warrant
is asserted. The arithmetic certificate and induction are in
[_proof.md](_proof.md).

This is a different operation from the dyadic differences of L2392. The
[[research/g0_cycles/nonaffine_words/literal_returns/weighted_means|weighted
repair]] removes 186793 with multiplier-power denominators and then clears
them by literal iteration. Thus the result does not prohibit every
non-affine operation or apply an obstruction to ordinary integer sources.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/literal_returns/evidence/_index|evidence
page]] states the exact finite checks and their logical scope.

## Roadmap

The displayed rational obstruction is complete at author standing. The linked
weighted construction has an open ordinary-source selection step.
