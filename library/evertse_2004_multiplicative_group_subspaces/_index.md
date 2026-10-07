---
name: evertse_2004_multiplicative_group_subspaces
title: "Evertse (2004): group solutions in a small number of subspaces"
desc: |
  Evertse (2004): outside finitely many coefficient classes, the nondegenerate
  solutions of a_1 x_1 + ... + a_n x_n = 1 in a finite-rank group lie in at
  most 2^n proper subspaces; its introduction is L611's carrier for the ESS
  count, Rémond's bound, and the GSTE lower bound.
tags: []
sources: []
license: reserved
created: 2026-09-09T15:15:07Z
updated: 2026-10-07T19:29:42Z
---

# Evertse (2004): group solutions in a small number of subspaces

[[_index|..]]

[[evertse_2004_multiplicative_group_subspaces/carried_count_bounds|carried_count_bounds]]: The introduction's restatements as printed in arXiv v1: the nondegeneracy
definition (1.3) with its {1, ..., r} index set, the ESS count
e^{(6n)^{3n}(r+1)}, Rémond's 2^{n^{4n^2}(r+1)}, and the GSTE lower bound
e^{2 r^{1/2} (log r)^{-1/2}} that rules out a group-independent bound.

[[evertse_2004_multiplicative_group_subspaces/evertse_2004_multiplicative_group_subspaces.pdf|evertse_2004_multiplicative_group_subspaces.pdf]]: ...

***

## Source and access

Jan-Hendrik Evertse, *Linear equations with unknowns from a multiplicative
group whose solutions lie in a small number of subspaces*, Indagationes
Mathematicae (N.S.) **15** (2004), no. 3, 347–355, DOI
[10.1016/S0019-3577(04)80004-1](https://doi.org/10.1016/S0019-3577(04)80004-1).
The venue, volume, pages and DOI come from the Crossref record and from the
arXiv journal reference "Indag. Math. (NS) 15 (3) (2004), 347-355"; the
version of record was not inspected. Preprint:
[arXiv:math/0312235](https://arxiv.org/abs/math/0312235) [math.NT], version 1
submitted 11 December 2003 and the only arXiv version, listed as "12 pages,
latex file".

The inspected copy is the arXiv v1 PDF
(`https://arxiv.org/pdf/math/0312235v1`; 12 pages),
whose first page carries the stamp "arXiv:math/0312235v1 [math.NT]
11 Dec 2003". Held as
[evertse_2004_multiplicative_group_subspaces.pdf](evertse_2004_multiplicative_group_subspaces.pdf):
172,344 bytes. It is the copy L611's import row and L580's evertse_primary_pass
lead read. The file prints no usage notice; the arXiv listing links arXiv's
assumed-license notice for 1991–2003 submissions, and no license is inferred.
Page numbers below are the arXiv pages 1–12, which are the pages the corpus
cites; the journal pagination 347–355 was not seen.

## Digest and reading status

The paper works over a field K of characteristic 0 with (K*)^n under
coordinatewise multiplication. A subgroup Γ of (K*)^n has finite rank when
there are u_1, ..., u_r in Γ such that every x in Γ satisfies
x^z = u_1^{z_1} ··· u_r^{z_r} for some positive integer z and integers z_i;
the least such r is the rank, 0 when every element has finite order. Two
coefficient tuples a, b in (K*)^n are Γ-equivalent when b = u · a for some u
in Γ. The introduction (pages 1–3) surveys the counts for
(1.2) a_1 x_1 + ... + a_n x_n = 1 in x ∈ Γ: for n = 2, Beukers–Schlickewei's
2^{8(r+2)} and the Győry–Stewart–Tijdeman–Evertse bound of two solutions
outside finitely many Γ-equivalence classes (ineffective; Bérczes bounds the
number of exceptional classes); for n ≥ 3, with non-degeneracy defined by
(1.3), the Evertse–Schlickewei–Schmidt count e^{(6n)^{3n}(r+1)} by the
quantitative Subspace Theorem, Rémond's 2^{n^{4n^2}(r+1)} by the
Vojta–Faltings method, and the Győry–Stewart–Tijdeman–Evertse lower bound
e^{2r^{1/2}(log r)^{-1/2}} attained for infinitely many classes at every
large rank, so that no bound independent of Γ holds outside finitely many
classes; then the subspace counts, Evertse–Győry 1988's 2^{(n+1)!} (stated
here for number fields and Γ = U_S^n, with the remark that the proofs extend
to any K of characteristic 0 and finite-rank Γ), Evertse 1992's (n!)^{2n+2},
and Schlickewei–Viola's C(2n+1, n) − n² − n − 2 for the rank-one groups
{(α_1^z, ..., α_n^z) : z ∈ Z} in which no α_i and no quotient α_i/α_j is a
root of unity. The
paper's Theorem (page 3): for K of characteristic 0, n ≥ 3 and Γ of finite
rank, there are finitely many Γ-equivalence classes C_1, ..., C_t such that
for every coefficient tuple outside them the non-degenerate solutions of
(1.2) lie in the union of not more than 2^n proper linear subspaces of K^n.
§2 (pages 4–5) recalls Laurent's finiteness result as Proposition 2.1 (a
system of polynomial equations in Γ has finitely many non-degenerate
solutions), §3 (pages 5–8) proves the Theorem, and §4 (pages 8–11) gives
an example showing 2^n cannot be replaced by a quantity smaller than n
(Lemmas 4.1–4.2).

