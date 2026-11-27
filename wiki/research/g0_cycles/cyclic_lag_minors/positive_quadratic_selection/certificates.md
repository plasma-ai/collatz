---
name: research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/certificates
desc: "Paid positive quadratic witnesses, exact local classes, source-content charges and large ordinary local controls."
tags: []
sources: []
created: 2026-10-29T11:34:01Z
updated: 2026-10-29T11:34:01Z
---

# research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/certificates

***

## Full-word real bounds

For a unit word with $D=2^A-3^K>0$, write $B_t=\sum_{i<t}a_i$,
$d_t=\lfloor At/K\rfloor-B_t$ and $f_t=\{At/K\}$. The exact closing
sum satisfies

\[
S=3^{K-1}\sum_t2^{-d_t-f_t}(2^{A/K}/3)^t.
\]

The last factor is between one and $2^A/3^K$. For bins
$M_j=\sum_{j/J\le f_t<(j+1)/J}2^{-d_t}$ this gives

\[
\frac{3^K}{3D}\sum_jM_j2^{-(j+1)/J}\le\frac SD\le
\frac{2^A}{3D}\sum_jM_j2^{-j/J}.
\]

The replay uses $J=16,32,64$ and outward rational brackets at forty binary
fractional bits for each power, computed by repeated integer square roots.
The selected root is the actual minimum. These are ordered full-word bounds,
not substitutions of the exact rational value for a paid interval.

