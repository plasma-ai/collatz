---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/immunity
desc: "Exact ordinary zero-sum immunity, a lower all-phase gcd divisor, and a single-drop exclusion conditional on the published logarithmic bound."
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:54:05Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/immunity

***

This page uses the ordinary zero-sum value ideal, not the annular ideal.
[[theory/g0_cycles/L2299_annular_content_gap/_index|They can differ]].
The algebra below is author-recorded. The all-period single-drop
exclusion explicitly retains a published logarithmic premise whose
proof has not been independently verified here.

## The exact strength of a zero-sum selector

Let $x_i=n_i/d$ be a reduced positive literal rational 3x+1 cycle,
$\min x_i>1$, and set

$$
D=2^E-3^K,\quad h=\gcd_i(a_i-1)>0,\quad
M=2^h-1,\quad G=\gcd_i(n_i+d).
$$

The [[research/g0_cycles/dyadic_hole_lifting/affine_lattice|ordinary gcd
criterion]] gives
$Q=\operatorname{strip}_{2,3}(\gcd_i(n_i-n_0))
=\operatorname{strip}_{2,3}(G)$ and exact minimum norm $Q/d$ over
all nonzero zero-sum integer combinations. Exponent one occurs because
otherwise every row strictly decreases a state above one. It gives
the equality of the two stripped gcds. An all-one exponent word cannot
close above one, so $h>0$.

For $y_i=n_i+d$, the literal rows give

$$
2^{a_i}y_{i+1}=3y_i+d(2^{a_i}-2).
$$

Since $2^{a_i}\equiv2\pmod M$, multiplication around the cycle
gives $Dy_i\equiv0\pmod M$. Therefore

$$
\frac{M}{\gcd(M,D)}\mid G.
$$

Reducedness gives $\gcd(G,d)=1$, and the displayed rows imply
$G\mid2M$. If $\gcd(M,D)=1$, evenness forces $G=2M$; if also
$h$ is odd, $M$ is prime to six and $Q=M$.
These statements are divisibilities, not strict bounds against $d$.

An integer cycle has $d=1$ and no nonzero zero-sum certificate.
A proper rational immune cycle is one with $1<d\le Q$.
Consequently existence of a strict certificate among all zero-sum
combinations on every nontrivial positive rational cycle is exactly
the conjunction of L526 and absence of proper rational immune cycles.
For a smaller family, existence implies both assertions; the converse
need not hold. This stronger sufficient condition remains a possible
research route, but its extra arithmetic obligation must be stated.

## Single-drop words

For the word $(1^{K-1},1+e)$, $K\ge2$, put $M=2^e-1$ and
$g=\gcd(D,M)$. Direct iteration gives

$$
x_0+1=\frac{2^KM}{D},\qquad d=D/g,\qquad G=2M/g.
$$

Thus immunity requires $0<D\le M$. For fixed $K$,
$D-M=2^e(2^K-1)-3^K+1$ strictly increases with $e$.
It suffices to check the least positive $D$. Exact integer arithmetic
does so for $K=2,\ldots,127$ and gives $D>M$ throughout.

Suppose $D\le M$ in the remaining range. Then $E=K+e<2K$:
otherwise $2^E-2^{E-K}\ge4^K-2^K>3^K$. Also

$$
0<\Lambda=E\log2-K\log3<2^{1-K}.
$$

Indeed $D/2^E\le(2^e-1)/2^{K+e}<2^{-K}$ and
$-\log(1-t)<2t$ for $0<t\le1/4$.

The [[../library/rhin_1987_pade_effective_measures/proposition|published
all-height bound]] states $|u_0+u_1\log2+u_2\log3|\ge H^{-13.3}$
for $H=\max(|u_1|,|u_2|)\ge2$. Consuming it at exactly that
source qualification gives $\Lambda\ge E^{-13.3}>(2K)^{-14}$.
For every $K\ge128$,

$$
2^{K-1}>(2K)^{14}.
$$

The base is $2^{127}>256^{14}$, and the ratio induction uses
$(1+1/K)^{14}<1/(1-14/K)<2$ for $K\ge128$.
This contradicts the upper bound for $\Lambda$.
Thus the single-drop family is not immune, conditional on the stated
published premise. The source's unprinted asymptotic threshold and
its stronger exponent are not used. No independent verification of
the source proof is claimed.

## Limits of finite evidence

The replay checks the gcd identities on W1, W2 and five explicit
proper rational comparisons with denominators 13, 47, 499, 1631 and
1909. Every one already has a pair certificate. The complete bounded
word test is limited to periods 2 through 9. No finite orbit exploration
with a row or state cutoff is used as a complete census or an absence
premise. In particular, the near-cell $(K,E)=(665,1054)$ has
$2^{1054}<3^{665}$ and cannot be a positive-cycle test.

The multi-drop immunity question remains open. Neither a qualifying
proper rational immune cycle nor a uniform strict denominator bound
is supplied here.
