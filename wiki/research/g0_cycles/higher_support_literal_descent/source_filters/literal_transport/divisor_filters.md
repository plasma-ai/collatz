---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/divisor_filters
desc: "All-cut filters extend aligned cancellation; signed corrections close two further divisor targets, but normalized mass and rational closure are not automatic."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/divisor_filters

The [[theory/g0_cycles/L2541_all_cut_divisor_filter_limits/_index|all-cut identity]]
uses only actual window equations. For $n\mid\gcd(K,A)$, write
$k=K/n,\alpha=A/n$ and

$$
u_t(c)=2^{\sum_{j=0}^{tk-1}a_{c+j}-t\alpha},\quad
S_c=\sum_tu_t(c)x_{c+tk},\quad U_c=\sum_tu_t(c).
$$

The coefficient identity
$u_t(c+1)=u_t(c)2^{a_{c+tk}-a_c}$ gives

$$
2^{a_c}S_{c+1}=3S_c+U_c.
$$

Reindexing t also gives $S_c/U_c=S_{c+k}/U_{c+k}$.
Thus positive mass normalization produces a period-k sequence with
unit forcing, but its edge multiplier is
$2^{a_c}U_{c+1}/U_c$. This need not be a power of two.
For $(1^{12},2,3,7)$ one multiplier is $148/73$; for
$(1^9,4,4,4)$ one is $160/73$. Normalization alone is not literal closure.

A tested repair clears the dyadic coefficients, forms the resulting
integer-coefficient filter S, and decodes
$y=(S-c)/2^t$ with integer c. The interval $0<y<M_{\rm source}$
is finite at each t. Every candidate still needs the complete target
word, exact valuations and closed return. The retained search used
$0\le t\le6$ and succeeded at every cut of three sources:
15 cuts of $(1^{12},2,3,7)$, 12 of $(1^9,4,4,4)$ and 12 of
$(1,2,1,1,2,3,1,1,4,1,2,3)$. The evidence replays these returns
from the exact correction inputs; it does not claim that the first
successful candidate is canonical.

On $(1^9,4,4,4)$,

$$
S=64x_0+8x_4+x_8=\frac{5333}{47},\qquad
\frac{S-83}{8}
=\frac{313x_0-166x_1+8x_4+x_8}{8}=\frac{179}{47}.
$$

The target phases $(179,73,133,223)/47$ have word 3112 and primitive
period four, below the source period twelve. The source conductor is
$223673=47\cdot4759$. The actual source equation
$2x_1-3x_0=1$ supplies the signed correction.

On $w=(1,2,1,1,2,3,1,1,4,1,2,3)$,

$$
S=2x_0+x_6=\frac{3963}{1319},\qquad
\frac{S+11}{8}
=\frac{-31x_0+22x_1+x_6}{8}=\frac{2309}{1319}.
$$

The target phases are $(2309,4123,1711,1613,3079,2639)/1319$,
with word 132122 and primitive period six. The source conductor is
$3662863=1319\cdot2777$. Both examples lower the actual maximum too.
Their dyadic source relations would inherit ordinary integrality
if an ordinary source and the same literal return hypotheses were supplied.
The displayed sources are rational.

## Exact failure and remaining input

For source 121213 every integer-scaled divisor filter is an integer,
and $2x_0+x_3=15$. Nevertheless all six words in the divisor cell
(3,5) have denominator five. L2541 therefore excludes any
$\mathbb Z[1/6]$ combination of these filters and the forcing,
at any correction depth, from closing in that cell. The native
ordinary offset-59 source has the same failure. A rational filter
closure theorem of this scope is false; an ordinary unit-forcing
supplier remains open. In particular an integer filter plus unrestricted
integer correction already reaches any integer seed and adds no
return theorem.

There is also no general restriction to same or divisor count cells.
The coprime word

$$
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5)
$$

has counts (17,27) and conductor five. Its actual phases satisfy
$|x_1-x_{13}|/16=19/5$, which closes on word 113 with phases
$(19,31,49)/5$ and counts (3,5). Formal nonzero affine intertwining
closing after one turn has a same-slope restriction; this general
source-conditioned relation does not fall in that class.
