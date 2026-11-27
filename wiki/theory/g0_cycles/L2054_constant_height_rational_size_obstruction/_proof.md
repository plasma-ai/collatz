---
name: theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_proof
desc: "Proof of L2054: An explicit positive rational actual-word return has every normalized difference above 32 and every source value above 10^17, but is nonintegral."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_proof

***

Use the fixed parameters in the statement, $B=2^{21}$,
$R=3^{36}-2^{36}$ and $r=\log_2 3$.
The word has $A_i\in\{57,58\}$, so its final normalized letters are
22 or 23. Both ordinary final letters, obtained by adding or subtracting
$H=21$, are positive. Reversal at each block end and odd $k$ reconstruct
a positive-letter constant-$|h|$ word. Direct integer comparisons give
$\gcd(a,k)=1$ and $t+kH\le a<2t$.

Put $\delta=a-tr$ and $\beta=2^{-2\delta}$.
Rational logarithm brackets, described below, prove $0<\delta<1$;
modular powers compute $g=43$, $p=1$, hence $G=43$.
The orientation value of $\delta$ is about $6.69217834277\cdot10^{-10}$.

A cyclic interval of $\ell$ mechanical block totals differs from
$\ell a/k$ by less than one; extend $A_i$ periodically for intervals
longer than $k$. A product of $m$ consecutive advance-by-two gains from
L2051 covers $2m$ consecutive block totals. For $0\le m<k$ it exceeds
$2^{-1-2m\delta/k}\ge\beta/2$. Every additive term is at least
$GR/2^{116}$. Unrolling all $k$ steps therefore gives, for every $j$,

$$\zeta_j>\frac{GRk\,\beta}{2^{117}(1-\beta)}. \tag{1}$$

Let $\delta_{\rm hi}$ be the certified rational upper bound and
$u=(7/5)\delta_{\rm hi}<1$. Since $\log2<7/10$ and
$e^v<1/(1-v)$ for $0<v<1$,

$$\frac{\beta}{1-\beta}>\frac{1-u}{u}.$$

The evidence proves by rational comparison

$$\frac{43Rk(1-u)}{2^{117}u}>32,$$
$$\frac{3^{36}+2^{36}}{43}\,
 \frac{43Rk(1-u)}{2^{117}u}>10^{17}.$$

The second follows the exact reconstruction of $Y_i$ in L2051, using
$A_i-H\ge36$. Thus all returned $Y_i>10^{17}$ and $X_i>Y_i$.
Between reversals the 35 ordinary normal exponents equal 1, so
$(3x+1)/2>x$ for $x>1$. Every phase, not just every returned phase, is
therefore above $10^{17}$.

For completeness, all comparisons use 100 terms of

$$\log\frac{1+x}{1-x}
 =2\sum_{j\ge0}\frac{x^{2j+1}}{2j+1},\qquad
0<\text{tail}\le\frac{2x^{201}}{201(1-x^2)},$$

at $x=1/3$ and $x=1/2$. The input word is fixed by the displayed integers;
the evidence additionally locates those integers by an interval-certified
continued fraction. No decimal decides a floor or an inequality.

## Why this is not an integer counterexample

Let $N=3^{36}$, $P=\rho_N(A)$ and $D=2^a-N^k$.
The elementary rotation lemma of L2053 gives $\gcd(D,P)=1$.
An integer source would require $D\mid(B+1)R$.
The rational bracket also proves $\delta>2^{-100}$ and $t>1000$, so

$$D=3^t(2^\delta-1)>2^t\delta/2>2^{899}>(B+1)R.$$

This is impossible. This particular nonintegrality check needs no external
irrationality measure. It refutes the unconditioned rational size repair,
while leaving the integral-source exclusion open.


**Verification record.** Author-recorded proof and exact author checks; no independent review.
