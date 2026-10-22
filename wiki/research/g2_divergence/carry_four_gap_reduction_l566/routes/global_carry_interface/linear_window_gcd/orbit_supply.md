---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/orbit_supply
desc: |
  Actual fixed-seed transport and nonlocal future-minimum selection:
  exact identities preserve prefix carry and additive return gaps,
  but neither operation supplies a uniform lift or mechanical inventory.
tags: []
sources: []
created: 2026-10-21T05:17:07Z
updated: 2026-10-21T05:17:07Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/orbit_supply

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/_index|gcd
consumer]] excludes growing eligible mechanical events when both
their repetition counts and nonzero lifts have fixed bounds.
This page attacks the remaining supplier on one fixed positive
orbit. The two operations below use actual orbit points. Their
identities are author-recorded; their proposed event-supply
implications remain unproved. No finite positive orbit is offered
as a counterexample to Div/H2/NT.

## Transport the event back to the fixed seed

Let x_t=T^t(n), and let the actual length-t prefix have weight
O_t and carry c_t, so 2^t x_t=3^(O_t)n+c_t. Suppose at
time t there is an actual word w^r, with period length A,
weight K, carry c and conductor delta=2^A-3^K. Its lift y
satisfies the exact fixed-seed identity

\[
 \delta3^{O_t}n+\delta c_t-2^t c
       =2^{t+rA}y.                                 \tag{1}
\]

This operation preserves the true past instead of choosing a
predecessor. The proposed use was to make the fixed integer n
an arithmetic coefficient and infer bounded r from a small y.
The deciding term is c_t. It is a sum with an increasing number
of terms, not a fixed polynomial in a bounded number of S-units:
if o_i is the number of ones strictly before position i, then

\[
 c_t=\sum_{0\le i<t,\ b_i=1}2^i3^{O_t-o_i-1}.       \tag{2}
\]

It is not generally an S-unit either: the actual prefix 11
from n=3 has c_2=5. This finite example only rejects omission
of c_t from the algebraic hypothesis. It says nothing about
the existence of a divergent orbit. A theorem that c_t has
sufficiently small height or complexity on a suitable infinite
subfamily would be additional mathematical input.

An elementary size comparison also fails to bound r uniformly.
For a cyclic mechanical word, the carry estimate used in
[[theory/g2_divergence/L886_mechanical_power_renewal_height/_proof|L886]]
is c<=(3/2)A max(2^A,3^K). On the near-critical Farey
family, max(2^A,3^K)<4*3^K. Thus every nonzero lift gives

\[
 2^{rA}\le |\delta x_t-c|
       <3^K(4x_t+6A),
 \qquad (r-1)A<2+\log_2(4x_t+6A).                 \tag{3}
\]

For every positive shortcut orbit,

\[
 x_t+1\le(3/2)^t(n+1),
\]

because each branch has that one-step upper bound in x+1.
Using it in (3) gives

\[
 (r-1)A<2+t\log_2(3/2)+\log_2(4(n+1)+6A).         \tag{4}
\]

Even for this fixed n, (4) allows unbounded r as the actual
event time t grows relative to A. Div, H2_V and NT provide
no upper bound on that ratio in this argument. In particular,
one cannot replace the right side by an orbit-dependent
constant just because the initial seed is fixed.

**Post-mortem.** Fixed-seed transport is exact, but its arithmetic
complexity has not become fixed: the past is carried by (2),
and its time scale remains in (4). Dropping the carry or
applying a fixed-polynomial S-unit theorem to it would be a
false use of the theorem. The attempted repetition-bound proof
stops there. Retry this angle only with an actual bound on
the prefix carry, its complexity, or the event time/period
ratio. Repeating the size comparison cannot provide one.

## Select successive minima of the actual future

Div alone permits a genuinely nonlocal operation. Let t_0 be
the time of the minimum of the whole future orbit. Recursively
let t_(i+1)>t_i be the time of the minimum over times greater
than t_i, and write a_i=x_(t_i). Every minimum is attained
because x_t tends to infinity. A divergent deterministic orbit
has no repeated value, since a repeat would give a cycle, so
the times and values are unique. They tend to infinity and
a_(i+1)>a_i. Each a_i is odd: an even value would be followed
by a smaller positive value. Since the next minimum is no
larger than the immediate next iterate,

\[
 a_i<a_{i+1}\le(3a_i+1)/2.                          \tag{5}
\]

The actual block between these minima has some length L_i,
weight J_i and carry b_i. It satisfies

\[
 2^{L_i}a_{i+1}=3^{J_i}a_i+b_i,\qquad
 { (2^{L_i}-3^{J_i})a_i-b_i\over2^{L_i}}
       =a_i-a_{i+1}.                               \tag{6}
\]

The operation therefore supplies actual blocks and bounded
value ratios. Its one-copy lifts are the additive gaps of
the selected minima. Inequality (5) bounds them only by
(a_i+1)/2, which diverges. It gives no constant C. Actual
future minima also satisfy a_i=3 modulo 4: otherwise the
next odd value is at most (3a_i+1)/4<a_i. Even with this
extra necessary condition, the purely scalar sequence
a_i=4i^2+3, i>=5,
obeys (5), has finite reciprocal sum, and has gaps 8i+4
tending to infinity. This is a check of the scalar inference
only, not a claimed Collatz trajectory or a counterexample
to the global forcing joint.

Moreover (6) has no mechanical-word or unimodular-parent
conclusion. Bounded total change of a positive orbit segment
does not say that its internal parity word is balanced.
The global H2_V checkpoints form another cofinal set; their
intersection with these minima has not been proved. The
bounded-depth argument can move minima to nearby pd bases
using an all-odd-depth ceiling, but that ceiling is absent
in DEEP. Its bounded waiting time cannot be reused here.

**Post-mortem.** This selector preserves an actual infinite
orbit and obtains a controlled ratio. The consumer needs a
controlled additive lift and an exact word, so the proposed
bridge has two unpaid quantitative and coding steps, plus
checkpoint compatibility if that is invoked. Neither was
derived. A replacement needs new information about the
actual return gaps or parity carry, rather than a different
name for a future minimum. The selector remains available
as an operation, not a proved event supplier.

## The exact remaining obligation

On each fixed Div/H2_V/NT orbit in DEEP, either construct a
common cofinal growing family of eligible rotated mechanical
events with one lift bound and one repetition bound, or give
a different exclusion covering both unbounded repetition
and absence of such an inventory. An actual canonical parent
context can instead use L885, with its own occurrence proof.
The present operations establish neither alternative. The
new arithmetic result removes a consumer gap on bounded
repetitions; the hardest fixed-orbit supplier is still open.
