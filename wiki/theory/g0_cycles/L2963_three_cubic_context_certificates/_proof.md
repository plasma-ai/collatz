---
name: theory/g0_cycles/L2963_three_cubic_context_certificates/_proof
desc: >-
  Three positive affine cubic certificates on explicit cyclic contexts, with exact fixed divisors, height ceilings and degree-three offset clearings.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:10:49Z
---

# theory/g0_cycles/L2963_three_cubic_context_certificates/_proof

***

Use $N(z)=|z|_\infty|z|_2|z|_3$ with the standard normalized
absolute values. Every nonzero element of $\mathbb Z[1/6]$ has $N(z)\ge1$.
All rows here are $3x_i+c=2^{e_i}x_{i+1}$ from one source, with $m=x_0$.

## Sources and conventions

The first word is the committed $L2171$ fixture at
`wiki/theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json`,
rotated to its minimum. The second is the retained word at
`wiki/research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/assets/modified_cycle.json`,
also rotated to its minimum. The third is
`wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/assets/third_cycle.json`.
The claims of those other pages are not used as premises: the evidence
reconstructs each word's $D,S$, labels, closure and minimum from the input.
Each has $K=306,A=485$, pairwise distinct labels, and first contraction
only at closure. Their minimum intervals are respectively $(1438,1439)$,
$(1487,1488)$ and $(11282,11283)$.

Past words below are ordered chronologically from the oldest row to the
row immediately preceding $m$; future words begin at $m$.

| Source | Past word | Future word |
| --- | --- | --- |
| First | $(2,1,5,2)$ | $(1,1,1,1,1,2,1,1,1,1,2,1,1,1,1,1,1,1,2,1,1,1,1,1,1,1,2,3)$ |
| Second | $(3,1,1,2,2,2,4,4,1,2,4,2)$ | $(1,1,1,1,1,2,1,1,1,1,2)$ |
| Third | $(1,1,2,2,3,2)$ | $(1,1,2,1,2,1,1,1,2,2,1,1,2,1,2,1)$ |

Their past lengths/weights and future lengths/weights are
$(4,10;28,34)$, $(12,28;11,13)$, and $(6,11;16,22)$.
Every label used below lies within the stated context. The row windows
are $[-1,17]$, $[-3,9]$, and $[3,13]$, respectively.

## Literal determinants

For the first context, forward and backward affine substitution gives

$$
Z_0=\det\begin{pmatrix}
9x_6&3x_5&2x_{-1}\\x_9&x_7&m\\x_{17}&x_{15}&x_8
\end{pmatrix}
=-\frac{5c^2(16133587m+18047123c)}{2^{19}}.
$$

For the second it gives

$$
Z_1=\det\begin{pmatrix}
x_1&m&x_{-3}\\x_5&x_4&36x_{-1}\\x_9&x_8&81x_1
\end{pmatrix}
=\frac{c^2(366439m+448295c)}{3072}.
$$

One short elimination for this identity is
$2C_1-3C_2=c(1,1,1)^\mathsf T$ and
$27C_3-256C_2=c(-85,-1364,-2219)^\mathsf T$, yielding
$54Z_1=c^2(855m-2134x_4+1279x_8)$.
For the third context,

$$
Z_2=\det\begin{pmatrix}
2x_{10}&x_8&x_3\\x_{12}&2x_{10}&x_5\\2x_{13}&3x_{10}&x_6
\end{pmatrix}
=\frac{27c^2(2005m+7181c)}{2^{17}}.
$$

These identities hold with a free root and forcing. The evidence performs
symbolic substitution in those exact rows and independently recovers the
affine coefficients from sparse jump cofactors. The raw degree is three;
the six-term coefficient absolute-sum bounds are $28,236,20$.
These matrices interleave actual shifted labels. No assertion that they
are fixed phase-lag evaluation matrices with lags $1,2,3$ is made.

For $c=1$, write $L=(am+b)/d$ using the coefficients in the statement.
Removing $27$ is a two-three unit normalization. Removing the first
factor $-5$ is justified by its displayed global identity: $Z_0/(-5)$
lies in $\mathbb Z[1/2]$ whenever $m,c$ are ordinary integers. No
unrecorded determinant index is discarded. In every case $a,b>0$, so
$L>0$ for $m>0$, independently of knowing a source's denominator.

## Context and exact fixed divisor

For a word $w$ define its weight $E(w)$ and affine translation $S(w)$ by
$S(\varnothing)=0$ and $S(we)=3S(w)+2^{E(w)}$.
If $F$ is the future weight, $E$ the past weight, $f$ the future length
and $p$ the past length, the exact ordinary unit context has residue

$$
r\equiv(2^F-S(\text{future}))3^{-f}\pmod{2^{F+1}},\qquad
r\equiv S(\text{past})2^{-E}\pmod{3^p}.
$$

The modulus is $\Delta=2^{F+1}3^p$. CRT gives:

| Source | $r$ | $\Delta$ | $G$ |
| --- | ---: | ---: | ---: |
| First | $608645248447$ | $2783138807808$ | $1327104=2^{14}3^4$ |
| Second | $5144655295$ | $8707129344$ | $1417176=2^3 3^{11}$ |
| Third | $2281416871$ | $6115295232$ | $46656=2^6 3^6$ |

In all three cases $(ar+b)/d$ and $a\Delta/d$ are integers. Consequently
the full fixed divisor on the entire context class is exactly

$$
G=\gcd\big((ar+b)/d,\ a\Delta/d\big),
$$

not merely a divisor found from sampled representatives. The arithmetic
in the table is checked from the word and integer gcd.

For an ordinary source in the context, $G\mid L$. For the retained
rational sources, the same two-adic and three-adic context equalities
give $v_2(L)\ge v_2(G)$ and $v_3(L)\ge v_3(G)$: their denominator is
coprime to six, and substitution into the class is valid in each local
ring. Hence in either case

$$
0<N(L)\le\frac{am+b}{dG}<1
\quad\hbox{if}\quad 0<m<H:=\frac{dG-b}{a}.
$$

The three $H$ values are those in the statement, approximately
$43125.35$, $11879.51$, and $3050018.98$; each exceeds its retained
rational minimum. The exact norms are computed as rational numbers by
removing only prime factors two and three, approximately
$0.03338380$, $0.12529328$, and $0.00370025$.
This excludes any ordinary positive minimum in the respective context
below $H$. It is a finite context statement; all these ceilings are
below the first ordinary representative $r$ of their contexts.

## Literal clearings and scope

Let the reduced denominator of a rational unit source be $q$.
All its odd labels have that same denominator, and $\gcd(q,6)=1$.
Literal clearing replaces $x_i$ by $qx_i$, $m$ by $qm$, and $c=1$
by $q$. Each displayed raw cubic becomes $q^3 Z_j$, so its norm
becomes $q^3N(Z_j)$ and is at least one whenever nonzero.
The evidence checks this equality on every retained source and checks
ordinary local rows with forcings $1,-1,5,7,19$.

The finite certificates do not select contexts uniformly from arbitrary
closed words, and their real upper thresholds do not bound the maximum
label or the period. They supply tested instances of the joint height
and nonvanishing construction, leaving its uniform supplier open.
