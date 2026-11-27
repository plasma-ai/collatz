---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/burst_centers
desc: "Shared-bank fixed-point centers, their full price lower bounds, and a complete finite interval test for adaptive middle centers."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/burst_centers

***

Use the full-content price of
[[theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803]], with
one original raw source and all centers chosen jointly. The algebraic
price bounds below are author-recorded. They concern explicit center
rules and specified finite endpoint choices, not all possible suppliers.

## Compatible centers for alternating gaps

Consider the exact fixed points of alternating
shallow bursts. For w=(01)^b0,

    G=2b+1, o=b, A=4^(b+1)-3^(b+1).

The complete edge has an exact homogeneous centered form:

    2^K(m_next-2^(1-d_next))
      =3^(d+b)(m-3^(1-d)).                          (BC)

Thus the incoming and outgoing centers at a bank of depth d are

    q_in=-3^(1-d), q_out=-2^(1-d).

They are different at every d>=2. The point of the test is to pay this
joining incompatibility, not choose the best center independently on each
edge. Both centers preserve positivity of every positive integer bank.

For example take q0=q_in(d0) and q_i=q_out(d_i) thereafter. The first
residual is zero. At every later link its raw centered residual is

    3^(b_i+1) [3^(d_i-1)-2^(d_i-1)] / 2^(d_i-1).

Clearing the common denominator introduces only powers of 2 and 3, so
the outside part of that residual is exactly
delta_i=3^(d_i-1)-2^(d_i-1). The full outside gcd divides the fixed source
numerator 3^(d0-1)M-1. There is one gcd, not a product of local credits.
After zero residual deletion all nonterminal terms are positive, so no
proper vanishing subsum occurs.

If d_i->infinity and d_j=o(sum_(i=1..j) d_i), the complete price of this
construction satisfies

    log2 W_star >= (1+a)sum_(i=1..j) d_i-o(sum d_i),
    N_j < (5/2)sum_(i=1..j) d_i,
    liminf log2 W_star/N_j >= (2/5)(1+a)>1.         (BC-price)

Here a=log2 3. Center heights contribute sum(d_i-1), nonzero residuals
contribute a sum_(i=1..j-1)(d_i-1)+O(j), and the fixed-source full content
costs at most O_M(j). The terminal-depth condition pays the omitted last
residual. The strict inequality uses 3^2>2^3. This is a proved failure of
this explicit center rule on the stated regime, not of all rational centers.

Choosing q_in at every bank is worse in leading order: every residual has
outside part delta_(i+1), and the center heights are 3^(d_i-1), giving
2a sum d_i-O_M(j), with no omitted terminal residual. Neither construction
supplies a fixed-dimensional cheap chain.

**Repair by interpolation.** Try

    q_i=-lambda_i/2^(d_i-1)-(1-lambda_i)/3^(d_i-1),
    0<lambda_i<1.

For any fixed rational lambda strictly between zero and one, reduction
removes only bounded powers of 2 and 3. Hence
log2 H(q_i)=(1+a)(d_i-1)+O_lambda(1). More generally, if
log2 H(lambda_i)=o(d_i), the same lower bound has error o(d_i): in the
numerator u*3^r+(v-u)*2^r, cancellation at 2 and 3 is controlled by the
heights of u and v-u. The exact bound from L11803 W_star>=prod_(i>=1)H(q_i)
then already exceeds the clock by the coefficient in (BC-price), when
all tail centers use these interior mixtures (or when an exceptional
terminal center has negligible depth). This repair therefore also fails
in that stated regime. Arbitrary height-adaptive mixtures are NOT excluded.

A finite adaptive family is tested as follows. Fix the source
center q0=q_in, terminal center q2=q_out, and vary the shared middle center
over every -1/s with integer 2^r<=s<=3^r, r=d1-1. Each candidate pays the
whole source, all three reduced center heights, both actual residuals and
the single full gcd. No local reset is used.

| control | candidates | best middle center | log2 W_star | zero-center log2 W_star |
|---|---:|---|---:|---:|
| regular ramp, depths 8,9,10 | 6306 | -1/257 | 959.2053 | 929.0976 |
| shallow burst, depths 4,6,10 | 212 | -1/35 | 141.9524 | 124.9825 |

The endpoint q_out choices cost 964.1999 and 145.8438 respectively, so
the adaptive shared center improves them. Their half-interpolations cost
990.5019 and 162.4897. All these numbers are diagnostics of exact rational
prices; both displayed best full outside gcds are one. The search is
complete for this unit-fraction family, not for arbitrary centers.

There is nevertheless a COMPLETE finite comparison against zero centers
for these fixed source/end choices. For any rational middle q in the
closed interval [q_out(d1),q_in(d1)], H(q)>=2^r. The full outside gcd h
divides

    h_bound=out(gcd(3^(d0-1)M-1, 2^(d2-1)m2-1)).

Every live residual's outside part is at least h, so

    W_star >= (M+1)3^(d0-1) 2^(r+d2-1)/h_bound.

On both retained controls h_bound=1. The lower prices have log2 values
951.5776 and 138.1227, already greater than the respective zero-center
prices. Thus allowing all rational middle centers in this interval cannot
repair these fixed endpoint choices. This excludes a complete finite
family without an arbitrary denominator cap. It does not constrain a
construction which also changes the source/end centers or uses different
cuts on an unchanged infinite history.

The complete finite interval bounds are replayed by
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/_index|the exact evidence]]. The shared middle center
and both endpoint heights are paid in every comparison. A cofinal
construction may change the endpoints and cuts as well; no theorem here
excludes that unresolved possibility.
