---
name: theory/spine_potential/L10516_ge_pointwise_hankel_height/_refutation
title: "A pointwise GE-rate bound on the last minimum"
desc: "A pointwise GE-rate bound on the last minimum."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A pointwise GE-rate bound on the last minimum

Take $r=6007$, $s=r-1=6006$. Let $Q(X)$ sum $X^a$ over nonzero
quadratic residues modulo $r$, and $f(X)=Q(X)-X$. This is a binary
period word since $1$ is a square. Put $\Phi=1+\cdots+X^{r-1}$ and
$c=(r+1)/4$. The identities

$$Q^2+Q+c=0\pmod\Phi,\qquad
(Q-X)(-1-Q-X)=X^2+X+c\pmod\Phi$$

give a fast exact inverse. For completeness, for the quadratic character
$\chi$ put $G=\sum_a\chi(a)X^a$. Modulo $\Phi$, $G=1+2Q$.
The cyclic coefficient of $G^2$ at zero is $-(r-1)$ and at any nonzero
index is $\sum_t\chi(t(1-t))=1$. The latter follows by counting
$v^2=t^2-t$: the factorization
$(2t-1-2v)(2t-1+2v)=1$ gives $r-1$ solutions, and $\chi(-1)=-1$.
Thus $G^2=-r\pmod\Phi$, proving the first identity.

The roots of $X^2+X+c$ have modulus $\sqrt c>1$, so it is coprime
to $\Phi$. Invert it modulo $\Phi$, multiply by $-1-Q-X$, and add
a multiple of $\Phi$ to set the value at $1$ to $1/f(1)$, where
$f(1)=(r-3)/2>0$. The resulting $a(X)$ is the inverse of $f$ modulo
$X^r-1$. Let $h=aX^{r-1}\bmod(X^r-1)$ and clear the denominators and
actual coefficient gcd of $(h_{-i\bmod r})_{i<r}$ to obtain $g$.
Its cyclic correlation with $f$ is zero except at position $r-1$.

[[theory/spine_potential/L10515_periodic_hankel_last_minimum/_index|L10515 computes the exact last minimum]]
from this primitive $g$ and proves non-excess. The retained exact
construction checks

$$\lambda(243^{2s+1}-128^{2s+1})>128^{3s}(243-128).$$

This is the reversed strict comparison to the asserted bound. The
display values are $\log_2\lambda\approx31687.3634$ and
$\log_2 T_s(1)\approx30932.0729$; only the integer comparison decides it.
The checker reconstructs the inverse and the complete primitive vector,
rather than trusting these logarithms or an LLL basis norm.

An aperiodic extension of this finite prefix preserves its bad scale.
This does not refute an infinitely-many-scales bound for aperiodic words.
Moreover $X^r-1$ has height one and positive state value on every positive
plus source; its zero source is instead in $[-1,0]$. The least positive
coset-106 lift of the full $3s$ prefix has 126133 bits, so that height-one
form is unpaid there. Large kernel skew alone neither recovers a positive
source nor rules out useful sign selection.

**Verification.** Author-recorded argument; finite checks do not constitute independent verification.
