---
name: theory/g1_tower/L10743_homogeneous_quadratic_root_optimizer/_proof
desc: "Complete author argument with every source, denominator, content and scope condition retained."
tags: []
sources: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T17:57:00Z
---

# theory/g1_tower/L10743_homogeneous_quadratic_root_optimizer/_proof

***

Fix the parameters in the statement. Thus a=3^sigma, b is positive odd,
gcd(a,b)=1, Q=2^N C, C is positive odd and prime to three, and
U(M)=2^N n for the same positive integer M and an odd integer n.

All rational parameters are retained homogeneously, with their denominators paid. For coprime integers (u,v) define

    Q=2^N C,
    P_(u,v)=(uU+vQ)^2+2v^2 U^2,  U=aX+b.             (D)

For v nonzero this is strictly positive on the real line. For v=0 its
root is -b/a<0, so it is still nonzero at every positive source.
The integer-parameter family is the slice v=1, u=B+R.

Put epsilon=1 if both u and v are odd, and zero otherwise; put
p=1 if u is even, and zero otherwise. Direct parity gives

    v2(P_(u,v)(M))=2N+epsilon,
    v2(cont P_(u,v))=p,
    v2(primitive(P_(u,v))(M))=2N+epsilon-p.             (E)

In fact the whole coefficient content is

    cont P_(u,v) = 2^p 3^L c,
    L=min(sigma,v3((ub+vQ)^2+2v^2 b^2)),
    c=gcd(C,u^2+2v^2).                                (F)

Proof at an odd prime other than three: the change from X to U is
invertible locally, and the coefficient ideal is that of
(u^2+2v^2,2uvQ,v^2Q^2). Coprimality shows that its valuation is
min(v_l(C),v_l(u^2+2v^2)). At three, if v is divisible by three the
constant term is a unit. Otherwise, when the constant term vanishes
modulo three, write t=u/v and theta=Q/b. The middle coefficient's
unit factor is
t(t+theta)+2 = -theta(t+theta) modulo three, a unit because
(t+theta)^2=-2. Its ternary order is exactly sigma. This proves
the cap and (F); sigma=0 uses the invertible change of variable directly.
The binary leading and constant coefficients give (E). No carry prime is lost.

The exact original coefficient norm is

    H(u,v)=max{((a+b)u+Qv)^2+2(a+b)^2v^2,
               ((b-a)u+Qv)^2+2(b-a)^2v^2}.            (G)

Hence the fully primitive ratio is

    E(u,v)=2^(2N+epsilon) 3^L c/H(u,v).                (H)

All source and binary-content costs in this formula are exact.

### A complete finite optimizer, not a bounded parameter search

For each L=0,...,sigma, each divisor c of C, every root rho_3 of -2
modulo 3^L and rho_c of -2 modulo c, and each nonzero parity pair
(p_u,p_v) in {(1,0),(0,1),(1,1)}, consider the lattice coset

    u = (rho_3-Q/b)v mod 3^L,
    u = rho_c v mod c,
    (u,v)=(p_u,p_v) mod 2.                            (I)

An empty root set contributes nothing; L=0 and c=1 impose no condition.
The odd modulus is m=3^L c. Minimize (G) on the entire coset, and
maximize 2^(2N+p_u p_v)m/H_min over this finite set of cosets.
The result is **exactly** max E(u,v) over all coprime integer pairs.

For the upper bound, every primitive pair lies in the class of its actual
content (F). For the lower bound, any class minimizer has content divisible
by m and the raw source valuation in (E), even when its parameters have
an odd common factor. Its actual ratio is at least the displayed score.
Dividing a common parameter factor preserves the primitive polynomial.
Thus both bounds agree. For primitive parameters the odd content is bounded
by 3^sigma C, whereas H is coercive, so the maximum exists.

Each minimum is effectively an exact two-dimensional convex problem. Put

    A=a^2+b^2,
    q(u,v)=A u^2+2bQ uv+(Q^2+2A)v^2,
    det q=a^2 Q^2+2A^2.

Then q<=H<=2q. Gauss-reduce a basis of the odd-index lattice in the q
metric. If its Gram matrix is (A0,B0;B0,C0), then A0<=C0 and
2|B0|<=A0. Parity selects exactly one coefficient coset modulo two.
A representative with coefficients zero or one supplies H_best. Every
improving vector has

    (C0-B0^2/A0)y^2 <= H_best.

This bounds y by a small absolute constant (the implementation permits four).
For each possible y, H is convex in x; exact integer difference bisection
finds its minimum in the required parity class. This exhausts the coset.
No floating point or coefficient cutoff decides a minimum.