The corpus consumes the introduction only, as a carrier for statements proved
elsewhere. [[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's
uniform-count import row]] uses pages 2–3 as the self-citation carrier of the
ESS count, reconciles the formula with the Annals primary, discloses the (1.3)
index-set seam (the carrier prints {1, ..., r} where ESS and the row require
{1, ..., n}), takes its nondegeneracy convention from the primary alone,
records the Győry–Stewart–Tijdeman–Evertse lower bound as its second novelty
fence, and names Rémond's bound without importing it (L611 calls it
sharper; the print does not, and the bound is weaker than the ESS count at
every n ≥ 3, as the carried-count-bounds page shows);
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/_index|L611's
evidence]] and
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/_index|its
keeper harness]] describe the seam the independent pass found. On the research
side,
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass/_index|the
evertse_primary_pass lead]] reads this copy and quotes the ESS count from
page 2;
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/smooth_support_exclusion/_index|the
smooth-support lead]] cites the seam in its scope fence; and
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/cycle_lineage_prior_pass/_index|the
cycle-lineage prior pass]] sweeps the paper as a node of the reverse-citation
graph. The paper's own Theorem has no corpus consumer. The carried statements
are extracted on
[[evertse_2004_multiplicative_group_subspaces/carried_count_bounds|the
carried-count-bounds page]]; the ESS primary is held on
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|its
own card]] and the Evertse–Győry precursor on
[[evertse_gyory_1988_weighted_unit_equations/_index|its card]].

Against the print, all four carried passages match the arXiv copy. Display
(1.3) prints "for each non-empty subset I of {1, . . . , r}", so the seam
L611 discloses is real; the ESS exponent (6n)^{3n}(r+1), Rémond's exponent
n^{4n^2}(r+1), and the lower bound e^{2r^{1/2}(log r)^{-1/2}} for a rank-r
subgroup of (Q*)^n read as L611 states them; the field convention is "a
field of characteristic 0", as L611's remark says. One page detail: L611
places Rémond's bound "on the same page" as the lower bound within pages
2–3; Rémond's sentence is on page 2 and the lower bound on page 3. Whether
the journal version corrects (1.3) is not known.

**Read status: claims checked.** Pages 1–3 were read clause by clause on the
page images and text layer of the arXiv v1 copy: the definition of rank,
displays (1.1)–(1.3), the Evertse–Schlickewei–Schmidt, Rémond and
Győry–Stewart–Tijdeman–Evertse sentences, the subspace-count survey, and the
paper's Theorem. The proof (§§2–3), the example of §4, and the version of
record are not verified. The carried statements are theorems of other papers,
checked here only as the carrier prints them.

## Extracted result

- [[evertse_2004_multiplicative_group_subspaces/carried_count_bounds|Introduction, pages 2–3: the carried count bounds]].
