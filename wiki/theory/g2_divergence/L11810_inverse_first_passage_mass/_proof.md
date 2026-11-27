---
name: theory/g2_divergence/L11810_inverse_first_passage_mass/_proof
title: "Proof of the inverse first-passage mass bound"
desc: "A positive translated potential, prefix stopping, and the exact loss from conditioning on the actual source."
tags: []
sources: []
created: "2026-10-29T10:20:45Z"
updated: 2026-10-29T10:31:57Z
---

# Proof of the inverse first-passage mass bound

***

Use the positive shortcut map $T(x)=x/2$ for even $x$ and
$T(x)=(3x+1)/2$ for odd $x$. Fix real $r\ge n\ge4$. A first crossing
below $n$ must use $I(y)=(2y-1)/3$ from $y\ge n$; hence its endpoint is
at least $(2n-1)/3>0$.

For an inverse word of length $L$ and odd count $A$, successive substitution
gives $y_w(z)=(2^Lz-b_w)/3^A$, with integer $b_w$. Its endpoint is
3-adically integral exactly on one class
$$
C_w=\{z:z=b_w2^{-L}\pmod{3^A}\},\qquad \mu_3(C_w)=3^{-A}.
$$
All intermediate inverse values are integral on this class: working back
from an integral endpoint, the inverse even relation divides by two and
the inverse odd relation maps $y$ to $(3y+1)/2$, both preserving
$\mathbb Z_3$. For an ordinary integer input these intermediate values
have only powers of three as possible denominators; 3-adic integrality
therefore makes them ordinary integers. Every inverse odd predecessor is
odd, and every inverse even predecessor is even. Positivity of the actual
word follows from its real path. Thus on the ordinary diagonal $z=r$ the
first-passage union is exactly the existence of a paid positive ancestor.
Any paid ancestor supplies a first crossing along its inverse path, even
if the original proposed word continues after that crossing.

Put $f(y)=(y+2)^{-2}$. For $y\ge4$,
$$
f(2y)+\frac13f((2y-1)/3)\le f(y). \tag{1}
$$
Indeed, with $z=y+2$, the difference of the right and left sides has
positive denominator $z^2(2z-2)^2(2z+1)^2$ and numerator
$$
4z^3-25z^2+8z+4
 =16+140h+47h^2+4h^3,\qquad h=z-6=y-4\ge0.
$$
Give an inverse path weight $3^{-A}$. At a vertex of value at least $n$,
replacing its weighted potential by its even and odd children does not
increase the sum, by (1). Freeze every first-passage vertex. At a finite
word-length horizon, the sum of the frozen weighted potentials is at most
$f(r)$. Their values are below $n$, so each potential exceeds $f(n)$.
Consequently
$$
\sum_{\substack{w\in W(r,n)\\ |w|\le H}}3^{-A(w)}
 \le\frac{f(r)}{f(n)}.
$$
Increase $H$ and use monotone convergence of the nonnegative sum, followed
by the union bound. This proves
$$
\mu_3\left(\bigcup_{w\in W(r,n)}C_w\right)
 \le\sum_{w\in W(r,n)}3^{-A(w)}
 \le\left(\frac{n+2}{r+2}\right)^2.
$$
The real number $r$ determines which words are in the bank; the variable
$z$ is the separate ternary coordinate measured by Haar measure. The
inequality makes no pointwise statement about $z=r$.

For an actual ordinary source, $2^t r=3^{O_t}n+C_t$ forces
$r=C_t2^{-t}\pmod{3^{O_t}}$. Conditioning a set on this compulsory class
can multiply its Haar bound by $3^{O_t}$. But an odd forward step satisfies
$T(y)+2\le(3/2)(y+2)$, and an even step decreases $y+2$. Therefore
$$
r+2\le(3/2)^{O_t}(n+2),\qquad
3^{O_t}\left(\frac{n+2}{r+2}\right)^2\ge(4/3)^{O_t}\ge1.
$$
The generic conditioned estimate is always one. This is a limitation of
that estimate, not a claim that every conditioned bank fills its cylinder.

## Native controls

For $3x-1$, use $I(y)=(2y+1)/3$ and $f(y)=y^{-2}$, $y>0$:
$$
\frac1{4y^2}+\frac3{(2y+1)^2}<\frac1{y^2}.
$$
For $5x+1$, use $I(y)=(2y-1)/5$, odd weight $1/5$, and
$f(y)=(y+1)^{-1}$, $y\ge1$:
$$
\frac1{2y+1}+\frac1{2y+4}\le\frac1{y+1}.
$$
The latter difference has numerator $y-1$ after positive denominators
are cleared. The same tree proof gives $(n/r)^2$ and $(n+1)/(r+1)$,
respectively, on their stated positive domains. None of these upper bounds
excludes a native cycle or constructs a smaller original.
