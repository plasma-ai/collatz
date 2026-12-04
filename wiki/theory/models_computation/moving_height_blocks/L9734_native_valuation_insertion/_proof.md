---
name: theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_proof
desc: |
  Positive integer height guards, the full native insertion proof, cumulative carry transport, and the finite minimal-word basis.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_proof

***

**Verification record.** Complete author-recorded proof of L9734. The only
consumed claim is L9733, at its stated tier. No formal or independent
verification is asserted.

## Preterminal height guard

Write h=floor(log2 x), A_i=sum_{k<=i} a_k and
d^i x+C_i=2^A_i n_i. If A_i<=h, then

\[
2^h<x+C_i/d^i<2^{h+1}.                                      \tag{1}
\]

For the lower bound, x-2^h is a positive odd integer. Its shortcut orbit
under the same signed map has the same parities as x through time A_i,
since their difference stays an even integer before that time. Its terminal
value (d^i(x-2^h)+C_i)/2^A_i is positive. For the upper bound, pair x
under sign c with 2^(h+1)-x under sign -c. Their shortcut parities match
through time A_i, and the companion terminal value
(d^i(2^(h+1)-x)-C_i)/2^A_i is positive. The maps preserve positive
integers. These are companion trajectories proving a guard, not replacement
blocks for the source orbit.

## Insertion and the changing clock

For d=3 or 5, 2 has order q_i=(d-1)d^(i-1) modulo d^i. To prove this,
its order modulo d is d-1 and v_d(2^(d-1)-1)=1. Expanding
(1+d u)^d shows that each additional prime power multiplies the order by d.
Thus d^i divides s-1, and x_m is an integer. Also

\[
x_m-x=\frac{(s-1)2^{A_i}n_i}{d^i}>0,
\qquad v_2(x_m-x)=A_i.
\]

The earlier valuations therefore agree. At position i,
d^i x_m+C_i=s(d^i x+C_i)=2^(A_i+Q)n_i, so its valuation increases
by exactly Q and its next odd endpoint is n_i. The remaining native word
is unchanged. In particular x_m is odd.

If i<t, then A_i<=h. The quotient x_m/s lies between x and
x+C_i/d^i, both strictly inside the dyadic interval in (1).
Consequently h(x_m)=h+Q. All clocks from position i onward increase by
Q, so the first crossing occurs at the same edge. If the word instead
stops at 1, that absorption is unchanged.

For i=t, earlier clocks are unchanged. L9733's signed allowance gives
|C_t|/(d^t x)<1/2. Thus h(x_m)-(h+Q) is in {-1,0,1}.
For negative c it is -1 or 0, and for positive c it is 0 or 1.
If the original block ends by crossing and A_t>=h+2, either positive
case still crosses. If A_t=h+1, the cap z<=d^t-2 implies
x+C_t/d^t=2^A_t z/d^t<2^(h+1), so h(x_m)=h+Q.
For negative c the crossing is automatic. As Q>=2, every unchanged
preterminal clock remains below the new height. If the terminal endpoint
is 1, absorption itself completes the block, regardless of whether its
clock crosses. This proves the theorem in every case.

At i=1,m=1 the identities are B(4x+1)=B(x),
B_3,-1(4x-1)=B_3,-1(x), and B_5,1(16x+3)=B_5,1(x).
The theorem does not turn the control cycles at their base sources into
descending orbits.

## Carry transport against the original source

Let T_j,A_j,F_j be the cumulative counts and carry at boundary j of x,
where C_i is still the chosen prefix carry of its first block. The common
boundary endpoint n_j gives

\[
T'_j=T_j,\quad A'_j=A_j+Q,\quad
F'_j=sF_j-(s-1)d^{T_j-i}C_i.
\]

This follows by substituting x_m into the exact affine identity.
In particular n_j/x_m<n_j/x. If some n_j<x with j<=16, the same boundary
lies below x_m. This proves a useful unbounded-family transfer without
assuming a fixed sixteenth endpoint below either source.

## Finite basis at fixed t,z

Fix residues 1<=r_i<=q_i and write a_i=r_i+q_i k_i with k_i>=0.
The insertion theorem makes the native-word set upward closed in N^t.
Every infinite sequence in N has an infinite nondecreasing subsequence:
either one value repeats infinitely or successive larger values can be
chosen. Apply this argument successively to the t coordinates. An infinite
antichain in N^t is impossible, so the distinct minimal vectors are finite.
Every vector dominates a minimal vector within its finite coordinate box.

The conclusion is for fixed t,z and residues. Neither t nor z has a
uniform bound in the descent problem; no finite all-height certificate
follows from this argument.
