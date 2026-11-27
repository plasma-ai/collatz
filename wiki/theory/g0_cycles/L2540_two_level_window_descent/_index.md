---
name: theory/g0_cycles/L2540_two_level_window_descent
desc: "Two-level exponent windows give positive literal averaging and strict height descent, with a full-conductor denominator test automatic for gap two."
tags: []
sources: []
id: L2540
statement: |
  Let a be a primitive positive 3x+1 exponent word of length K,
  sum A and D=2^A-3^K>0, with actual rational phases x_i. Suppose
  for some 1<=h<K the cyclic h-window sums E_i=sum_(j=0)^(h-1) a_(i+j)
  take exactly the values u and u+d, where d>=2. For any integer 1<=z<d let
  epsilon_i indicate the upper window level, r_i=z epsilon_i,
  c_0=(2^d-2^z)/(2^d-1), and
  c_h=(2^z-1)/(2^u(2^d-1)). Then
  y_i=(c_0 x_i+c_h 2^E_i x_(i+h))/2^r_i is the positive literal
  cycle with exponents b_i=a_i+r_(i+1)-r_i>=1. Every y_i is
  strictly between min x and max x. If the least common multiple
  of the reduced coefficient denominators is coprime to D, the
  target conductor divides the source conductor. In particular
  this condition always holds when d=2. Thus a globally least
  nontrivial ordinary positive source, in rank (primitive odd
  period, maximum), has no such proper two-level window of gap two.
  No assertion that every source has such a window is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# theory/g0_cycles/L2540_two_level_window_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2540_two_level_window_descent/_proof|_proof]]: A positive two-shift polynomial produces a power-of-two forcing vector; window differences prove positive target exponents and denominator intersection proves ordinary inheritance.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) derives every literal edge, full closure,
strict height and the denominator intersection. The result is a
structural-class exclusion for a least ordinary source, not L526
or a separately certified weaker keystone.

The arithmetic condition uses the reduced coefficient denominators,
not an unreduced displayed denominator. The multiplier-five word
133 violates it and acquires conductor three. The word 115 admits
a reduced-denominator mixture giving an ordinary descent to 133.
The odd-gcd word $(1^9,4,4,4)$ acquires a conductor factor seven
under its gap-three mixture. These boundaries are retained.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/evidence/main.py --only windows`.
The [[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|finite evidence]]
checks 188 constructions on 202 declared small primitive sources
and the arithmetic boundary examples. The general conclusion rests
on the displayed proof, not extrapolation from that census.

## Roadmap

The conditional descent is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/filters|polynomial-filter analysis]]
proves an obstruction to extending positive mixtures to every
primitive source with adjacent exponent levels and retains the
signed repair. A uniform ordinary selector remains open.
