---
name: theory/models_computation/source_elimination/L10017_mixed_finite_guard_obstruction/_proof
desc: "Exact inverse states through clock 34, a finite positive-orbit continuation, and CRT give the scoped catalogue obstruction."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: "2026-10-28T20:15:00Z"
---

# theory/models_computation/source_elimination/L10017_mixed_finite_guard_obstruction/_proof

***

## Original price and an exact early anchor

Keep the original of L5511, with

    N=N0+DN*j, N0=181549864782, DN=2*3^23, j>=0,
    X=2^N, n=(2^36*X+17*2^30)/3^23-5, R=n+1.

The rank equality holds because n is positive odd and divisible by three.
Every original has the native 34-letter prefix

    W=(110)^10 0111,
    T_W(n)=(3^23*n+C)/2^34=4X-5,
    C=366562937207.

This is before L5511's common terminal source 3^A-10. Its legality follows
either from L5511's prefix or directly from n modulo 2^34. An inverse word
from this anchor with k odd inverse letters and s total letters has the form

    b=(2^s*(4X-5)-c)/3^k.

If it is a legal positive integer and b<n, then rho(b)<=b+1<R and its native
orbit meets the original at clock 34. This pays under the same H(R). Choosing
a backward branch selects a donor, not the future bits of the source.

## An all-word cut at one ternary specialization

Consider the preceding fixed native forward word W, but specialize n=0 in
the ternary legality test only. Its anchor is C/2^34 in Z_3. Track an inverse
node as delta*n+beta. At depth s<=34 use the exact finite state (k,B):

    delta=3^(23-k)*2^(s-34), beta=B/2^(34-s).
    E: (k,B) -> (k,B).
    O: (k,B) -> (k+1,(B-2^(33-s))/3), if the numerator is divisible by 3.

The common denominator is halved by each step. This enumerates every
ternary-legal native inverse word, not just words inside a coefficient
ceiling. the common evidence entry point starts from (0,C), exhausts all 34 levels, and checks
at every node delta>=1 and beta>=0. At the cut it has 38567 distinct states;
every delta is a nonnegative power of three. The complete states with
delta<=9 are

    (1,0), (3,1), (3,2), (9,5), (9,7), (9,9), (9,10).

This finite certificate is a load-bearing premise of the following
author-recorded extension. It is not independently examined or Lean checked.

At and after the cut, beta is a nonnegative integer. A zero beta permits only
E inverses; otherwise every legal inverse preserves positivity. The ratio
beta/delta never increases, and its initial value is C/3^23<4. If any later
delta were below one, its positive integer beta would belong to {1,2,3}.
Reversing the portion after the cut is now the genuine native positive orbit
of that integer. Therefore the cut beta belongs to

    S={1,2,3,4,5,8}.

Every cut state with beta in S has delta>=beta: the displayed list handles
delta=1,3, and delta>=9 exceeds all of S. Along a positive integer inverse
path delta/beta is nondecreasing (constant at E and increasing at O).
The alleged endpoint consequently has delta>=beta>=1, a contradiction.
Thus every ternary-legal inverse word at n=0, of arbitrary length, has
delta>=1 and beta>=0. It never supplies a strict affine contraction for
positive n.

This is a cut computation followed by a finite-positive-orbit argument,
not a bounded search asserted to settle every inverse depth. It is the
same type of method as L5483, applied to this different, actual-exit word W.
The cut's explicit finite certificate must travel with any retained claim.

## No finite ternary catalogue at this meeting; no finite hybrid cover

For the actual original family, elementary lifting gives

    v3(n_j-n_i)=1+v3(j-i), i!=j.

Indeed n_j-n_i=2^36*2^N_i*(2^(DN*(j-i))-1)/3^23 and
v3(2^DN-1)=24. Hence j -> n_j extends from Z_3 onto 3 Z_3 as a scaled
isometry. In particular a unique j_* in Z_3 satisfies n(j_*)=0.

A fixed inverse word at the clock-34 anchor has a clopen ternary legality
domain. A strict positive affine price certificate that works for
arbitrarily large original n must have delta<1, or delta=1 and beta<0.
The all-word cut excludes j_* from every such domain. Noncontracting words
can only give bounded real exceptions, which a finite catalogue may discard.
The complement of the finite remaining catalogue contains a neighborhood of
j_*, hence arbitrarily large nonnegative rational integers j. Thus no fixed
finite catalogue of these inverse smaller-integer certificates covers the
whole original family. This is not an actual positive integer counterexample.

The obstruction combines with L10014. Its blocked binary parameter alpha in
Z_2 misses every forward formal word guard. For any finite binary formal
catalogue and any finite ternary inverse catalogue as above, neighborhoods
of alpha and j_* miss both catalogues. CRT supplies arbitrarily large
ordinary j in their product. Therefore their finite union still does not
cover all originals. A finite combination of the two local axes does not
supply the missing arithmetic-height input.

The finite mixed-guard check is as follows. With a complete eligible formal bank
|d|<=T at T=14, 5 of 1024 binary parameter classes pay; adjoining the
ternary guard j=25 mod27 pays 1154 of the 27648 joint classes. j=0 is outside
this finite union. This exact CRT calculation is a check of the mixed-cover
mechanism, not a statistical independence assumption about a fixed integer.
