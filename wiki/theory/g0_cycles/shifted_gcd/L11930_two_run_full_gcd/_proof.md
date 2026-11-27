---
name: theory/g0_cycles/shifted_gcd/L11930_two_run_full_gcd/_proof
title: "Proof of full gcd bound for two adjacent-swap runs"
desc: "Exact argument and scope controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Proof of full gcd bound for two adjacent-swap runs

***

Use a=3^266,b=2^422 and the word composition convention
F_w(z)=(P_w z+d S_w)/Q_w. For U=xi01sigma,V=xi10sigma the common
products p,q and the intercept difference satisfy

    J=S_U-S_V=ab P_sigma Q_xi.

This follows by computing S_01-S_10=ab and composing the complete prefix
and suffix. In particular J is a product of powers of two and three.
Let q>p, g>=2 and 0<ell<g. Geometric composition of the ell U blocks
followed by g-ell V blocks gives the integer identity

    (q-p)S=S_V(q^g-p^g)+J*p^(g-ell)*(q^ell-p^ell).       (1)

Set G=gcd(q^g-p^g,S). Since p is a power of three and q a power of two,
J*p is a unit modulo q^g-p^g. Equation (1) shows
G|(q^ell-p^ell). Notice that this step does not invert q-p modulo G.
All prime multiplicities in G are retained.

For coprime p,q, the Euclidean algorithm on the exponents proves

    gcd(q^g-p^g,q^ell-p^ell)=q^h-p^h,
    h=gcd(g,ell).

Thus G divides q^h-p^h. As h is a proper divisor of g,

    D/G >= (q^g-p^g)/(q^h-p^h) >= q^(g-h).

The last quotient is the geometric sum in q^h and p^h, whose first
term is q^(g-h). Each base block contains 01 or 10, so q>=2^845>C,
where C is the actual 228-bit offset stated in L11928. Therefore D/G>C.
But D|C*S is equivalent to D/G dividing C, a contradiction.

This proof does not use a logarithm estimate or an external denominator
premise. It bounds the full numerical gcd, not just a polynomial factor.
In particular it applies to the compressed word of L11932 in which an
entire reduced-count factor cancels numerically. That cancellation is real,
but insufficient for actual-C closure.

The evidence checks the identities and complete gcds for all specified
prefix/suffix choices of base lengths two through six, block counts two
through six and nontrivial two-run splits with q>p: 1755 cases. The
symbolic proof, not that finite range, provides the unbounded conclusion.
Changed-offset ordinary cycles are compatible with the result: their
clearing offset D/G exceeds C. If p>=q, positive affine blocks strictly
increase and cannot give a positive cycle. Pure repetition ell=0 or ell=g
is excluded from the hypothesis, rather than silently discarded.
