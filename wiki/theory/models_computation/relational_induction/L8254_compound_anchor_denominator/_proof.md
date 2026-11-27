---
name: theory/models_computation/relational_induction/L8254_compound_anchor_denominator/_proof
desc: "A denominator prime to six separates every compound-loop anchor image from every integer anchor image."
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# theory/models_computation/relational_induction/L8254_compound_anchor_denominator/_proof

***

Let V=OOOOEOOOEEE and B=EO V^5. Formal affine composition gives

    B(x)=(A x+C)/D,
    A=3^36, D=2^57, C=70*3^35-17D.

Its fixed point in lowest terms is

    c_B=-C/(A-D)=-1052249959640429666/5979447221143249.

Put N=5979447221143249; N>1 and gcd(N,6)=1. For any finite
formal branch word F, its value at c_B has the form

    (3^k*p+C_F*N)/(2^L*N),

where p/N=c_B in lowest terms. The numerator is a unit modulo
every prime dividing N. Thus the reduced denominator still has exactly
N as its odd part. In contrast, G(c') is dyadic rational whenever
c' is an integer and G is any finite formal branch word. Therefore

    F(c_B) != G(c')

for every such F,G,c'. No native assumption is required for this
algebraic separation, so it also holds whenever the words are native.

An affine identity between two parameterized rays centered respectively
at c_B and an integer c' would, after comparing coefficients of the
free parameter, require equality of these anchor images. The identity
is impossible. This excludes that fixed-anchor model, not arbitrary
smaller joining heads, varying anchors, or a recursive guard grammar.

A possible rational-center replacement must preserve the same odd
denominator. If its expanding loop has length L and k odd letters,
its fixed denominator divides 3^k-2^L, so necessarily

    N | 3^k-2^L,    k<=L,    2^L<3^k.

The exact finite scan of 1<=L,k<=5000 in the shared evidence gives
only (L,k)=(57j,36j), 1<=j<=87. This is a necessary-count test in
a stated window; it neither constructs those cycles nor excludes longer
periods. Native guards, constants, and original prices remain separate
obligations for a rational-center repair.
