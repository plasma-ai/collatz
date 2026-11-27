---
name: theory/g1_tower/L3717_ordered_character_corrections/switching_ladder
title: A switching cutoff and comparison of arithmetic ladders
desc: Switch recurrence gives a distinct-prefix consumer with cutoff H+(3A+2)2^r+1, and its ladder differs from the original exponent ladder by at most one level.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# A switching cutoff and comparison of arithmetic ladders

This author-derived supporting result sharpens the switching cutoff
in the [arithmetic consumer](arithmetic_consumer.md). It has no
independent verification. The qualitative consumer in
[[theory/g1_tower/L3712_shared_character_consumers/_index|L3712]]
and the statement of
[[theory/g1_tower/L3717_ordered_character_corrections/_index|L3717]]
do not need alteration. The assertion here is a lower bound, not the
missing upper supplier in the mixed-block sketch.

Let a>=3 be odd, c in {-1,1}, and x_t the orbit of one ordinary
positive integer n. Mark odd states by z_t=(a-2)x_t+c and even
states by z_t=(a-2)x_t. Assume these marks are positive; the excluded
zero-mark signed fixed state is already bounded. Put

    Phi_N=sum_(t<N) s^t chi(z_t),
    A=ceil(log2 a), H=ceil(log2(n+1)),
    B_chi(r)=H+(3A+2)2^r+1.

If the leading character Hankel minor Delta_r is nonzero and
Delta_(r+1),...,Delta_L vanish with L>=B_chi(r), the known actual
window contains a repeated state. These are Laurent-polynomial
determinants, not sampled numerical determinants.

## Extract the switch sequence

Every z_t is even. Its valuation rho_t=v2(z_t) is the remaining
length of its homogeneous parity block. Within an odd block the
mark multiplies by a/2; within an even block it multiplies by 1/2.
At rho_t=1 the next state changes parity. Consequently

    e_t=1_(rho_t=1)=(x_t mod 2) XOR (x_(t+1) mod 2).

Column elimination at the last nonzero leading minor, as in the
arithmetic consumer, gives a finite rational recurrence

    Q(s,chi)Phi(s,chi)=P(s,chi)+O(s^(L+r)),
    deg_s Q<=r, deg_s P<r, Q nonzero.

Clear Laurent monomial denominators. Before specializing an
odd-prime character to one, remove its maximal common factor
chi(p)-1 from the coefficients of Q. The finite product identity
shows that the same factor divides P. This keeps the specialized
Q nonzero. Only finitely many parameters occur, so successively
set all odd-prime characters to one.

Write chi(2)=u. Remove the common power of u from Q and P so
Q(s,0) is nonzero. Since every graph coefficient is divisible by u,
the resulting P remains divisible by u. Divide the graph and P
by u, then set u=0. This gives a recurrence of order at most r for
e_t, at least through r<=t<L. Any initial power of s in Q(s,0)
can be removed; its degree and available length both decrease, and
the stated range is retained. This is an algebraic specialization
of a finite identity, not a comparison of norms on a null slice.

## A periodic window of the actual integer

Two of the binary r-tuples starting at 0,...,2^r coincide. The
recurrence propagates their equality. Thus e has period
1<=p<=2^r on [i,L), with i<2^r. Its accumulated parity switch
either preserves or reverses the initial parity over a period.
The actual parity word therefore has a period p' equal to p or
2p, and p'<=2^(r+1).

Write ell=L-i. For this periodic parity word, with o odd steps
per period and affine toll C, ordinary-source compatibility implies

    2^ell divides D=(2^p'-a^o)x_i-C.

If D=0 the p'-step affine map fixes x_i, giving the repeat. If
D is nonzero, |C|<=a^p' and x_i+1<=(a/2)^i(n+1) imply

    L-i <= log2|D| <= H+(A-1)i+(A+1)p',
    L <= H+A i+(A+1)p' < B_chi(r),

a contradiction. The repeat time i+p' is less than 3 times 2^r,
hence lies inside the cutoff. The divisibility and fixed source
height H use one ordinary integer. A different realizer at each
length is not admissible here.

## The distinct-prefix ladder

Set V_1=1, V_(j+1)=B_chi(2V_j), and

    J_chi(N)=max({j>=1: 2V_j-2<N} union {0}).

If the states in the prefix are distinct, the cutoff supplies
separated nonzero leading minors exactly as in the arithmetic
consumer. Its dimension-free filtered-Hankel estimate and
integer-Laurent logarithmic separation give

    E_N >= (1/2)sqrt(J_chi(N))

for every admissible multiplier with integral log|h_0|>=0. Both
norms and every product coefficient remain in E_N.

For comparison define U_1=1 and
U_(j+1)=H+(2A+1)2^(2U_j)+1, and its count J(N) by the same
cut rule. Induction gives

    U_j<=V_j<U_(j+1),
    J(N)-1<=J_chi(N)<=J(N).

For the strict upper inequality, V_j<=U_(j+1)-1 and
(3A+2)/4<2A+1 give the induction step; the base is immediate.
The identical comparison holds for the existing switching ladder
using B_sw(r)=H+(4A+2)2^r+1, since (4A+2)/4<2A+1.
Thus either switching ladder gives the same cofinal contradiction
to E_N=o(sqrt(J(N))). The exact finite bound with J in place of
J_chi is not asserted by this argument.

The time outer approximation also gives
M(Phi_N)>=(1/2)log J_chi(N)-log 2 when J_chi(N)>0.
The [residual moment evidence](../L3724_residual_block_moments/evidence/_index.md)
checks the switch identity on 23,552 positive-mark transitions.
Those finite checks do not audit every possible Hankel recurrence.
