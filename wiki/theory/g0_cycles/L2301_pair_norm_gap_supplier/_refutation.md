---
name: theory/g0_cycles/L2301_pair_norm_gap_supplier/_refutation
desc: "Exact reconstruction of the pair-gap counterexample and the scope of the surviving larger-family selectors."
tags: []
sources: []
created: 2026-10-27T03:35:00Z
updated: 2026-10-27T03:35:00Z
---

# theory/g0_cycles/L2301_pair_norm_gap_supplier/_refutation

***

This refutes [[theory/g0_cycles/L2301_pair_norm_gap_supplier/_index|L2301]]
at author scope. The exact input is the run-length word P in
`evidence/assets/pair_gap_word.json`. It was found by exchanging and
redistributing exponents of a near-critical word while keeping period 306
and total exponent 485. The replay does not depend on that search.

## Exact closed source

For the expanded word $(a_0,\ldots,a_{305})$, put $C_0=E_0=0$ and

$$
C_{i+1}=3C_i+2^{E_i},\qquad E_{i+1}=E_i+a_i,
\qquad x_0=\frac{C_{306}}{2^{485}-3^{306}}.
$$

Iterate $x_{i+1}=(3x_i+1)/2^{a_i}$. The exact checker verifies positivity,
odd numerators and denominators, $v_2(3x_i+1)=a_i$, closure, and 306
distinct states. In particular, this is one primitive literal rational
cycle, not independent congruences or an arbitrarily assigned annulus.
Its minimum lies in $(1735,1736)$. Each state has the same reduced
476-bit denominator $d$, prime to six. Write $x_i=n_i/d$.

## Complete pair family

For all $\binom{306}{2}=46665$ pairs, form

$$
A_{ij}=\operatorname{strip}_{2,3}(n_i-n_j)>0.
$$

Their exact norms are $A_{ij}/d$. This formula remains valid even if a
particular difference numerator shares a factor with $d$: such a common
factor cancels in numerator and denominator without changing the ratio.
Deduplicate the integers $A_{ij}$, sort them, and test every adjacent
distinct gap. The smallest norm is in $(6.438,6.439)$. The smallest
adjacent gap is in $(2.739,2.740)$, attained by the norms of the pairs
$(2,4)$ and $(0,14)$ in that order. Every difference between two
nonadjacent distinct norms is a sum of adjacent positive gaps, so this
tests the whole quantified gap family.

All original pairs are nonzero and nonstrict, and all distinct norm gaps
exceed two. This contradicts both alternatives of L2301.

## What is not refuted

The statement does not include canonical annular triangles, arbitrary
integer combinations, or the bounded pair-plus-triangle family. Nor does
failure of a size-gap condition imply that every actual aligned-unit
combination is nonstrict: additional powers of two and three can divide
a much larger sum or difference. These are distinct sufficient selectors.
The broader questions stay on the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|whole-target sketch]].

P passes neither original single-member test: the replay checks that all
4728720 canonical annular triangles are also nonzero and nonstrict. The
smallest canonical norm lies in $(1.519,1.520)$. Two specified canonical
triangles nevertheless have distinct norms less than $1/250$ apart, and
the primitive bounded vector $-6e_0-e_1+15e_5-8e_{10}$ has norm below
$941/1000$. Their exact labels, coefficients and constructions are on the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/cyclic_blocks|cyclic-block page]]
and in the same replay. These are direct first tests of both retained
repairs on the actual counterexample.

The four literal integer controls retain all their nonzero integer
values. Their pair norms are odd positive integers, so distinct pair
norms are separated by at least two. The strict inequality in L2301
does not exclude them by equality at the boundary.

The additional finite block tests in the same replay support the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/cyclic_blocks|block-coupling analysis]];
they are not extra premises needed for this refutation. No independent
review, Lean construction, or resolution of L526 is claimed.
