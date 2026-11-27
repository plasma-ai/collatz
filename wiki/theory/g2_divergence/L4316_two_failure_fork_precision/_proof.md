---
name: theory/g2_divergence/L4316_two_failure_fork_precision/_proof
title: The first internal branch correction with full prefix weights
desc: |
  Neighboring words give a plateau; the first unequal branch adds a scaled pullback of 2z-1, proving exact precision and independence.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# The first internal branch correction with full prefix weights

Use all notation from
[[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315]].
The common word $1^d$ proves $F_0=3^d\lambda(1,-z_0)$.
At the split the even pair is multiplied by three and the odd pair's
deposit cancels, giving $F_1=3\alpha U-\beta V$.

## The plateau

Before $r$ steps, the $a+d$ and $b+d$ words agree. The $b+d+1$
and $c+d+1$ words agree for at least $s-1\ge r+1$ steps.
Within either pair the difference of its affine prefixes is multiplied
by $3^{\text{one count}}/2^j$; all within-pair deposits cancel.
After full alignment,

$$
F_j=3^{o_E(j)}\alpha U-3^{o_O(j)}\beta V.
$$

The second word is the one-place shift of the first reference word.
Its initial bit is one, so $o_E(j)-o_O(j)=1-b_j$. With $o_j=o_E(j)$,
this gives exactly the two formulas in the statement for $1\le j\le r$.
Every nonzero evaluated row has the primitive direction of $F_1$.
The other rows evaluate to zero and are multiples of $F_0$.

## First internal separation

The first differing branch of the even pair is at index $r$. Let
$\epsilon=\operatorname{bit}_{a+d+r}-\operatorname{bit}_{b+d+r}$.
It is $1$ or $-1$. Relative to using $b$'s branch at both positions,
the actual branch at $t=a+d+r$ changes the affine function by

$$
\epsilon\frac{2(P_tZ+R_t)-1}{2}.
$$

Multiplying its coefficient $\alpha$ and the alignment factor
$2^{M+r+1}$ gives precisely $\epsilon\alpha W_t$.
The other pair still shares its reference word, because $s\ge r+2$.
The baseline uses $r+1$ bits of $b$'s word, hence is
$3^{o-1}F_1$ if $q=0$ and $3^oF_0$ if $q=1$. This proves the
complete identity without suppressing either original weight.

The baseline evaluation is either zero or has valuation $L=M+s$.
The correction evaluation is
$\epsilon\alpha2^{M+r}(2z_t-1)$, with exact valuation

$$
(s-r-1)+(M+r)=L-1.
$$

There is no cancellation at that valuation. L4315 makes the leading
coefficient of the new row odd, hence its full content odd. The
primitive precision is therefore exactly $L-1$.

Writing $F_1=(A_1,B_1)$ and $F_{r+1}=(A_2,B_2)$,

$$
\det(F_1,F_{r+1})=A_1F_{r+1}(z_0)-A_2F_1(z_0).
$$

Both leading coefficients are odd. The two terms have unequal
valuations $L-1$ and $L$, so the determinant is nonzero with
valuation $L-1$.

## The two-row lattice and its limits

The two rows lie in the two-adic evaluation lattice
$\{(A,B):Az_0+B\in2^{L-1}\mathbb Z_2\}$. Its index is
$2^{L-1}$, equal to the index determined by their determinant.
Thus their $\mathbb Z_2$ span is exactly that lattice. This equality
does not discard any odd integral index in a height computation.

More generally, if an integer matrix $B$ has two independent columns,
then $B\operatorname{adj}(B)w=\det(B)w$ for every primitive integer
column $w$. The primitive normalizations of unrestricted integer
combinations of its columns therefore contain every primitive integer
direction, up to sign. Free saturation provides no height estimate
for forms selected by this construction.

Subtracting the explicit baseline from the second row leaves a scalar
multiple of the ordinary pullback of $2z_t-1$. That particular
elimination yields no new local form. The uneliminated row can still
improve its odd content or its primitive height; neither is bounded by
the identity. Bounded mixing must use the original rows if its
coefficient budget is to retain its meaning.

## Controls

For an odd integer multiplier $p\ge3$ and signed deposit $\sigma$, the correction is
$2^{M+r}((p-1)P_t,(p-1)R_t-\sigma)$. For odd $\sigma$ its evaluation
has the same valuation $M+r$ before multiplication by $\alpha$.
The first fork's precision is $M+s+v_2(p-1)-1$; the correction's
precision remains $M+s-1$. Thus the quinary first row has a different
shift, and its actual integer lattice is $z=3x+1\equiv1\pmod3$.
The signed cycle retains its vanishing form $Z-4$.
These are algebraic controls, not occurrence or height theorems for
the comparison maps.
