---
name: theory/g0_cycles/unit_support/L7887_integral_word_exchange/_proof
desc: |
  Exact argument, boundary hypotheses and literal controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:06:53Z
---

# theory/g0_cycles/unit_support/L7887_integral_word_exchange/_proof

***

## The word polynomial and integral rotations

Write $A(y)$ for a word's exponent sum and
$d_y=2^{A(y)}-m^{|y|}$. Direct composition gives

\[
 C(uv)=m^{|v|}C(u)+2^{A(u)}C(v),\qquad n_0=\frac{cC(w)}D.
\]

For rotated numerators $C_i$, the carry identity is
$mC_i+D=2^{a_i}C_{i+1}$. If $D\mid cC_i$ then
$D\mid cC_{i+1}$ since $D$ is odd; all rotations are integral.
For odd $c$ their integral values are odd, since $C_i$ and $D$ are
odd. Positivity is $c/D>0$, because every $C_i$ is positive.

## Block transposition

Expanding the concatenation identity twice gives

\[
 C(vux)-C(uvx)=m^{|x|}(d_vC(u)-d_uC(v)).
\]

At source cut states $n,p,q$ this is equivalently

\[
 \Delta=2^{A(u)+A(v)}(p-q)+m^{|u|+|v|}(n-p)
           +2^{A(v)}m^{|u|}(q-n),
 \qquad n'_0=n_0+\frac{m^{|x|}\Delta}{D}.
\]

The source is integral and $\gcd(D,m)=1$, proving the stated test.
The formula is valid for either offset sign; omitting $c$ from its
domain restrictions would lose positivity information.

## Exponent transfer

When $t$ exponent units move between distinct positions $i,j$, only
the prefix-power terms between those positions change. Factoring them
shows that, up to sign and powers of $2,m$, the numerator difference
is $(2^t-1)C(y)$ for $y=w[\min(i,j)+1:\max(i,j)+1]$.
All removed factors are units modulo $D$. Integrality of the source
therefore gives exactly

\[
 \frac{D}{\gcd(|D|,|c|)}\ \bigm|\ (2^t-1)C(y).
\]

Without the integral-source hypothesis the inference is false. For
$m=5,c=1$, the word $(1,2,4)$ has state $43/3$; transferring two
units gives $(3,2,2)$ with state $97/3$. The displayed divisibility
holds, since $D=3$ and $(2^2-1)C(2,4)=27$, but neither is integral.
The unit rational word $(1,1,1,4)$ has denominator 47; its ordinary
offset-47 clearing uses reduced modulus one and is a different map.

For positive unit 3, an adjacent transfer has $C(y)=1$ and requires
$D\le2^t-1<2^{A-k}$. At every rotation $C(w)\ge3^k-2^k$, so

\[
 n_{\min}>2^k(1-(2/3)^k)\exp(-k/(3n_{\min})),
\]

using $2^A/3^k=\prod_i(1+1/(3n_i))\le\exp(k/(3n_{\min}))$.
For $k\ge2,n_{\min}\ge5$ this gives
$\log_2 n_{\min}>0.9k-0.85$.
It is a necessary condition for this transfer, not an exponential lower
bound for $D$ or an exclusion of nonadjacent transfers.

## Two coupled blocks and support

Put $X=2^A,Y=m^k$ and $\delta_v=C(v)-C(w)$ for blocks with the
same length and sum. Then

\[
 C(vz)-C(ww)=Y\delta_v+X\delta_z.
\]

The integral repeated source has denominator $X^2-Y^2$, proving the
coupled test. It permits cancellation of two rejected single-block changes
in principle; a finite failed test cannot rule that out universally.

For arbitrary nonempty blocks v,z, including changed lengths and sums,
put X_y=2^sum(y), Y_y=m^length(y) and fix an integral source state n.
Define R_y=c*C(y)-(X_y-Y_y)*n. The same concatenation identity gives

    K=Y_z*R_v+X_v*R_z=c*C(vz)-(X_v*X_z-Y_v*Y_z)*n,
    D'=X_v*X_z-Y_v*Y_z,   n'=n+K/D'.

Since n is integral, the target is integral exactly when D' divides K.
The carry identity already proved makes all its rotations integral and
odd; positivity is c/D'>0. A rational source n does not justify this
integer divisibility inference. This algebra supplies no accepted blocks.

Three literal controls separate the obligations. With m=3,c=-1,n=17,
v=(1),z=(2), one has R_v=16,R_z=-18,K=12,D'=-1 and n'=5,
recovering the supported negative cycle (5,7). With m=5,c=1,n=13,
v=(1),z=(3,3), the values are R_v=40,R_z=-494,K=12,D'=3;
the cycle (17,43,27) is integral but introduces primes 17 and 43.
For the offset-47 source n=65 and v=(1,1,1,1),z=(4), K=9072
and D'=13, so the target is nonintegral. The unit-offset rational source
65/47 is not an integral base for the same criterion.

Integrality is not prime support. The actual multiplier-five exchange
$(1,1,5)\to(1,3,3)$ changes states $(13,33,83)$ to $(17,43,27)$,
introducing primes 17 and 43; its reverse introduces 11,13,83.
An even Pell index does not force the exchange congruence: the repeated
F1 word $(1,4,1,4)$ has even-index cuts but a transposition with
$D=399,\Delta=14$, and is not integral. Different cuts give 70 and
$-28$, also not divisible by 399. F13's integral exchange has no
even-index source row. The evidence verifies the equations, supports,
congruences and their hypotheses on all stated controls.
