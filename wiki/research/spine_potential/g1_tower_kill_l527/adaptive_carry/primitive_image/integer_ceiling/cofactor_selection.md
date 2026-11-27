---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/cofactor_selection
desc: Exact cofactor embedding, reciprocal failures, full-content two-sided windows and the remaining circuit height estimate.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/cofactor_selection

Let $G=(f+Y)/(2-3q)$ and $L_j=2^{j+1}G_j$.
[[theory/g1_tower/L3194_hankel_carry_embedding/_index|L3194 proves the exact embedding]]:
for $n=m+k-1$, $N=n+k$, the signed cofactors of
$C_{ij}=c_{m+i+j}$, $1\le i<k$, give a polynomial of degree at most
$k-1$ in $K_{n,N}$. Its affine image $\Lambda$ satisfies

$$
\det(L_{m+i+j})=2^{(k-1)n}\Lambda,
\qquad D_n(P)=3^mD_{k-1}(P).
$$

The latter is a raw price only. Full image content, not polynomial
content, is divided out. General kernel rows and noncontiguous circuits
are not confined to these consecutive supports.

## Single-impulse and reciprocal repairs

Put $r=m+k-1$. If the only nonzero deposit among
$c_{m+1},\ldots,c_{m+2k-2}$ is $c_r$, then

$$
\det(G_{m+i+j})=(-1)^{k(k-1)/2}G_r(c_r/2)^{k-1}.
$$

The actual deep state occurs once, not $k$ times. Increasing the order
does not repeat its depth contribution.

More generally assume only the past-zero condition
$c_{m+1}=\cdots=c_{r-1}=0$ and $c_r\ne0$. Define

$$
v_0=1,\qquad v_i=-\frac1{c_r}\sum_{\ell=1}^i c_{r+\ell}v_{i-\ell},
\qquad R_k=\sum_{i=0}^{k-1}v_i(2/3)^i.
$$

Then the exact identity is

$$
\det(G_{m+i+j})=(-1)^{k(k-1)/2}(c_r/2)^{k-1}
 \bigl[c_r/2+(G_r-c_r/2)R_k\bigr].
$$

To see it, perform the row operation used in L3194 and reverse the
columns. The bottom $k-1$ rows become a lower-triangular Toeplitz
array with diagonal $c_r$. The vector $(v_0,\ldots,v_{k-1})$ annihilates
these rows and has first coordinate one. Expansion using this vector
gives $(c_r/2)^{k-1}\sum_i v_iG_{r-i}$, with the reversal sign.
The past-zero recurrence gives
$G_{r-i}=(2/3)^i(G_r-c_r/2)$ for $i\ge1$, yielding the formula.

Positivity of deposits does not imply positivity of $R_k$. The retained
burst has $c_{16}=1,c_{17}=2$, giving $R_2=-1/3$. In the increasing
one-even-gap ramp, the past-zero condition forces
$k-1\le d_{\rm previous}<d_{\rm current}$, so all future deposits
used here vanish and $R_k=1$. The one-sided repair adds no new direction
on that family. These statements concern precisely this construction.

## Two-sided windows after the original prefix

The binary-digit ramp is $d_0=4$,
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$,
with one even step per run. At anchors $12,20,40$, take the distinct
orders from
$\{d_{\rm previous}+1,d_{\rm previous}+2,d_{\rm current}+1,
d_{\rm previous}+d_{\rm current}+1\}$.
There are eleven windows. Their primitive slope valuations at prime
three are, grouped by anchor,

$$
(147,147,125,106),\quad(365,365,331,300),\quad(1330,1266,1147).
$$

In the last window $m=1203,k=128$, so the last value is less than $m$.
No direction-independent residual $3^m$ factor survives. The exact
evidence regenerates the full original affine coefficients, joint gcd,
positive-integer roots, and valuations. Four windows have unresolved
valuation at their minimal defining horizon; a separately specified
8000-letter prefix resolves them. Those extra bits are not credited to
the shorter prefix.

## A costly nonzero cofactor versus the whole quotient

For the actual seed $M=63728127$, take $n=68,N=129,H=196$. The
degree-60 kernel has a single image direction; degree 61 already gives
rank two. The first direction is nonzero at the seed and has exact
valuation 194, but its gain in the **complete** quotient norm satisfies

$$
2^{-237}<2^{194}/h(z)<2^{-236}.
$$

The complete exact-bit optimum instead lies between $2^{24}$ and
$2^{25}$. The unusable frontier minimum is the actual root
$(1,-63728128)$, as certified in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/finite_cases|the complete prefix-selection cases]].
Thus nonvanishing and almost maximal observed valuation do not suffice
for this contiguous cofactor. This finite orbit is not an H1 orbit and
does not refute an all-H1 cofinal supplier.

Seven complete degree-cap families are retained: this actual case,
ramp $n=40,60,80$, balanced $n=44$, and burst $n=44,48$.
At the minimal square-cofactor cap each image has rank one, and at every
larger cap it has rank two in these cases. The evidence uses complete
nullspaces for the ranks and complete polygon gauges for costs.
Neither a basis-vector sample nor a raw preimage cost is treated as
the quotient optimum.

[[theory/g1_tower/L3197_weighted_kernel_circuits/_index|The circuit characterization]]
gives the exact replacement domain: all support-minimal dependencies
of the coefficient constraints, then their normalized image convex
hull. The missing theorem must control the useful congruence direction
in that domain, including persistent actual-root capture. This interface
does not itself give the polynomial lower bound needed by the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|whole-target sketch]].
