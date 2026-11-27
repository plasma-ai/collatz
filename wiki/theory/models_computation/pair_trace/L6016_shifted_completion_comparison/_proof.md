---
name: theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_proof
desc: "Exact completion increments, gain-aware source bounds, and finite equations prove all-length exclusions on fixed integer progressions."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_proof

***

Use \(T(x)=x/2\) for even \(x\) and \(T(x)=(3x+1)/2\)
for odd \(x\). A head is an actual finite trajectory of one
positive integer. Its clock is \(3^P/2^M\), where \(M\) is its
length and \(P\) its odd count. Empty heads have clock one.

## Monotone completions

At a state \(z\) with accumulated clock \(b\), one step changes
\((z+c)/b\) by

\[
 \frac{1-c}{3b}\quad\hbox{on an odd step},\qquad
 \frac{c}{b}\quad\hbox{on an even step}.                 \tag{1}
\]

Both are nonnegative for \(0\leq c\leq1\). In particular
\(L_h(y)=T^h(y)/A_h(y)\) and
\(J_h(y)=(T^h(y)+1)/A_h(y)\) are nondecreasing.

If a length-\(M\) head from \(y\) reaches \(x_t\) with clock
\(k>A_t\), then for \(h\leq M\)

\[
 F_c(h;y)\leq\frac{x_t+c}{k}
              <\frac{x_t+c}{A_t}=F_c(t;n).              \tag{2}
\]

Consequently either certified crossing
\(L_h(y)\geq L_t(n)\) or \(J_h(y)\geq J_t(n)\)
excludes every improving head from \(y\) of length at least \(h\).
This does not require a coefficient contraction of \(y\).
Heads shorter than \(h\) must still be checked.

The \(c=1,h=0\) inequality without strict improvement gives
\(k(y+1)\leq x+1\) for every head into \(x\). Attainment in
L6008 therefore also gives \(\kappa(x)\leq(x+1)/2\).
If a known head into \(x_t\) has clock \(gA_t\), every maximizing
head has clock at least \(gA_t\), and hence its source obeys

\[
 y\leq L_t/g,\qquad y+1\leq J_t/g.                      \tag{3}
\]

In particular \(g>L_t/n\) places every maximizing source below
\(n\). Formula (3) needs a known head; it does not construct one.

For \(t<S(n)\), so \(A_t\geq1\), any strictly improving source
satisfies
\[
 y<\min(L_t,J_t-1)=L_t-1+1/A_t.                        \tag{4}
\]
For a divergent orbit with finite completion \(L\) and
\(A_t\to\infty\), (1) also gives
\[
 L=n+\sum_{\text{odd }s}\frac1{3A_s}
   =n+1+\sum_{\text{even }s}\frac1{A_s}>n+1.
\]
The last strict inequality uses that a positive integer has only
finitely many consecutive initial odd steps. This conditional
identity is a lower bound on \(L\), not a bound on future carry.

## Transporting a finite exclusion to a whole progression

Fix \(n_0,T,H\), with \(H\geq T\) and \(A_t(n_0)\geq1\)
through \(T\). For each integer offset \(0<d<L_T(n_0)-n_0\),
certify by a time \(h_d\leq H\) either a coefficient contraction
of \(n_0+d\), or a crossing of \(L_T(n_0)\) or \(J_T(n_0)\).
For any fixed integer \(j\geq0\), put \(N=n_0+2^Hj\).
Parity lifting preserves all these finite words and gives

\[
 X_t=x_t+a_t2^Hj,\qquad Z_{d,h}=z_{d,h}+b_{d,h}2^Hj.
                                                               \tag{5}
\]

Both normalized completions increase by the same \(2^Hj\).
Thus the stopping certificates persist. A maximizing improvement
from a larger source must start at one of these \(N+d\).
L6012 excludes a head containing a coefficient contraction;
(2) excludes a head reaching either completion barrier.
For every remaining pair \(h<h_d,t\leq T\) with \(b_{d,h}>a_t\),
endpoint equality forces

\[
 j=\frac{x_t-z_{d,h}}{2^H(b_{d,h}-a_t)}.                 \tag{6}
\]

If no such rational is a nonnegative integer, no larger source
attains an improving clock. If there is no improvement, \(N\)
itself attains the clock. The conclusion covers all inverse
lengths, not only those up to \(H\).

The [evidence](evidence/_index.md) certifies these data:

| \(n_0\) | \(T\) | \(H\) |
| --- | --- | --- |
| 27 | 58 | 58 |
| 31 | 55 | 55 |
| 19567 | 42 | 42 |
| 183067 | 91 | 91 |
| 1065252552699 | 39 | 69 |
| 311291 | 66 | 66 |
| 311295 | 66 | 66 |
| 1827397567 | 432 | 432 |
| 16199998659579 | 44 | 61 |

For the fifth row the offset-four source crosses \(L_{39}\)
at time 69 while its clock is still greater than one. For the
last row it crosses \(L_{44}\) at 61, again before contraction.
When \(H>T\), the additional frozen bits can also fix a later
backbone descent; no infinite noncontracting source is constructed.

## The 39-bit progression

Set \(n_0=1065252552699\), now \(H=39\), and \(N=n_0+2^{39}j\).
The first 39 coefficients are noncontracting. Through time 38,

\[
 R_t=L_t(N)-N\leq R_{38}
       =\frac{1355138702437}{282429536481}<5.             \tag{7}
\]

Only offsets one through four can be larger improving sources.
Offsets one and three contract at time one, and offset two
contracts at time two. Offset four has five initial odd steps,
and

\[
 L_5(N+4)-N=\frac{1183}{243}>R_{38}.                    \tag{8}
\]

All these certificates use at most 39 bits. The 110 remaining
equations (6), with \(t\leq38\), have no nonnegative integer
solution, as checked exactly by the evidence.

At time 39 use the actual word
\[
 v=1111111111111111111101011000100100.
\]
It has length 34, count 25, carry \(C_v=850533952163\), and
source \(z=(N-27)/32\). The full identity
\[
 2^{34}X_{39}-C_v=3^{25}z                              \tag{9}
\]
holds for every fixed \(j\geq0\); \(z\) is a positive integer.
The relative clock is 32 and
\[
 L_{39}(N)=N+\frac{4340294014255}{847288609443}<32N.
\]
Now (3) puts every maximizing source below \(N\).
This proves the whole card's family assertion with only 39
original bits frozen. No later descent of \(N\) is assumed.

## Full guards and controls

The integral source of a word \(v=(M,P,C_v)\) is
\((2^Mx-C_v)/3^P\). Retaining an incoming word
\(a=(h,Q,C_a)\) requires
\[
 3^{P+Q}\mid 2^{h+M}x-3^PC_a-2^hC_v.
\]
Every progression parameter in this proof is fixed throughout
its trajectory. Rational or changing-source realizers cannot
replace the integer gaps or endpoint equations.

For \(qx+1\), (1) becomes
\((1-(q-2)c)/(qb)\) on an odd step and \(c/b\) on an even
step. It is nonnegative for \(0\leq c\leq1/(q-2)\).
Thus the corresponding comparisons also hold for \(5x+1\);
they do not supply a convergence theorem. On the \(3x-1\)
cycle \(5,7,10\), incoming clocks are \((9/8)^r\), so the
finite attained maximum used here is unavailable.
