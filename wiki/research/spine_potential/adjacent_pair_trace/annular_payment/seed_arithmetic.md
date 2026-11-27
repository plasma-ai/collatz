---
name: research/spine_potential/adjacent_pair_trace/annular_payment/seed_arithmetic
desc: "Same-seed evaluation lattices and their ideal powers have explicit indices but do not force a short polynomial to be nonzero at the seed."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:00:00Z
---

# research/spine_potential/adjacent_pair_trace/annular_payment/seed_arithmetic

[[research/spine_potential/adjacent_pair_trace/annular_payment/_index|..]]

***

This author-recorded test concerns a possible arithmetic supplier for
the original-annulus signed estimate. The proposed supplier constructs
a small integer polynomial with large simultaneous divisibility at an
actual seed, then excludes a positive-integer zero by a sign condition.
The generic index and nonvanishing steps fail as follows. Restricted
images with additional word-dependent constraints remain outside this
obstruction.

## Adjacent endpoints give the same seed congruence

For actual shortcut prefixes of length $H$ from $n,n+1$, retain all
affine intercepts:

$$
2^HX_H=3^a n+B,\qquad 2^HY_H=3^b(n+1)+C.
$$

Because the slopes are odd, both endpoint equations give exactly

$$
r_H\equiv-3^{-a}B\equiv-3^{-b}(3^b+C)\equiv n\pmod{2^H}. \tag{1}
$$

Every shorter-prefix congruence is a reduction of this one. In
particular $3^bB-3^a(3^b+C)\equiv0\pmod{2^H}$ is already forced;
it is not an independent divisibility constraint on the seed.

Put $q=2^H$, choose $0\leq r_H<q$, and let
$\mathcal L_{H,D}=\{P\in\mathbb Z[x]:\deg P\leq D,
P(r_H)\equiv0\pmod q\}$. Evaluation is onto $\mathbb Z/q\mathbb Z$
because of the constant coefficient. A basis is

$$
q,\ x-r_H,\ x^2-r_H^2,\ldots,x^D-r_H^D. \tag{2}
$$

Indeed subtracting the nonconstant basis multiples leaves the constant
$P(r_H)$, divisible by $q$. The lattice index is exactly $q$ in
every degree, not a product of adjacent-endpoint indices.

## The exact-root failure

Once $q>n$ for a fixed positive integer, $r_H=n$. A polynomial of
coefficient height at most $B_0$ satisfies
$|P(n)|\leq B_0\sum_{j=0}^D n^j$. If this is less than $q$,
membership in (2) forces $P(n)=0$. Thus all these short vectors lie
in the rank-$D$ exact-root lattice
$(x-n)\mathbb Z[x]_{\leq D-1}$.

For $n=7,H=80,D=4$, the four independent polynomials
$x^j(x-7)$, $0\leq j<4$, have coefficient height 7 and vanish at
the seed. Even height 100 gives $100(1+7+49+343+2401)=280100<2^{80}$.
Increasing the degree adds short zero directions; it does not by
itself supply a nonzero value.

A sign condition would suffice, but its availability is another
arithmetic problem. For integers $1\leq M<q$ and degree bound $D\geq1$,
a nonzero polynomial with nonnegative coefficients, $P\in\mathcal L_{H,D}$
and $P(M)<q$, exists exactly when the least positive representative
of $r_H\pmod q$ exceeds $M$. If $0<r_H\leq M$, evaluation at $r_H$
is a positive multiple of $q$ no larger than $P(M)$, a contradiction.
If $r_H>M$, use $P(x)=x+q-r_H$; if $r_H=0$, use $P(x)=x$.
Unrestricted polynomial positivity therefore recovers that least
representative rather than proving it escapes along a forbidden orbit.

## Products raise the index but retain the failure

Let $I=(q,x-r_H)$ and $D\geq s\geq1$. The degree-at-most-$D$
part of $I^s$ has basis

$$
q^{\max(s-j,0)}(x-r_H)^j,\qquad 0\leq j\leq D, \tag{3}
$$

and index $q^{s(s+1)/2}$. To prove it, expand in powers of $x-r_H$:
the coefficient of degree $j$ must be divisible by
$q^{\max(s-j,0)}$. These conditions characterize the ideal power.
The triangular basis (3) has the stated determinant.

Thus products really increase the index. Nevertheless when $r_H=n$,
every $P\in I^s$ has $P(n)$ divisible by $q^s$. A coefficient bound
$B_0\sum_{j=0}^D n^j<q^s$ still forces $P(n)=0$.
The polynomials $(x-n)^s x^j$, $0\leq j\leq D-s$, supply independent
zero directions. For a nonnegative-coefficient certificate with
$P(M)<q^s$, the same least-positive-representative criterion holds:
use $(x+q-r_H)^s$ when $r_H>M$, $x^s$ when $r_H=0$, and evaluate
at $r_H$ to prove necessity.

## Scope, controls and next input

The exact failed steps are independent-index amplification in (1)--(2)
and generic short-vector nonvanishing. Products repair neither, despite
their genuine larger determinant. These statements do **not** bound
the index or short vectors of a restricted affine image, nor exclude
a word-dependent positive cone or a direction transverse to the
exact-root ideal.

The argument uses integer evaluation at one fixed positive seed. The
prefix congruences themselves also survive on fixed-denominator rational
lattices after clearing the denominator. The $3x+5$ periodic control,
scaled by $1/5$, consequently remains a control for conclusions inferred
only from these affine identities. Changing the additive sign likewise
does not create independent seed congruences. No integer-specific
all-time payment has been obtained.

A credible repair must quantitatively control the **actual restricted
image or sign cone**, rather than the full evaluation lattice. That
input is unproved here. The
[evidence](evidence/_index.md) reconstructs 35 actual prefixes,
105 degree fixtures, 75 product-ideal lift fixtures and normalized
rational controls. The all-degree conclusions above are analytic.
