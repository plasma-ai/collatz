---
name: theory/g0_cycles/unit_support/L7853_cubic_character_rank/_proof
desc: |
  Self-contained author proof with its exact scope and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7853_cubic_character_rank/_proof

***

Let $P$ be the finite prime support and
$L=\mathbb Q(\zeta,p^{1/3}:p\in P)$. Its automorphisms fixing $\zeta$
give all independent rotations of the prime radicals. To see this without
assuming a degree formula, the extension is Galois and its group embeds in
$\mathbb F_3^P$. If this subgroup were proper, a nonzero annihilating character
would make a positive radical monomial $\eta=\prod p^{a_p/3}$ belong to
$\mathbb Q(\zeta)$. Some valuation has denominator $3$, so the degree of
$\eta$ over $\mathbb Q$ is divisible by $3$: a prime above that rational
prime has ramification index divisible by $3$. Its cubic equation gives degree
exactly $3$, impossible in a quadratic field. Thus all rotations occur.

Set $s_i=(A_i/B_i)^{1/3}\in(0,1)$. On this automorphism group the
logarithmic absolute values of $u_{i,j}$ are translates of

\[
 f_i(t)=\tfrac13\log B_i+\log|1-s_i\zeta^t|.
\]

The convergent series for the logarithm shows that each nonzero Fourier
coefficient, for $b=1,2$, equals

\[
 -\frac32\left(
 \sum_{h\ge1,\ h\equiv b\ (3)}\frac{s_i^h}{h}
 +\sum_{h\ge1,\ h\equiv-b\ (3)}\frac{s_i^h}{h}\right)<0.
\]

Taking logarithms of ratios removes the constant term. Their translates span
the two-dimensional real nonconstant character space on the line of $v_i$.
Different lines give disjoint characters, so the $2k$ displayed generators
are linearly independent in logarithmic space. They generate $H$ modulo its
finite torsion, which proves rank $2k$.

For the general symmetry assertion, work additively modulo torsion and then
over $\mathbb Q$. For a solution with coordinate vectors $a,b$, the pair span
contains $(a,b)$, $(b,a)$, $(-a,b-a)$ and $(a-b,-b)$, with their swaps.
Adding the first and fourth gives $(2a-b,0)$; the swapped versions give
$(2b-a,0)$. Their rational span contains $(a,0),(b,0)$ and also
$(0,a),(0,b)$. Consequently the pair span is exactly the product of both
coordinate spans, of rank $2R$.

The cubic Siegel relation follows by eliminating the two radicals from three
factors. Its coefficients are roots of unity, and its six solutions contain
all factor ratios up to those roots. Thus their coordinate group has rank
$2k$, and the symmetry argument gives pair rank $4k$.

For integer neighbor pairs the product of the three factors is $1$, giving
the matching upper bound of two on each factor rank. The same Fourier proof
also shows that a genuinely mixed exponent label from several disjoint
character lines cannot be an element of any one of the cubic edge fields.
