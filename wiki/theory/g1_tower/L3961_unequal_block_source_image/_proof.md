---
name: theory/g1_tower/L3961_unequal_block_source_image/_proof
desc: "Unequal complete block contacts have the exact convex dyadic source image."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# theory/g1_tower/L3961_unequal_block_source_image/_proof

***

All local calculations are over $\mathbb Z_2$. The series $F(1)$
converges because $w_k\to\infty$. Put

$$
C_{r,i}=\sum_{k=s_r}^{s_{r+1}-1}a_{k-i},\qquad
U_i=1,\qquad V_i=-\sum_{k=0}^{p-i}a_k\quad(0\le i\le m).
$$

The first term of each contact entry has uniquely smallest valuation,
so $\nu_2(C_{r,i})=w_{s_r-i}$. Strict convexity makes the equally
ordered matching uniquely least in each square minor: exchanging an
inverted pair strictly decreases the sum of valuations. Increasing
every selected column decreases that sum. Therefore the least maximal
contact minor uses columns $2,\ldots,m$ and has valuation

$$
d_C=\sum_{r=1}^{m-1}w_{s_r-r-1}.
$$

This proves contact rank $m-1$. Empty determinants equal one.
Replace column $i$ by column $i$ minus column $i-1$, from right to left.
Expansion in $U$ leaves the row $a_{s_1-i}$ and the differences
$a_{s_r-i}-a_{s_{r+1}-i}$, $1\le i\le m$. Cumulative row operations give

$$
\det[C;U;V]=\pm\det(a_{s_r-i})_{1\le r,i\le m}.
$$

Its valuation is $d_E=\sum_{r=1}^m w_{s_r-r}$ by the same strict
matching argument. L3221 now gives evaluated image index $2^{d_E-d_C}$.

The source still has to be identified. Solve the contacts in columns
$2,\ldots,m$ with $b_0,b_1$ free. Replacing a pivot column by column
zero or one strictly increases every minimizing exponent sum, so
Cramer's rule gives even integral solved coordinates. The solutions
$(b_0,b_1)=(1,0),(0,1)$ are a basis of the full integral kernel and
each has odd $U$.

All coefficients from $p+1$ through $s_m-1$ cancel in their complete
interval sums. For the $b_1=1$ vector, border the contact equations on
columns $1,\ldots,m$ by the row $(a_{k-i})$, $k\ge s_m$. The least
bordered determinant exponent is

$$
\sum_{r=1}^{m-1}w_{s_r-r}+w_{k-m}.
$$

After subtracting $d_C$, its first value at $k=s_m$ has valuation
$P=d_E-d_C$; all later values have strictly larger valuation. Hence
$UF(1)+V$ has exact valuation $P$. For the $b_0=1$ vector use columns
$0,2,\ldots,m$. Its first matched exponent increases by
$w_{s_1}-w_{s_1-1}>0$, so its value has strictly greater valuation.

Thus the entire image lies in the actual-source congruence, and its
values generate $2^P\mathbb Z_2$. The congruence has index $2^P$,
equal to the computed image index, proving equality. None of these
steps uses equal interval lengths. The argument proves no real height
bound and does not grant convexity to arbitrary shallow H1 stretches.
