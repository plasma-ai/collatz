---
name: theory/g1_tower/L12389_formal_h1_block_controls/_proof
desc: Complete future-score comparisons prove formal H1, while positive deposits and injective parity tolls give the two controls.
tags: []
sources: []
created: '2026-10-29T19:50:00Z'
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L12389_formal_h1_block_controls/_proof

***

At a deep anchor t_i let the odd-run length be D_i and let G_i be the
entire number of intervening shortcut steps after that run and before
the next deep anchor. Put B_i=3D_i-2t_i and
Q_i=3D_(i+1)-2G_i. Then

    B_(i+1)-B_i=Q_i-5D_i.

At the u-th point of the deep run the score is B_i-5u and depth is
D_i-u. If all points in the intervening stretch have score less than
B_(i+1), and the subsequent deep-anchor scores decrease to minus
infinity, the next deep anchor is the highest future score outside
the current run. The present-dominated points in that run therefore
have depth at least ceil(Q_i/5). Future maxima are attained in this
setting. This is a comparison of the complete future, not just a
subsequence of designated anchors.

For the first word, D_i=i+8 and G_i=floor(7(i+9)/5). Here
Q_i=3(i+9)-2floor(7(i+9)/5)>0 tends to infinity and is less than
5D_i. Each intervening point is even, with score -2t, and is beaten
by the next deep anchor because Q_i>0. The deep scores decrease to
minus infinity: t_i grows quadratically, D_i linearly. Thus all late
present-dominated depths tend to infinity.

Let O_i=sum_(j<=i) D_j and E_i=sum_(j<=i) G_j. The source deposit
after odd run i, evaluated at w=2/3, is

    T_i=2^(E_(i-1))(2^G_i-1)(2/3)^O_i
        >= (1/2) 2^(E_i+O_i)/3^O_i.

Since floor(7(D_j+1)/5)>=(7/5)D_j, we have E_i>=(7/5)O_i.
Consequently T_i>=(1/2)(2^(12/5)/3)^O_i tends to infinity.
All deposits are positive, so the real source sum diverges. This
formal source cannot be identified with a positive integer source
that also satisfies the distinct-state finite real-mass bound.

For the second family D_i=4i+8 and
G_i=1+2i+sum_j epsilon_(i,j). Thus

    6i+34 <= Q_i <= 8i+34 < 5D_i.

Every intervening odd point has depth1 and every intervening even
point depth0. All are beaten by the next deep anchor, since
3(D_(i+1)-1)>2G_i. The deep scores again decrease to minus infinity.
The preceding general comparison gives minimum present-dominated
depth at least ceil((6i+34)/5), uniformly in every choice of the bits.
This proves the full formal H1 assertion. At stage i the accumulated
odd count is quadratic in i, whereas every current depth is at most
4i+8; hence d_t/k_t tends to zero along present-dominated times.

Consider now just the i shallow blocks and fix floor(i/2) long gaps.
Each resulting parity word has odd count i and total length
2i+floor(i/2). Write its affine map as

    2^length x_out=3^i x_in+b.

Different words of a fixed length have different initial parity
residues modulo 2^length. To see this, the initial parity is fixed by
the residue, and each shortcut step sends congruent starts modulo
2^h to congruent next states modulo 2^(h-1); induction fixes the
whole word. Conversely the affine terminal congruence has a unique
initial residue because 3^i is invertible modulo 2^length. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) If two
words in this fixed-count family had the same b, they would therefore
have the same residue and the same word. Their tolls are distinct.
In Y=x+1 coordinates the toll is b+2^length-3^i, so the same conclusion
holds. There are exactly binomial(i,floor(i/2)) such tolls.

Fix K and A>0. If 0<=u,v<=Ai and integer coefficients satisfy
|c|<=H_i with log H_i=o(i), the number of descriptions by at most
K terms c 2^u 3^v is at most

    sum_(k=0)^K ((2H_i+1)(floor(Ai)+1)^2)^k = exp(o(i)).

But binomial(i,floor(i/2))>=2^i/(i+1). Thus the stated bounded-term
representation cannot cover every member for all large i. This count
does not exclude growing term counts, larger exponent ranges, larger
coefficient heights or restrictions using actual integer realizability.

Finally, one OE block acts by Y -> (3Y+2)/4. Iterating this affine map
and summing the geometric series gives

    4^ell Y_out=3^ell Y_in+2(4^ell-3^ell).

So the number of shallow blocks alone is not an obstruction to a
short toll formula. The arbitrary independent gaps are essential to
the counting control. Each finite word has positive integer realizers;
none of those finite realizers is asserted to continue as an infinite
integer H1 orbit.
