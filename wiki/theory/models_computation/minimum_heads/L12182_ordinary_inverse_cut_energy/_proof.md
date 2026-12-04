---
name: theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy/_proof
desc: "Positive distinct inverse endpoints and their reciprocal-square bound."
tags: []
sources: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy/_proof

***

Let G_J(r) be the sum of c(H)^2 over inverse words stopped at their
J-th odd inverse, admitted at r modulo 3^J, with c(H)=3^J/2^|H|.
For every positive ordinary integer y and J>=1,

    G_J(y mod 3^J) <= (5/4)y^2.                         (E1)

Indeed each path ends backwards at a positive odd integer b. In the
forward direction its affine formula gives y=c(H)b+d with d>0, so
c(H)<y/b. Different stopped paths have different b. If one b reached y
at two different lengths with the same number J of odd steps, the segment
between those visits would have no odd step and would divide a positive
integer by a nontrivial power of two while returning it to itself.
That is impossible. This distinctness does not require an assumption
that the whole orbit is nonperiodic.

Consequently the sum is at most y^2 sum_(b positive odd) b^-2.
For odd b>=3, convexity on [b-1,b+1] bounds b^-2 by half the integral
of x^-2 there. The latter intervals partition [2,infinity), giving
sum_(b odd>=3) b^-2 <= 1/4. This proves (E1).

Now let n be an odd positive divergent ordinary source with finite
positive completion L(n), and put

    H_t = G_(O_t)(T^t(n) mod 3^O_t)/A_t^2.

Each cut endpoint b is an odd positive divergent source sharing the
actual future, with L(b)=A_t L(n)/c(H). Thus, for the set B_t of these
cut endpoints,

    H_t = sum_(b in B_t) (L(n)/L(b))^2
        <= (5/4) (T^t(n)/A_t)^2
        <= (5/4) L(n)^2.                               (E2)

The B_t are nested: append the actual forward source suffix to an old
head. Its odd count remains equal to the new source odd count, and its
first forward letter is still odd. Thus H_t has a finite limit. If n_0
is the least divergent positive integer, it is odd and every b>=n_0.
For n_0>=3 the same integral bound gives the stronger estimate

    H_t <= L(n)^2 / (2(n_0-1)).                         (E3)

Unlike a product-space estimate, this is an actual integrality input:
one fixed source supplies positive, distinct ordinary ancestors. If a
formal Z9 word has H_t unbounded, it has no positive ordinary realization,
since any such Z9 realization would diverge with finite completion.
Indeed its block recurrence is x_(k+1)=(9/8)x_k+d_k with
d_k in {5/8,7/8}. Dividing by (9/8)^(k+1) gives a convergent positive
geometric additive sum; the block values diverge and the bounded block
lengths give the same full-orbit conclusion.

The missing implication is an unbounded-energy or already-paid-supplier
alternative for every remaining minimum word. It is NOT proved. The
constant-A word has finite energy, and the held periodic-tail argument
also supplies finite energy on eventually periodic references; these
have no positive Z9 realization. [[research/minimum_source_descent/ordinary_heads/finite_tests|The finite cut tests]] give lower bounds only and show no required lower-growth mechanism.



## Native controls and verification record

The native 3x-1 version lacks the positive additive term needed for
c(H)<y/b. Native 5x+1 preserves that inequality, but its control cycles
have infinite completion, so no uniform normalized bound for them follows.
No control cycle is excluded. The evidence checks 720 exact inequalities
at J=1,...,6 and y=1,...,120. The distinct-endpoint and infinite-limit
arguments above are author-recorded and have not had independent review.
