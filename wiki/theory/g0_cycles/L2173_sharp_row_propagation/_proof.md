---
name: theory/g0_cycles/L2173_sharp_row_propagation/_proof
desc: >-
  Complete author-recorded argument with its hypotheses and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2173_sharp_row_propagation/_proof

Let e_0,...,e_(K-1) be positive integers, E their sum and J their number
of distinct values, with 3/2<E/K<2. On Q^K use cyclic coordinate vectors
u_i, set F u_i=2^(e_i)u_(i+1), M=F-3I,
H=span{u_i-u_j:e_i=e_j}, and Z=MH.
Since F^K=2^E I and 2^E!=3^K, M=F-3I is invertible. It commutes with F.
Within each exponent class the coordinate differences have codimension
one, hence dim H=K-J and dim MH=K-J.

Let W be the F-invariant span of H. If W were proper, its complex
annihilator would be nonzero and invariant under F^T, so would contain
an eigenvector v with eigenvalue lambda. From

    2^(e_i) v_(i+1) = lambda v_i

and the single cyclic successor, all v_i are nonzero and
|lambda|=2^(E/K). Orthogonality to H means v_i=g(e_i) for a nonzero
function on the occurring exponent labels.

Make a directed graph of those labels, placing an edge a to b for each
consecutive occurrence e_i=a,e_(i+1)=b. A finite directed walk around
the word contains a simple directed cycle with distinct labels
a_1,...,a_l. Multiplying the eigenvector equations gives

    E/K = (a_1+...+a_l)/l.

No average of distinct positive integers lies strictly between 3/2
and 2: for l=1 it is an integer; for l=2 it is 3/2 or at least 2;
for l>=3 its minimum is (l+1)/2>=2. This contradiction proves W=Q^K.
Commutation and invertibility of M give the same conclusion for Z=MH.

Put V_t=Z+FZ+...+F^t Z. A plateau V_(t+1)=V_t would make V_t
invariant and hence full. While proper, its dimension grows by at
least one, from K-J. Therefore V_J=Q^K.

For an ordinary nontrivial positive odd integer cycle, min y>=3 and
the product of the actual rows gives

    3 < 2^(E/K) <= 10/3 < 2^(7/4).

The lower comparison 3>2^(3/2) follows from 9>8; the upper rational
comparison follows from 10000<128*81. Distinct exponent labels require
at least 1+...+(J-1) excess over the baseline exponent one, so

    J(J-1)/2 <= E-K < 3K/4.

This is an O(sqrt(K)) depth bound, not a bound on coefficient height.

## Sharp positive rational family

For J>=3 let B=2+...+J. The ratio
2^(N+B)/3^(N+J-1) decreases by 2/3 when N increases by one, so a largest
N satisfying the strict inequality exists. It has N>=3: for J=3,
N=3, and increasing J multiplies the ratio at fixed N by 2^(J+1)/3>1.
For the word 1^N,2,...,J, put K=N+J-1, E=N+B. Maximality and the
impossibility of a positive equality between powers of two and three give

    1 < 2^E/3^K < 3/2,        alpha=3^K/2^E in (2/3,1).

The first N steps send x to (3/2)^N(x+1)-1. The tail sends x to
gamma x+eta, with gamma=3^(J-1)/2^B<=9/32<1/3 and eta>0. Its full
return has a unique fixed point

    a=(alpha-gamma+eta)/(1-alpha)>1,

since 2alpha-1>1/3>gamma-eta. The initial block increases. Tail
exponents are at least two; if a tail state fell to at most one, all
later tail states would remain at most one, contradicting return to a.
Thus every center state exceeds one. The product identity consequently
puts E/K in (log_2 3,2), inside the propagation theorem's interval.

The standard affine return formula has denominator 2^E-3^K and odd
integer numerators at every cyclic starting point. Reduction preserves
their oddness. Therefore the exponent is the actual two-adic valuation
of the unit-offset rational step. A repeated state would force the
exponent word to repeat. The unique occurrence of J prevents that,
proving primitivity and distinctness.

All exponent labels except one occur once. H is therefore the zero-sum
subspace on the initial N positions. If g=u_0-u_1, then

    H=span(g,Fg,...,F^(N-2)g),

because those vectors are powers of two times successive coordinate
differences within the exponent-one block. The already proved theorem
makes g a cyclic vector. Its first K iterates are independent; otherwise
its cyclic span would have dimension below K. Thus

    dim(H+FH+...+F^t H)=min(K,N-1+t).

Applying the invertible commuting M gives the identical formula for Z.
Full rank first occurs at t=J, proving sharpness. No assertion that all
these rational centers are nonintegral is used.

## Exponent-one refinement

Let H_1 be spanned by differences of positions labeled one. When there
is no such position, H_1=0. Otherwise write (L_j,S_j) for the lengths
and exponent sums of successive cyclic gaps between such positions.
An annihilating eigenvector has equal entries at all those positions,
so lambda^(L_j)=2^(S_j) for every j. If the ratios S_j/L_j differ,
no eigenvalue can satisfy this. If they are all E/K, let g=gcd_j L_j.
Then (E/K)g is an integer and Bezout on the gap lengths gives precisely
lambda^g=2^((E/K)g). The characteristic polynomial X^K-2^E has simple
roots. Thus the invariant span of H_1 has codimension g in the equal-mean
case, and zero otherwise. Multiplication by M preserves this dimension.

When 3/2<E/K<7/4, equality of the gap means forces L_j<4, since
S_j>=2L_j-1. The only possible gap is (3,5), namely the block (1,2,2).
The exceptional word repeats that block; its primitive unit-offset
center is (23,37,29)/5. This exception concerns H_1, not H.

## Arithmetic scope

For an actual offset-c center, M^T y=c*1. Hence

    (F^t M h).y = (M F^t h).y = c sum(F^t h).

Propagation has only recombined original rows with integer coefficients.
Full rational rank does not say that a coefficient gcd fails to divide
the corresponding integer constant. An incompatible division must
detect a prime of the reduced center denominator, which remains an
independent, unresolved condition for the target integer cycles.
