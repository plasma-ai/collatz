---
name: theory/g0_cycles/L2160_bounded_weight_gap_rounding
desc: >-
  L2160: large nonnegative gap coordinates satisfy every fractional row cut
  whose cumulative coefficients have bounded steps, subject to a small-modulus
  compatibility condition. A primitive 306-state rational fixture defeats
  every signed transport-row combination of weight at most eleven.
tags: []
sources: []
id: L2160
statement: >-
  Let B>=1 be an integer, x in Q^n have all coordinates at least B, and
  D be a common positive denominator of x, coprime to every integer from
  2 through B. If a in Z^n and b in Z satisfy a.x=b, and, with a_n=0,
  |a_j-a_(j+1)|<=B for 0<=j<n, then for every integer d>=2,
  sum_j (a_j mod d)x_j >= b mod d, with residues in {0,...,d-1}.
  For the primitive rational 3x+1 cycle with exponents
  e_t=floor((t+1)485/306)-floor(t485/306), 0<=t<306, sort its values
  y_0<...<y_305 and use x_0=(y_0-1)/2 and
  x_j=(y_j-y_(j-1))/2-1 for j>=1. Every fractional row cut obtained
  from any integer combination of the exact ordered transport rows with
  each multiplier of absolute value at most 11 is satisfied by this
  nonintegral positive rational cycle, for every integer rounding modulus d>=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:17:24Z
---

# theory/g0_cycles/L2160_bounded_weight_gap_rounding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2160_bounded_weight_gap_rounding/_proof|_proof]]: Proves the coefficient-step saturation lemma for every division modulus and applies it to exact ordered transport rows of the 306-state fixture.

***

The [proof](_proof.md) gives a coefficient-step argument, followed by the
exact fixture specialization. Residues of negative integers are nonnegative
residues. The terminal coefficient $a_n=0$ is part of the hypothesis.

**Meaning.** The fractional cut is valid for nonnegative integer coordinates
because its left side is a nonnegative integer congruent to its right side
modulo $d$. The conclusion shows that this particular rational point satisfies
an infinite family of those necessary inequalities. It includes all consecutive
rank-interval sums, all subset sums, and their signed combinations whose
resulting row multipliers obey the stated bound. Increasing the rounding
denominator alone does not remove this point.

**Limits.** This is a bound on the multipliers of original equalities. It is
not a bound on all cutting planes, cuts using additional inequalities,
successive closure rounds, or unbounded multipliers. No integer countercycle
is constructed, and L526 remains open. The
[[research/g0_cycles/ordered_gap_transport/_index|ordered-gap comparison]]
explains the failed supplier and the independently tested matching instrument.

**Standing and reproduction.** Author-recorded proof and exact finite fixture,
tier 0. No independent review or formal proof is claimed. The shared
[[research/g0_cycles/ordered_gap_transport/evidence/_index|evidence]]
reconstructs all coordinates, checks the lemma's hypotheses and exercises
sample cuts. Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/ordered_gap_transport/evidence/main.py
```

## Roadmap

The stated obstruction is complete at author standing. A useful stronger
cut construction must leave the stated class and explain how it selects
its inequalities uniformly, without first solving the fixed cycle.
