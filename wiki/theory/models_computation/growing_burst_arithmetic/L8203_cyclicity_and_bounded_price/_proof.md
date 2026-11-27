---
name: theory/models_computation/growing_burst_arithmetic/L8203_cyclicity_and_bounded_price/_proof
title: "Proof of L8203"
desc: "Eventual cyclicity and bounded native price at its stated scope."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# Proof of L8203

***

Suppose n_j is periodic from a time J onwards, with period p, o odd steps and e=p-o even steps. There is at least one odd step in a positive integer cycle. On the periodic tail, each of g_j, Y_j=g_j n_j and d_j grows by the same factor 3^e in p steps. Thus, after increasing J if needed, all three sequences on the starting half-line are annihilated by

    Q(X)=X^J(X^p-3^e).

The operator S denotes forward shift. We have Q(3)!=0 because o>0. The positive affine cycle identity gives 2^p>3^o, and in particular Q(3/2)!=0. Hence S-3 and 2S-3 have polynomial inverses modulo Q over Q. Apply these inverses to

    (S-3)g=-2d,    (2S-3)Y=d.

There are fixed rational polynomials H_g,H_Y such that g_j=H_g(S)d_j and Y_j=H_Y(S)d_j on the entire required half-line. For b=N+1, the rows of T are the vectors (d_(b+t-i))_(i=0)^N with 0<=t<L. Once L exceeds the degrees of both polynomials, u=(g_(b-i))_i and w=(Y_(b-i))_i lie in that row space. Both functionals vanish on K, so their joint rank is zero at every sufficiently large scale. Taking, for example, all consecutive sufficiently large N satisfies the dense-scale condition of BQ.

For the converse use L8199. A noncyclic ordinary positive orbit is distinct: a repeated state would make its deterministic tail periodic. Distinctness in the positive integers implies n_j tends to infinity. L6000 bounds the reciprocal sum on every such prefix and hence bounds the normalization C_j=2^j n_j/3^S_j above, uniformly in the prefix length. Therefore R_N remains bounded while mu_N tends to infinity. The finite lower bound

    B_Y(a)/(2^L|Gamma(a)|) >= mu_N/R_N

eventually excludes every bounded-price branch of BQ. Its dense selected scales must then all have joint rank at most one. L8199's recurrence gluing and parity rigidity make the orbit eventually cyclic, a contradiction. This direction retains the L6000 hypothesis and standing.

The two implications concern ordinary positive sources. They do not assert such a conclusion for a real relaxation, a 2-adic source or a changing family of finite tapes. For the positive 3x-1 and 5x+1 cycle controls, the same operator-inversion mechanism, with their actual multipliers and affine carries, explains the zero joint rank. Their existence is consistent with eventual cyclicity.