For shortcut bits $b_t$, the row is
$x_{t+1}=(\mu^{b_t}x_t+cb_t)/2$. Iteration and inversion give exact
affine rows in $X=x_0$. A window $[l,r]$ means transitions $l,\ldots,r-1$
and all endpoint labels. Future integrality gives one class modulo $2^r$;
past integrality gives one modulo $\mu^{\#\text{ past odd rows}}$.
CRT gives the whole ordinary root class and enforces intermediate parities.
The actual rows on both sides of each crossed cyclic seam are kept.

## Compact three-phase certificates

In the frozen shortcut numbering of the two 306-odd-state sources, take

\[
\delta_1=x_{344}-x_{353},\quad \delta_2=x_{338}-x_{344},\qquad
g_1=\delta_1/2^{16},\quad g_2=\delta_2/2^{11}.
\]

Re-rooting at the actual minimum gives, for both words,

\[
g_1(X)=\frac{-4409721X-4907449}{2^{32}},\qquad
g_2(X)=\frac{-537X-601}{2^{18}}.
\]

The complete classes are different:

\[
C_o=956537599423+1043677052928\mathbb Z,\qquad [l,r]=[-16,32],
\]

\[
C_m=1639437399487+2087354105856\mathbb Z,\qquad [l,r]=[-16,33].
\]

The normalized forms are integral on these whole classes. With $L=2^{16}$,
the exact finite-difference fixed-divisor checks give:

| Source | Positive quadratic $F$ | Native divisor $M$ | Proved paid upper bound for $H/M$ | Raw polynomial $P=L^2F$ | Expanded coefficient cost |
| --- | --- | ---: | --- | --- | ---: |
| original 306 | $g_1^2+2g_2^2$ | $27$ | $H/M<94/125$ | $\delta_1^2+2048\delta_2^2$ | 8196 |
| modified 306 | $77g_1^2+g_2^2$ | $2\cdot3^6$ | $H/M<27/200$ | $77\delta_1^2+1024\delta_2^2$ | 4404 |

The raw native divisors are $2^{32}27$ and $2^{33}3^6$.
All three actual phases are distinct, so positivity supplies nonvanishing.
The proof interface is
[[theory/g0_cycles/L12278_positive_quadratic_native_selection/_index|L12278]].
The modified pair has seven admissible positive weight pairs at precision
$3^5$, fifteen at $3^6$, and none at $3^t$ for $t=1,2,3,4$, for these
fixed forms and the paid interval. The weights $(77,1)$ occur at both
successful precisions. The last future bit supplies the additional two-adic
factor. On the original pair, $t=1,2$ fail and $t=3$ has exactly $(1,2)$.

These positive polynomials can be represented by paid bordered determinants:

\[
\det\begin{pmatrix}0&uH_1&vH_2\\H_1&1&0\\H_2&0&1\end{pmatrix}
=-(uH_1^2+vH_2^2),\qquad H_j=Lg_j.
\]

This is not a claim about an unmodified raw monomial evaluation minor.

The initial selection checks every unordered triple with repetition among
the 64 smallest distinct absolute normalized shortcut gaps. It is a finite
discovery domain. Whole-class divisors and independent endpoint heights then
certify all five selected words. At sixteen bins the bounds are:

| Source | Row window | Proved upper bound for the paid ratio |
| --- | --- | --- |
| 19/5 | [-3,4] | $51/1000$ |
| bounded range 94 | [-53,21] | $1/10^{13}$ |
| original 306 | [-16,32] | $94/125$ |
| modified 306, three distinct gaps | [-250,38] | $13/40$ |
| third 306 | [-161,7] | $347/10^6$ |

The two-gap modified certificate above removes the distant third gap and
has a smaller coefficient charge. Neither finite selector is declared uniform.

## Exact all-precision charge and closing content

For the same two forms and sixteen-bin interval, L12278's explicit rounding
construction gives sufficient precisions $t=1191$ and $t=1202$. Their weight
bit lengths are respectively $(945,940)$ and $(953,952)$; the raw expanded
coefficient costs have 952 and 964 bits. The full repeated contexts are
$[-1906,33]$ and $[-1921,33]$. The replay reconstructs their classes and
checks all divisibilities and strict heights exactly. These large sufficient
thresholds test the theorem; the cheap compact certificates are preferable.

The determinant of the compact affine coefficient rows is $57/2^{32}$.
Let $h=\gcd(D,S)$ and write $g_i(z)=\pm a_i/D$. When both $a_i$ are
native units, put $g=\gcd(a_1,a_2)$. The matrix and its adjugate give

\[
h\mid g,\qquad g\mid19h.
\]

Indeed native denominators are invertible at every nonnative prime. After
dividing out $h$, the vector $(S/h,D/h)$ is primitive, so common nonnative
content divides the determinant's nonnative part. The factor 19 is retained.
The native-unit hypothesis is part of the statement. The frozen original
source has $(h,g)=(1,19)$ and the modified source has $(h,g)=(1,1)$.
Thus the content criterion still sees $g/D\in\{1/q,19/q\}$ with
$q=D/h$. It has not removed the closing integrality problem.

## Literal clearings and local ordinary models

The literal $q$-clearing changes forcing to $q$ and the complete class to
$qr+Q\mathbb Z$, not $qC$. The same normalized fixed native divisors
survive in these examples, but the quadratic height is multiplied by $q^2$.
Every cleared nonzero ordinary norm is at least one. All 31 retained native
and offset controls obey that floor; the multiplier-five controls use primes
two and five, and negative sources retain their signs.

The local patterns alone admit ordinary positive unit paths whose roots are

\[
2361183242936821052863,\qquad2361183242576043799999.
\]

Each exceeds $2^{71}$, is the minimum on its declared $[-16,33]$ window,
and has pairwise distinct positive integer labels with all required parities.
Their quadratics retain the ordinary norm floor. These are open local paths;
no cyclic closure is asserted. They refute a local-pattern-only supplier,
not one using full positive closed-source information.

## Explicit affine consequence

On $C_o$, $g_1+5g_2=0\pmod {27}$. The forms

\[
f=(-5g_1+2g_2)/27,\qquad h=(-g_1-5g_2)/27
\]

are integral on the whole class and satisfy
$g_1^2+2g_2^2=27(f^2+2h^2)$ by expansion. Their paid absolute heights are
less than $57/1000$ and $153/250$. Their affine rows are independent, so
they cannot vanish together. The raw linear clearing is $27\cdot2^{16}$
and their coefficient pairs in $(\delta_1,\delta_2)$ are $(-5,64)$ and
$(-1,-160)$. Thus positive quadratic selection can also find a useful paid
affine basis. It does not contradict the complete affine-image interface.
