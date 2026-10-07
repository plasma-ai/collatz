---
name: evertse_gyory_1988_weighted_unit_equations/theorem_1
title: "Theorem 1: a coefficient-uniform count of nondegenerate solutions"
desc: |
  For K finitely generated over Q, Γ a finitely generated subgroup of K^*,
  and nonzero coefficients, the weighted unit equation
  a_1 x_1 + ... + a_n x_n = 1 in Γ^n has at most C_1(n, Γ) nondegenerate
  solutions, C_1 depending only on n and Γ; not explicit for n > 2.
tags: []
sources: []
created: 2026-09-09T15:15:07Z
updated: 2026-10-07T19:28:20Z
---

# Theorem 1: a coefficient-uniform count of nondegenerate solutions

[[evertse_gyory_1988_weighted_unit_equations/_index|Source digest]]

***

## Statement

Setting (§1, pages 330–331): K is a finitely generated extension field of Q,
n ≥ 1 an integer, α_1, ..., α_n elements of K*, and Γ a finitely generated
multiplicative subgroup of K*. A solution (x_1, ..., x_n) of the weighted unit
equation

    α_1 x_1 + ... + α_n x_n = 1   in x_1, ..., x_n ∈ Γ              (1)

is non-degenerate if

    Σ_{j∈J} α_j x_j ≠ 0   for each non-empty subset J of {1, ..., n}  (2)

and degenerate otherwise.

Theorem 1 (page 331): "The number of non-degenerate solutions of (1) is at
most C_1 = C_1(n, Γ), where C_1 is a number depending only on n and Γ."

The paragraph that follows it (page 331): "This is a refinement of a result
of Evertse [2] and van der Poorten and Schlickewei [11] (cf. Lemma 1 in §3
and the Remark made after the lemma) on the finiteness of the number of
non-degenerate solutions of (1). For n = 1, Theorem 1 is trivial. For n = 2,
the solutions of (1) are all non-degenerate. In the case n = 2 an explicit
expression for C_1 has been evaluated by Evertse and Győry [6]. As we
mentioned above, for n > 2 we are not able to make explicit the bound C_1
occurring in Theorem 1." Page 330 calls the bound "not explicitly computable
by our method". Page 332 adds that Theorems 1 to 4 generalize to K any
subfield of C and Γ any subgroup of finite rank of C*, on replacing Lemma 1
of §3 by Laurent's more general version.

## Proof and use

**Read status: claims checked; proof not verified.** The setting and the
statement were read clause by clause on the page images of pages 330–331,
with the paragraph that follows the theorem and the generalization remark on
page 332. The printed proof, in §4 (pages 341–343), shows Theorems 1 and 3
equivalent and deduces Theorem 3 from Lemma 1 and Theorem 4 (page 332), which
§3 (from page 335) proves from Lemma 1 (page 336) and Lemma 2 (page 337);
none of it was checked. The theorem counts: it bounds neither the heights of
the solutions nor the location of any of them, and C_1 is not computable from
the proof for n > 2.

[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] records the
theorem, in the letters F and G, as the coefficient-uniform qualitative
precursor of the explicit Evertse–Schlickewei–Schmidt count
exp((6n)^{3n}(r + 1)) on
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|the
ESS card]], and never substitutes it for that constant; a consumer that needs
a number uses ESS.
[[../wiki/theory/g1_tower/L580_bounded_bank_sunit_exclusion/_proof|L580's proof page]]
cites the paper for the weighted formulation of the 1984 finiteness, which
page 330 attributes to [2], the paper on
[[evertse_1984_sums_of_s_units/theorem_1|the Evertse 1984 card]].

Cautions for a consumer. Γ is finitely generated; finite rank alone is
covered only through the page 332 remark and Laurent's lemma. K is finitely
generated over Q, so of characteristic zero. Condition (2) ranges over every
nonempty J, so each α_j x_j is nonzero, while the full sum is 1 and never
vanishes. The count depends on Γ, and the lower bounds carried on
[[evertse_2004_multiplicative_group_subspaces/carried_count_bounds|the
Evertse 2004 card]] show that dependence cannot be removed: for n ≥ 3 no bound
independent of Γ holds outside finitely many coefficient classes.
