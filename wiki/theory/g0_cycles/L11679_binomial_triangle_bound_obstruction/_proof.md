---
name: theory/g0_cycles/L11679_binomial_triangle_bound_obstruction/_proof
desc: "A floor-qualified native binary word defeats every raw-binomial triangle estimate while admitting an exact small numerator."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11679_binomial_triangle_bound_obstruction/_proof

***

The retained word is an exact input, also reconstructed by a specified
count-preserving algorithm in the evidence helper. Start from the mechanical
word a_i=floor(A(i+1)/K)-floor(Ai/K), (K,A)=(15601,24727). Shuffle each
successive block of 256 letters, including the shorter final block, by the
explicit SplitMix64/Fisher-Yates procedure with initial state 20261030.
The literal asset is compared with that reconstruction.

Exact replay verifies primitivity, counts, all native positive odd phases,
and floor(min X_i/d)=1062152. Odd K rules out an actual equal-half cut.
The native forcing has 24709 bits, while D has 24712 bits. This source
is not ordinary.

For a shift ell, write S_i=P_{i+ell}-P_i using extended cyclic prefixes.
In ([(ell,s)]-1)F, a pair cancels precisely when S_i=s. At every remaining
clock there are two distinct monomials of coefficients +1,-1.
If s is not an actual segment sum, there is no cancellation, L=K-1 and
B=2K. Since A/K<2<=log_2(2K), that bound already exceeds 2^A>D.
The same argument covers nonidentity shifts with ell=0.

For an actual segment sum s, let n_s be its multiplicity and r_s the
longest circular run on which S_i=s. Then B=2(K-n_s), the largest
empty clock arc is G=r_s+1, and the least possible span is L=K-G.
The transverse width is unchanged by changing windows. Put h_i=KP_i-Ai.
Its numerator K*tau is the range of the union

\[
\{h_{i+\ell}:S_i\ne s\}
\ \cup\ \{h_i+Ks-A\ell:S_i\ne s\}.
\]

Inverse translations preserve the coefficient norm, transverse width and
largest gap. Thus only 1<=ell<=7800 and actual segment sums need checking.
The exact enumeration contains 264253 translations. Over all of them,

\[
AG-K\tau-K\lfloor\log_2 B\rfloor\le25630<15K.
\]

The actual gain (A/K)G-tau-log_2 B is no larger. Hence every triangle
bound is at least 2^(A-15)=2^24712>D, even at its best clock window.
All integer counts, extrema and comparisons are recomputed. The optimized
calculation is checked against direct group expressions on 1298 translations
of 156 smaller primitive words, and directly at the large maximizing tuple.

That tuple is (ell,s)=(2522,4000), with G=27,
tau=423585/15601 and B=28784. At window 8008, direct clearing produces a
nonzero 24706-bit numerator. The exact phase quotient gives the same signed
integer, and direct comparison verifies its size below D. Thus the failure
of every triangle bound does not imply failure of every binomial certificate.
