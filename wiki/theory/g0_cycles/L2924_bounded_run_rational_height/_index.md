---
name: theory/g0_cycles/L2924_bounded_run_rational_height
desc: "Bounded physical runs and positive real run quotients still permit primitive rational cycles of exponential height and arbitrarily small total reset."
tags: []
sources: []
id: L2924
statement: |
  Put P=(1,2), U=P^3 (2), V=P^2 (2), and a=2187/2048.
  For every B>=33 and epsilon>0 there is C<infinity and infinitely
  many primitive positive rational unit-forcing 3x+1 cycles with
  odd-unit phases and exponent word U^r V^t, r,t>=1, such that
  K=7r+5t, A=11r+8t, B<m<C, 0<A log2-K log3<epsilon,
  and M/m>a^(K/17), where m and M are the minimum and maximum.
  Every maximal P-run has length two or three and is followed by
  exactly one extra exponent two. At its initial cut x_i, with
  run length r_i, the real quotient (x_i+5)/(6*8^r_i) exceeds one.
  At every descent state, writing v=3(x+1)/2, q=v2(v-1),
  s=v2((v-1)/2^q+1), the clocks satisfy q=1 and s in {1,2},
  and the terminal quotient ((v-1)/2^q+1)/2^s is at least one.
  The product of all raw reset ratios (v+2^q-1)/v equals 2^A/3^K.
  These cycles are nonordinary. All logarithms are natural.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:18:31Z
---

# theory/g0_cycles/L2924_bounded_run_rational_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2924_bounded_run_rational_height/_proof|_proof]]: Opposite affine block slopes produce an infinite bounded-run rational family, with exact clocks, primitive words and an elementary nonintegrality witness.

[[theory/g0_cycles/L2924_bounded_run_rational_height/evidence/_index|evidence/]]: Exact physical phases, bounded clocks, run quotients and height comparisons for the bounded-run rational family.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the infinite family and its nonintegrality without a logarithm measure.
The finite [evidence](evidence/_index.md) reconstructs every phase and
clock of three members; it does not replace the infinite argument.

A rational odd unit has odd numerator and odd denominator in lowest
terms. Exact prescribed valuations do not make such a source an
ordinary integer cycle. The result strengthens the bounded-clock
obstruction of L2923 by bounding both physical run lengths and imposing
all real lower bounds on the run quotients.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|bounded-run
attempt]] states the failed height implication and the surviving
order-sensitive integer problem. In contrast,
[[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_index|ordinary
divisibility excludes every grouped U^r V^t word]], independently of
the parameters chosen in this rational family.

## Roadmap

The rational family has no remaining obligation at author standing.
The theorem refutes neither an integer-conditioned height bound nor
L526. A complete ordinary-source context or height supplier is open.
