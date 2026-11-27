---
name: theory/models_computation/burst_compression/L4468_paid_ramp_window_certificate/_proof
title: "A uniform certificate for paid ramp windows: proof"
desc: "Gaussian forms give an explicit same-original inequality and exclude a sparse aperiodic perturbation class."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T20:58:32Z
---

# A uniform certificate for paid ramp windows: proof

***

## Gaussian forms and their full price

For $p\in\{3,5\}$ and integers $a,c\ge1$, put

$$q=(8/p^2)^a,\qquad z=(16/p^3)(8/p^2)^c,\qquad
F_q(X)=\sum_{j\ge0}q^{\binom j2}X^j.$$

For integers $M\ge n\ge1$ define

$$Q_{M,n}(X)=\sum_{k=0}^n(-1)^k{n\brack k}_q q^{kM}X^k,
\qquad P_{M,n}=[Q_{M,n}F_q]_{\deg\le M}.$$

Here ${n\brack k}_q=\prod_{i=1}^k(1-q^{n-i+1})/(1-q^i)$.
The finite q-binomial identity, obtained by multiplying its $n$ linear
factors, gives for $\ell\ge n$

$$[X^\ell]Q_{M,n}F_q
=q^{\binom\ell2}(q^{M+1-\ell};q)_n.$$

Thus degrees $M+1,\ldots,M+n$ vanish. At the first remaining degree
$\ell=M+n+1$, rewrite the negative powers inside the product to obtain
$(-1)^n q^{M(M+2n+1)/2}\prod_{i=1}^n(1-q^i)$.
The factors in this product are two-adic units. Successive evaluated
remainder terms have valuations increasing by
$3a(\ell-n)+(3c+4)>0$. The exact error valuation is therefore

$$V=3aM(M+2n+1)/2+(3c+4)(M+n+1).\tag{2}$$

A sufficient common denominator is $p^E$, where

$$E=a\{M(M-1)+n(n+1)\}+(2c+3)M.\tag{3}$$

Indeed the q-degree of a contribution at degree $\ell$ is at most
$kM+k(n-k)+\binom{\ell-k}2$. Its maximum for $k\le\ell\le M$
is $\binom M2+n(n+1)/2$. The maximum denominator in $Q(z)$ is no
larger: subtracting it from (3) gives
$a(M-n)(M-n-1)+(2c+3)(M-n)\ge0$.

The real bound is uniform in all parameters. Let
$K(q)=\prod_{j\ge1}(1-q^j)^{-1}$. At $q=8/9$, exact rational arithmetic
gives

$$\prod_{j=1}^{16}(1-q^j)^{-1}<2^{16},\qquad
\frac{q^{17}}{(1-q)(1-q^{17})}<2.$$

The second expression bounds the logarithm of the remaining product;
$e^2<8$ yields $K(q)<2^{19}$. Also $z\le128/243$ and
$(1-z)^{-2}<5$. Bounding every Gaussian binomial by $K(q)$ and summing
absolute values gives $|P(z)|,|Q(z)|<2^{22}$.

Clear with $p^E$ and divide the full integer gcd to get a primitive pair
$A,B$. The raw $B$ is odd, since $Q(z)$ is a two-adic unit. Its gcd is
odd, so (2) remains the exact valuation and

$$H=\max(|A|,|B|)\le2^{22}p^E.\tag{4}$$

No prime core, coefficient denominator or evaluated common factor has been
dropped.

## Windows on one original source

Use $p=3$, $M=n$ and a window starting at $s$ as in the statement. The
series $F_q(z)-1$ is the accelerated source for the infinite ramp with the
same first $J=2n+1$ transitions. The exact identity in L4467 implies

$$v_2((b_s+1)-F_q(z))\ge D_J,qquad
D_J-V=3an(n+1)/2>0.$$

Here $D_J$ is the sum of $3m+4$ within the window. Hence
$N=B(b_s+1)-A$ is a nonzero ordinary integer with $v_2(N)=V$. Positivity
in L4467's identity gives $b_s<b_0/P_s$, and $P_s\le1$. It follows that

$$2^V\le |N|\le H(b_s+2)\le H(b_0+2)/P_s.$$

Taking logarithms and using (4) proves the stated inequality. The negative
term $\log_2P_s$ is the full price of changing the starting point; it is
essential. An unbounded sequence of left sides excludes the same original
source, but the inequality does not supply the windows.

## Sparse bounded perturbations

Let $m_j=j+1+\epsilon_j$ and $C_s=\sum_{j<s}\epsilon_j$. Direct summation
gives, with $l=\log_2 3$,

$$\log_2P_s=-(l-3/2)s^2+(11/2-4l)s+(3-2l)C_s.$$

On a constant window use $n=\lceil s/32\rceil$, $a=1$,
$c=s+1+\epsilon_s$. Since $C_s\le s$ and $3^{41}<2^{65}$, the left
side of the certificate is at least

$$\frac{365}{83968}s^2-\frac{83}{82}s-22\longrightarrow\infty.$$

For completeness its quadratic coefficient before rational bounding is
$(9/2-2l)/32^2+(6-2l)/32-(l-3/2)$; all omitted local linear terms
are positive. This contradicts the fixed right side. Taking $\epsilon_j=1$
exactly at positive powers of two gives an explicitly aperiodic example
with the required windows. Thue--Morse perturbations do not have them.

## Eventual ramps and multiplier controls

For an infinite ramp, (2)--(4) with $p=3,M=n$ have
$V-E\log_2 3=(9/2-2\log_2 3)an^2+O_{a,c}(n)\to\infty$.
If $F_q(z)=A_0/C_0$ were rational, the nonzero integer
$A_0B-C_0A$ would have valuation $V+v_2(C_0)$ and magnitude at most
$(|A_0|+|C_0|)H$, a contradiction. Thus the two-adic ramp value is
irrational. A finite rational affine prefix preserves irrationality, so
eventual ramps are excluded too.

The unequal-degree forms also exclude the corresponding quinary ramp
series. At $p=5,M=3h,n=2h$ the quadratic margin is
$a(63/2-13\log_2 5)h^2>ah^2/2$, since $5^{13}<2^{31}$.
The negative quinary diagonal margin therefore is not a universal barrier.

These class results exclude no control cycle. The 3x-1 cycle through 5 is
all depth two; it has no accelerated depth-three ramp. Native complete
bursts for 5x+1 at sources 1, 13 and 17 have respectively $(k,e)=(2,3)$,
$(3,4)$ and $(2,2),(1,2)$, with $k$ odd steps and $e$ even steps.
None satisfies the unit-even-tail ramp hypothesis. For general odd
multiplier $p$ and sign $\sigma$, the native substitution
$z=(p-2)n+\sigma$, $t=(p^2-8)z+4\sigma$,
$b=(pt-4\sigma(p-2))/(4(p-2))$ gives, on a legal three-then-$m$-twos
unit-tail block, $b'=p^{2m+3}b/2^{3m+4}-\sigma$.
The quinary native depth is $v_2(3n+\sigma)$; it is not silently identified
with ternary depth. No general quinary converse is needed or asserted.
