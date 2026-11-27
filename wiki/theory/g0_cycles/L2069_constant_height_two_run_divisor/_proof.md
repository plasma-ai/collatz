---
name: theory/g0_cycles/L2069_constant_height_two_run_divisor/_proof
desc: "Proof of L2069: two exact eliminations preserve the cyclic order and cancel only powers of two and three."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2069_constant_height_two_run_divisor/_proof

[[theory/g0_cycles/L2069_constant_height_two_run_divisor/_index|Claim]]

***

With the claim's notation, direct affine composition gives

$$Z=\frac{JQ\Theta}{D},\qquad
\Theta=PRrT_n+QS T_{n+1},\qquad
D=Q^2S^2s-P^2R^2r.$$

All terms in the numerator are positive, hence $D>0$.
As $\gcd(D,6)=1$, an ordinary integer source implies $D\mid J\Theta$.
The order correction is

$$\Theta-QT_{2n+1}=(P-Q)r^{n+1}T_n>0.$$

The grouped word with the same total counts therefore has a different
fixed value. To preserve this correction, set $E=QsS+PrR$. Expansion
using $(s-r)T_i=s^i-r^i$ gives

$$P(s-r)\Theta-D=(P-Q)SE, \tag{1}$$
$$E(QsS-PrR)=sD+(s-r)P^2rR^2. \tag{2}$$

Multiply (1) by $J$ and cancel $S$ modulo $D$ to get
$D\mid J(P-Q)E$. Multiply by $QsS-PrR$ and apply (2).
The factors $P^2rR^2$ are powers of three and coprime to $D$, so

$$D\mid J(s-r)(P-Q). \tag{3}$$

This proves the divisor without a bound on either winding count.

## Complete control and its elementary diagonal

Use the forcing-31 parameters from L2068 and put $k=2n+1$.
The multiplier is $\mu=p^{2m}r^k/(q^{2m}s^k)<1$.
The same elementary slope bound gives $m<3k/4$ and
$t=12m+21k<30k$. From (3),

$$0<\log(1/\mu)
 \le \frac D{p^{2m}r^k}
 \le\frac{J(s-r)(p^m-q^m)}{p^{2m}r^k}
 <\frac{J(s-r)}{r^k}.$$

L328 with its stated qualification therefore requires

$$3^{21k}<720J(s-r)(30k)^{133/10}.$$

The exact comparison
$3^{1260}>(720J(s-r))^{10}180^{133}$ excludes $k=6$,
and $3^{210}>2^{133}$ propagates the exclusion to all larger $k$.
Since $k$ is odd, only $n=1,2$ remain. The five possible pairs are

$$(m,n)=(1,1),(2,1),(1,2),(2,2),(3,2).$$

Each fails $D\mid J\Theta$ by an exact integer remainder.
The comparison at even $k=6$ is only a convenient tail certificate;
no word with that $k$ is asserted.

There is a separate proof for $m=n$ without the logarithm bound.
Let $\gamma=pr/(qs)<1$ and $\nu=r/s<1$. Then
$\mu=\nu\gamma^{2n}<\nu$, so

$$D>q^{2n}s^{2n+1}(1-\nu).$$

Also $T_i<s^i/(s-r)$ and $\gamma^n<1$ give

$$\Theta<\frac{q^ns^{2n+1}(1+\nu)}{s-r}.$$

The necessary inequality $D\le J\Theta$ now implies

$$q^n<\frac{J(s+r)}{(s-r)^2}.$$

For the stated parameters this right side lies strictly between $q$
and $q^2$. Every $n\ge2$ is excluded by size, and $n=1$ fails
the exact divisor.

The equality of the two $C$ counts was used in (1)--(2).
No implication for independently varying normal runs is supplied.
