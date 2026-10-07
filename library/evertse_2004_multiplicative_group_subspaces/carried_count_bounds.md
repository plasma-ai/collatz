---
name: evertse_2004_multiplicative_group_subspaces/carried_count_bounds
title: "Introduction, pages 2–3: the carried count bounds"
desc: |
  The introduction's restatements as printed in arXiv v1: the nondegeneracy
  definition (1.3) with its {1, ..., r} index set, the ESS count
  e^{(6n)^{3n}(r+1)}, Rémond's 2^{n^{4n^2}(r+1)}, and the GSTE lower bound
  e^{2 r^{1/2} (log r)^{-1/2}} that rules out a group-independent bound.
tags: []
sources: []
created: 2026-09-09T15:15:07Z
updated: 2026-10-07T19:29:42Z
---

# Introduction, pages 2–3: the carried count bounds

[[evertse_2004_multiplicative_group_subspaces/_index|Source digest]]

***

## Statement

These are not theorems of this paper. They are its introduction's
restatements of results of Evertse–Schlickewei–Schmidt, Rémond, and
Győry–Stewart–Tijdeman–Evertse, transcribed as printed in the arXiv v1 copy
because L611 consumes them from this carrier.

Setting (pages 1–2): K is a field of characteristic 0 and Γ a subgroup of
(K*)^n of finite rank r (there are u_1, ..., u_r in Γ such that every x in Γ
has x^z = u_1^{z_1} ··· u_r^{z_r} for some z in Z_{>0} and z_1, ..., z_r in
Z; the smallest such r is the rank, and the rank is 0 if all elements of Γ
have finite order). For n ≥ 3 the paper deals with

    (1.2)   a_1 x_1 + ... + a_n x_n = 1   in x = (x_1, ..., x_n) ∈ Γ,

where a = (a_1, ..., a_n) ∈ (K*)^n. As printed: "A solution x of (1.2) is
called non-degenerate if

    (1.3)   Σ_{i∈I} a_i x_i ≠ 0
            for each non-empty subset I of {1, . . . , r}."

The index set is printed as {1, ..., r}. The sum has n terms, and the Annals
primary prints {1, ..., n}; this is the seam L611 discloses.

Page 2, as printed: "Schlickewei, Schmidt and the author [6] showed that
equation (1.2) has at most e^{(6n)^{3n}(r+1)} non-degenerate solutions. Their
proof was based on a version of the quantitative Subspace Theorem, i.e., on
the Thue-Siegel-Roth-Schmidt method. Recently, by a very different approach
based on a method of Vojta and Faltings, Rémond [8] proved a general
quantitative result for subvarieties of tori, which includes as a special
case that for n ≥ 3 equation (1.2) has at most 2^{n^{4n^2}(r+1)}
non-degenerate solutions."

Page 3, as printed: "Two tuples a, b ∈ (K*)^n are called Γ-equivalent if
b = u·a for some u ∈ Γ. Győry, Stewart, Tijdeman and the author [5] showed
that for every sufficiently large r, there are a subgroup Γ of (Q*)^n of rank
r, and infinitely many Γ-equivalence classes of tuples
a = (a_1, ..., a_n) ∈ (Q*)^n, such that equation (1.2) has at least
e^{2r^{1/2}(log r)^{-1/2}} non-degenerate solutions. This shows that in
contrast to the case n = 2, for n ≥ 3 there is no uniform bound C
independent of Γ such that for all tuples a outside finitely many
Γ-equivalence classes the number of non-degenerate solutions of (1.2) is at
most C."

The references as printed on page 11: [5] J.-H. Evertse, K. Győry,
C.L. Stewart, R. Tijdeman, S-unit equations in two unknowns, Invent. Math.
92 (1988), 461–477; [6] J.-H. Evertse, H.P. Schlickewei, W.M. Schmidt,
Linear equations in variables which lie in a multiplicative group, Ann.
Math. 155 (2002), 807-836; [8] G. Rémond, Sur les sous-variétés des tores,
Compos. Math. 134 (2002), 337-366.

## Proof and use

**Read status: claims checked as carrier text; this paper proves none of
them.** The passages were read clause by clause on the page images of arXiv
pages 2–3 and agree with the text layer. The ESS count is held and
claims-checked against its Annals primary on
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|the
ESS card]]; the Rémond and Győry–Stewart–Tijdeman–Evertse statements are
carried here only, their primaries not read on this card.

[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] reconciles
the count formula with the Annals primary, takes its nondegeneracy convention
from the primary because of the (1.3) seam, records the
Győry–Stewart–Tijdeman–Evertse lower bound as the novelty fence that rules out
any bound independent of Γ outside finitely many coefficient classes for
n ≥ 3 (distinct from the Erdős–Stewart–Tijdeman rank lower bound it takes
from the Annals introduction), and names Rémond's bound without importing it,
its primary not being held.
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/smooth_support_exclusion/_index|The
smooth-support lead]] cites the seam in its scope fence.

Cautions for a consumer. The carrier's field is any field of characteristic
0, while the Annals primary normalizes to an algebraically closed field; L611
records the embedding that reconciles them. A consumer cites the count from
the primary and uses this page only for the seam and for the two records
(Rémond's bound, the lower bound) that the primary does not carry. Rémond's
bound is not sharper than the ESS count for (1.2): its exponent
n^{4n^2}(r+1) log 2 exceeds the ESS exponent (6n)^{3n}(r+1) at every n ≥ 3
(at n = 3, about 1.04·10^17 against 1.98·10^11 per unit of r + 1), and the
print presents it only as a different method yielding a general result for
subvarieties of tori.
The version of record in Indagationes Mathematicae was not inspected, so
whether (1.3) is corrected there is unknown.
