---
name: theory/g1_tower/L12223_isolated_gap_image/_proof
desc: "An integral translation isolates the deep gap and gives the exact complete image and original norm minimum."
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# theory/g1_tower/L12223_isolated_gap_image/_proof

Write $S(z,A+U)=\sum_{j=0}^4T_j(z)U^j$. This integral invertible
translation preserves all $z$ degrees. Since $D<h$, the first $h$
contact rows force $T_0=0$. Terms with $j\ge2$ start at order $2h>N$.
The remaining rows say exactly $z^{h-2}\mid T_1$, because $B(0)\ne0$.
There are no other restrictions.

The two allowed monomials of $T_1$ specialize with integer weights
$3\cdot2^{h-2}$ and $2^{h-1}$, whose gcd is $2^{h-2}$.
For each of $T_2,T_3,T_4$, the endpoint weights $3^D$ and $2^D$
have gcd one. Bezout combinations therefore give the exact image

\[
\langle 2^{h-2}U,U^2,U^3,U^4\rangle_{\mathbb Z}.
\]

It is already odd-saturated, including in its rank-four rational span.
At $Y=-C$, $U=-(C+A)=-2^{h+r}m$. Every image value is divisible by
$2^{N+r}m$, since the linear generator has that value up to sign and
each higher power has a larger power of two and a multiple of $m$.
Thus every nonzero evaluation, and hence its original norm, has magnitude
at least $2^{N+r}m$. The polynomial $2^{h-2}(X+A)$ has positive
coefficients and norm exactly that number, proving the minimum.
The gcd of all values is exactly $2^{N+r}m$, whose binary valuation is
$N+r$. In particular the binary uniform conductor is $N+r$.

For a literal source starting at $x_0=2^r(2^h m-1)$, the initial even
block and the following $h$ odds give $C=x_0+1$ and the stated identity
for $C+A$. This one positive integer is the integrality input. The
calculation itself neither asserts H1 nor excludes such finite blocks.
