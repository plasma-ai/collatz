---
name: theory/g0_cycles/L2297_lifted_formal_annular_module/_proof
desc: "A fixed-cut annular formal image has an integral lifted basis without any absolute unit-minor hypothesis."
tags: []
sources: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2297_lifted_formal_annular_module/_proof

***

This proves [[theory/g0_cycles/L2297_lifted_formal_annular_module/_index|the stated result]] at author scope.

## An integral basis before taking the image

Put $R=\mathbb Z[1/6]$. The prefix recurrence is

$$
A_0=1,\quad B_0=0,\qquad
A_{i+1}=3A_i/2^{a_i},\quad B_{i+1}=(3B_i+1)/2^{a_i}.
$$

All entries lie in $\mathbb Z[1/2]$. The closed orbit fixes the
literal heights, but $X$ stays free in this recurrence.

If there is more than one height, there are anchors $l_p=1,l_q=2$.
Indeed $(3x+1)/(2^ax)<2$ for $x>1$ and $a\ge1$. An upward traversal
cannot skip the binade immediately below the largest one. Cyclicity
then supplies that binade. If all heights agree, their common value
is one.

In the mixed-height case the vectors

$$
k_j=(2-l_j)e_p+(l_j-1)e_q-e_j\quad(j\ne p,q)
$$

are an integral basis of $K_{\mathbb Z}$. Their free coordinates are
$-e_j$; both anchor coordinates are forced integrally by the two
equations. In the equal-height case use $e_j-e_0$. In either case
this realization of $K_{\mathbb Z}$ is primitive in $\mathbb Z^K$:
the coordinate gcd equals the gcd of the free basis coefficients.

## Lifted image reduction

Clear the two rows of the columns $f(k_j)$ by powers of two to obtain
an integer matrix $T$. Perform integer unimodular column operations
and retain the same operations on the $k_j$. For entries $a,b$ in
a pivot row, choose $sa+tb=g=\gcd(a,b)$. The column replacement

$$
(v,w)\longmapsto (sv+tw,-(b/g)v+(a/g)w)
$$

has determinant one. Repeating it and reducing later pivot entries
gives nonzero independent image columns $h_1,\ldots,h_r$, $r\le2$,
followed by zero columns. They are a basis of the actual integer image
lattice. Undoing the row clearing gives an $R$-basis of $M$. Their
lifts $\widetilde h_j$ form part of a unimodular basis of
$K_{\mathbb Z}$; no determinant in the ambient plane is required to
be a unit.

For integral $c$, write its image in the integer image basis with
coordinates $z_j\in\mathbb Z$. Then
$\widehat c=\sum z_j\widetilde h_j$ is integral and has $f(\widehat c)=f(c)$.
Since the lifts extend to a unimodular basis, their coordinate content
equals $\gcd(z_j)$ in the free coordinates of $K_{\mathbb Z}$, hence
also in the actual $K$ coefficients. Dividing this actual common
factor is legitimate. Evaluation is a linear map, so a nonzero value
stays nonzero and its norm is divided by the factor's two-prime-free
part.

For inputs over $R$, clear unit denominators first. A change of
$R$-basis is invertible over $R$ and preserves the ideal generated
by the coordinates. Thus its nonunit content is basis independent
for this cut. Nothing here bounds the size or support of the lifts.

## Exact limits of the normalization

The word $(1,1,1,1,4)$ has minimum $211/13$. Its four-row matrix
$(1,l,lA,lB)$ has rank three, and its annular image has rank one at
cut zero. The annular image has rank two at each of cuts 1 through 4.
Thus rank is not cut invariant.

The word $(1,1,1,4,1,1,1,1,1,4)$ has minimum $87145/6487$ and
four-row rank four. All 187 nonzero four-column determinants have
two-prime-free numerator divisible by seven, and their gcd is seven.
There is no absolute unit four-minor. Its actual column module still
admits a basis, and the lifted image construction applies.

On W1 the zero block with indices $(4,5,6,7)$ and coefficients
$(-6,11,7,-12)$ has $f=0$ at cut zero but not at cut five. Its
evaluated value remains zero. This separates formal identities from
zeros that require closure. The evidence reconstructs these examples,
the W1/W2 representative contents and all four integer controls.

The construction uses literal rows and actual integer coefficients,
but supplies no strictness theorem specific to $3x+1$. A nonzero
integer value on a control cycle still has norm at least one.
