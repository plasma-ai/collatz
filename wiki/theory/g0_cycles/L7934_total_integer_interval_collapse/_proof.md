---
name: theory/g0_cycles/L7934_total_integer_interval_collapse/_proof
desc: "All-width reduction and order preservation force a literal periodic row."
tags: []
sources: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# theory/g0_cycles/L7934_total_integer_interval_collapse/_proof

***

Put low(n)=2^nu_2(n). All intervals below are positive and finite.

## Width reduction


An interval of width at least three contains two odd integers separated
by two. Their numerators 3n+1 differ by six, so their simultaneous
integrality forces alpha=1. Their images are separated by three, so the
next interval again has width at least three. This propagates around the
cycle and would force every alpha_i=1, contrary to a>t. Thus all widths
are at most two.

A width-two interval beginning at an odd n also forces alpha=1, by the
same two-odd-endpoint argument, and its images span width three. It
cannot occur cyclically. If its lower endpoint is n=4k+2, its odd middle
point again forces alpha=1; the images of its lower and upper endpoints
are

    6k+4,    6k+6+2 low(k+1),

separated by at least four. It too cannot occur cyclically. Therefore
every width-two interval starts at n=4k. Its last two numerator values
differ by four, so alpha is at most two. Its three images are

    2^(2-alpha) * (3k+low(k), 3k+1, 3k+2).

If low(k)>=4, the image span is at least three, impossible. If low(k)=2
and alpha=1, the image span is two and its lower endpoint is 6k+2,
which is 2 mod 4; that next width-two interval was just excluded.
If low(k)=2 and alpha=2, the image is the adjacent pair with lower
endpoint 3k+1=3 mod 4. It cannot be included in an allowable width-two
interval: the possible lower endpoints are 2 or 3 mod 4. As an exact
width-one interval it forces its next exponent to be one, and its next
image span is at least three. A singleton cannot contain this pair.
Thus this case is also impossible. The only surviving case has k odd;
its three images are nondecreasing.

## Adjacent intervals cannot reverse

For width one, the ordered numerator difference is

    3+low(n+1)-low(n).

When n is odd it is positive. When n is even and v=nu_2(n), it is
4-2^v. The cases v=1,2 are increasing or merging. If v>=4, the odd
upper endpoint has numerator valuation two, so alpha<=2, and the
negative image difference has magnitude at least three, impossible.

The remaining possible reversal has n=16h+8 and v=3. At alpha=1 its
image span is two, with lower endpoint 24h+14=2 mod 4, an excluded
width-two interval. At alpha=2 its image span is one, with lower
endpoint 12h+7=3 mod 4. The preceding paragraph's argument excludes
every permitted next interval containing this pair. Higher exponents
are impossible at the odd upper endpoint.

Consequently every cyclic edge is nondecreasing. A singleton edge is
trivially nondecreasing. The composite is a nondecreasing self-map of
the finite ordered interval I_0. Iterating its least element produces
a nondecreasing bounded sequence and hence a fixed point. Following
that point gives the periodic row.

## Literal target and full conductor

For the fixed row let b=min_i nu_2(R_i), divide all R_i by 2^b, and put
q_i=nu_2(R_i), y_i=R_i/2^q_i after this normalization. Homogeneity of
low preserves the edge equations. They become

    2^v_i y_(i+1) = 3y_i+1,
    v_i=alpha_i+q_(i+1)-q_i.

Because both odd cores are positive odd integers, v_i is the positive
exact valuation of 3y_i+1. The heights close, so sum v_i=a. Unrolling
gives full D R_0=N(q), not merely a residue modulo a divisor of D.
The exact periodic equations give ordinary adjacency and all binary carries. If a<2t, the target avoids 1: visiting 1 would force every odd value
to be 1 and every physical exponent to be 2. Its primitive odd period p
divides t, and its primitive shortcut period is ap/t, both strictly below
(2t,2a).

The height-at-most-two conclusion of the original all-adjacent theorem
must not be imported when singleton intervals occur: a singleton may
have a large valuation. The complete bound q_i<=a-t still follows from
the positive physical exponents and canonical normalization.


Here N(q)=sum_(j=0)^(t-1) 3^(t-1-j) 2^(A_j+q_j),
A_j=sum_(i<j)alpha_i and D=2^a-3^t. Positivity of the cyclic row
forces D>0. The bound on canonical heights follows from
q_i-q_next<=alpha_i-1, summed from a maximum to a zero height.
