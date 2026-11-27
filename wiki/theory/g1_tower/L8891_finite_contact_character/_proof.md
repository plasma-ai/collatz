---
name: theory/g1_tower/L8891_finite_contact_character/_proof
title: "Proof: A finite determinant precision for the residual character"
desc: "An evaluated rank-two integer family determines a nonzero dyadic residual character from an explicitly bounded finite prefix."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: A finite determinant precision for the residual character

***

Use $v_2(0)=+\infty$. Rank two implies that $\alpha$ and $\beta$
are finite. The coefficients $a_i$ are all divisible by $2^\alpha$,
so every determinant is, and $\beta-\alpha\ge0$.

Put $r_i=a_i\eta-b_i$. If every $r_i$ were zero then every
determinant would be zero, contrary to rank two. Thus
$c=\min_i v_2(r_i)<\infty$. The exact identity

$$
 a_i b_j-a_j b_i=a_j r_i-a_i r_j
$$

makes every determinant divisible by $2^{\alpha+c}$. Taking the
minimum gives $c\le\beta-\alpha$.

Let $k=\beta-\alpha+1$. Replacing $\eta$ by its residue modulo
$2^k$ preserves each $r_i$ modulo $2^k$. At least one $r_i$ has
valuation $c<k$, so the same finite residues determine the minimum
and, after division by $2^c$, every value modulo two. On the integer
span all residuals remain divisible by $2^c$; at least one generator
has quotient odd. This is the claimed nonzero character.

For a complete source and degree-$L$ contacts, take
$a_i=3^L A_i(2/3)$ and $b_i=3^L B_i(2/3)$. A finite source
prefix computes the needed bank bits because its coefficients are
integers and $v_2(2/3)=1$.

The character kernel has index two in the integer span and full
rational rank. When $\eta=-x_0$ for an ordinary integer, the exact
root kernel $a x_0+b=0$ instead has rational corank one. These two
kernels must not be identified. Neither existence of this character
nor its finite computability prices a vector in its odd coset.

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
