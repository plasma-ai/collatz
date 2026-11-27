---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/alternatives
desc: "Exact failures of closed convex transport and common scalar rounding, with their successful controls and clock repair."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/alternatives

***

These are tested alternatives within the
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|ordinary-source descent sketch]].
Each finite obstruction limits its stated construction. None prohibits
larger support, different coefficient laws, changed counts or a
source-conditioned full-determinant supplier.

## Closed positive synchronous transport

Let source e and candidate target v have the same counts(K,A), with prefix
sums s_i and t_i. Extend s_(i+K)=s_i+A. Define

    H_ij=2^(s_(i+j)-s_j-s_i),       q_i=2^(t_i-s_i).

Seek a nonnegative rational vector w with Hw=q. The i=0 row imposes
sum w_j=1. Put c_ij=w_j H_ij/q_i and
y_i=sum_j c_ij x_(i+j). Then every row has sum_j c_ij=1 and

    c_(i+1,j)=2^(e_(i+j)-v_i)c_ij.

Multiplying actual source rows by these coefficients gives
2^v_i y_(i+1)=m y_i+b, including the seam. If at least two weights
are positive and the source is primitive, the two corresponding phases
are distinct in every row, so min(source)<y_i<max(source). On a
nontrivial positive ordinary unit source, positivity and nontriviality
follow. If Q_w clears the weights, target denominators divide both the
odd target determinant D and Q_w times a power of two. Thus
gcd(Q_w,D)=1 suffices for ordinary transfer, retaining prime powers.

This is a restricted closed positive strand construction, not a general
obstruction theorem. Its exact first test uses the50 retained cancelling
words: all35 repeated(5,8) words plus15 rotations of111112121251113.
For the original retained source, every H has full rank and every unique
weight solution has a negative entry. For its first band, only five of
these targets have smaller maximum; all five likewise require a negative
weight. The test uses the explicit set, without a new whole-slice census.

The construction does have ordinary successes. For multiplier5, source115
to target133 has weights(4/5,1/5,0); denominator5 is coprime to D=3.
For offset281, source5123 to target2423 has four positive weights
(2,76,11,24)/113, with ordinary target maximum125. These controls
validate the consumer without establishing source coverage. Signed
weights remove convexity, so they need a different maximum argument;
the closed-clock repair supplies explicit returned targets instead.

## Common scalar rounding

Write the actual source phases n_i/q in lowest terms. For real u in[1,2]
and integer c, set N_i=floor(u n_i)+cq. If

    (LN)_i=bq*2^h_i,    h_i>=0,
    v_i=e_i+h_(i+1)-h_i>=1,

then y_i=N_i/(q*2^h_i) has every target row and seam. Its rational word
denominator is odd, so all dyadic denominators cancel. Positivity,
nontriviality and original maximum are checked separately. For an
ordinary unit source this would give integer Z=N-x and full admission.

At multiplier5 source(13,33,83), u=107/83,c=1 gives
N=(17,43,108),h=(0,0,2), the ordinary target(17,43,27). The alternative
u=21/16,c=0 also works. All breakpoints and c=-4..4 are checked on
the seven controls; this offset range is a finite experiment only.

For the retained source, let p=186793. Since p|q, cancelling p requires
p|N_i, equivalently p|floor(u n_i), independently of every integer c.
For one phase this is the exact union of half-open intervals

    [kp/n_i,(kp+1)/n_i),

intersected with[1,2); endpoint2 is tested separately. The smallest
source numerator leaves77 intervals and the next eliminates all of
them. On the first actual-value band the corresponding counts are23
and0. Endpoint2 fails in both cases. Thus this entire scalar family
cannot cancel p on either retained input, even with arbitrary integer c.
The obstruction is exact interval arithmetic, not a sampled grid.

The repair lets the scale vary by phase and imposes complete clock
return. It succeeds on the original retained source, with all fifteen
rows and strict maximum descent, as
[[theory/g0_cycles/L10593_four_phase_closed_return/_index|L10593 records]].
The remaining full-D ordinary supplier is a different condition.

## Why the failures do not end the construction

Small signed seeds fail retained p-cancellation; larger original-phase
coefficients reconstruct a clock-selected target. Common rounding fails
even for all real scales in its window; varying scales closes a return.
Requiring integral intermediate clock states misses a real target;
allowing dyadics repairs it. Requiring final admission into each band's
conductor or maximum rejects useful final returns; comparison with the
original source repairs both restrictions. Generic sign crossing is
false; a complete height branch restores an exact full-D test, with
branch nonemptiness still open. All these repairs have explicit first
tests retained in the
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/_index|evidence packet]].

The next problem is to force an accepted branch from unit forcing and
ordinary source integrality. Larger seed sets or longer transients alone
do not address it. The tested branch construction remains live, with no
universal existence claim and no asserted need to leave this frame.
