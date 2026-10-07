---
name: ceccherini_grigorchuk_delaharpe_1999_amenability
title: "Ceccherini-Silberstein–Grigorchuk–de la Harpe (1999): amenability"
desc: |
  Ceccherini-Silberstein–Grigorchuk–de la Harpe (1999): amenability of
  set-theoretical pseudogroups of partial bijections. Theorem 7, the Tarski
  alternative (invariant mean or paradoxical decomposition, exactly one),
  and Theorem 25 (invariant mean iff the Følner condition), read in the
  arXiv post of the Steklov paper. Tier-0 context on L526's
  tight_groupoid_localization lead, whose object must first be closed into
  a pseudogroup; no claim consumes it.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:52:13Z
updated: 2026-10-07T09:21:42Z
---

# Ceccherini-Silberstein–Grigorchuk–de la Harpe (1999): amenability

[[_index|..]]

[[ceccherini_grigorchuk_delaharpe_1999_amenability/ceccherini_grigorchuk_delaharpe_1999_amenability.pdf|ceccherini_grigorchuk_delaharpe_1999_amenability.pdf]]: ...

[[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_25|theorem_25]]: Theorem 25 (arXiv page 15): a pseudogroup of transformations is amenable
if and only if it satisfies the Følner condition of Definition 23 -- for
every finite R in G and epsilon > 0 a finite non-empty F in X with
|boundary_R F| < epsilon |F|.

[[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_7|theorem_7]]: Theorem 7, the Tarski alternative (arXiv page 5): for a pseudogroup G of
transformations of a set X, exactly one holds -- G is amenable (has a
G-invariant mean on X) or X has a paradoxical G-decomposition; and the
version normalized on a non-empty subset A.

***

## Source and access

Tullio Ceccherini-Silberstein, Rostislav I. Grigorchuk, and Pierre de la Harpe,
*Amenability and paradoxical decompositions for pseudogroups and for discrete
metric spaces*, Proceedings of the Steklov Institute of Mathematics **224**
(1999), 57–97, as the paper's own footnote and the arXiv journal reference give
it; a Crossref search returned no DOI, and the Russian original in Trudy
Matematicheskogo Instituta imeni V. A. Steklova 224 was not located, so its
pagination is omitted. The inspected copy is the arXiv post
(`https://arxiv.org/pdf/1603.04212v1`, stamped "arXiv:1603.04212v1 [math.GR] 14
Mar 2016", dated March 15, 2016 on its first page). Held as
[ceccherini_grigorchuk_delaharpe_1999_amenability.pdf](ceccherini_grigorchuk_delaharpe_1999_amenability.pdf):
504,375 bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:1603.04212), every other right reserved. It has 52 pages with a reliable
text layer; the statements below were read on the page images, and page numbers
are the arXiv copy's. Its footnote 1 (page 2) states: "This post on arXiv is the
published version (Proc. Steklov Inst. Math. 224 (1999), 57–97) with the
following changes: (i) the caution following Definition 28, (ii) the addition of
a missing hypothesis in Proposition 38 (we are grateful to Volker Diekert for
having pointed out this omission to us), (iii) the updating of some references,
and (iv) the correction of a few minor typos. Moreover, we have collected
comments on several items in a new Chapter VI, after the first list of
references." None of the changed items is consumed. The Steklov print was not
inspected. The pages read carry no printed usage notice.

## Digest and reading status

The paper is an exposition of amenability and paradoxical decompositions
for groups, group actions and metric spaces, organized around
set-theoretical pseudogroups (Chapter II), then specialized to the
pseudogroup of bounded perturbations of the identity on a locally finite
metric space (Chapter III; the abstract, page 1, lists the negation of
Gromov's doubling condition, isoperimetric conditions and Kesten's
spectral condition for related simple random walks among the conditions
equivalent to amenability in that setting),
Tarski numbers of group actions (Chapter IV) and supramenability
(Chapter V); Chapter VI collects later comments. The items are numbered
consecutively through the paper.

Definition 1 (pages 2–3): a pseudogroup G of transformations of a set X
is a set of bijections gamma: S -> T between subsets of X that contains
the identity of X, is closed under inverses, under the composition
delta gamma: S -> U when gamma: S -> T and delta: T -> U are in G, under
restriction gamma|S' to any subset S' of the domain, and under finite
gluing (a bijection whose restrictions to the pieces of a finite
partition of its domain lie in G lies in G); alpha(gamma) and
omega(gamma) denote domain and range. Example 2 (page 3) records that
any group action generates a pseudogroup, that piecewise isometries of a
metric space form one, and (iv) that restricting G to the elements with
domain and range inside a subset A gives a pseudogroup G_(A) on A.
Definition 4 (page 4): a G-invariant mean on X is a map
mu: P(X) -> [0, 1] that is finitely additive, invariant --
mu(omega(gamma)) = mu(alpha(gamma)) for all gamma in G -- and normalized
by mu(X) = 1, with the variant normalized on a subset A; G is amenable if
such a mean exists. Definition 5 (page 4): a paradoxical G-decomposition
of X is a partition X = X_1 ⊔ X_2 with gamma_j in G, alpha(gamma_j) = X_j
and omega(gamma_j) = X for j = 1, 2; (G, X) is paradoxical if it has one.
Remark 6 (page 4): (i) no paradoxical decomposition exists when G is
amenable, since 1 = mu(X) = mu(X_1) + mu(X_2) = 2 is impossible; (ii)
amenability passes to sub-pseudogroups and paradoxicality to
super-pseudogroups.
[[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_7|Theorem
7, the Tarski alternative]] (page 5): for a pseudogroup G of
transformations of X exactly one holds, G is amenable or X has a
paradoxical G-decomposition; and for a non-empty A in X exactly one
holds, a G-invariant mean on X normalized on A exists or A has a
paradoxical G_(A)-decomposition. The paper attributes the theorem to
Tarski, points to a Hahn–Banach proof written up in [HS1], and derives
the first statement from Theorems 25 and 32 through its Hall–Rado
theorem (Theorem 35), sketching the second on page 5. Definition 23
(page 15): for a subset R of G and a subset A of X the R-boundary is the
set of x outside A with rho(x) in A for some rho in R or its inverses with
x in alpha(rho); (G, X) satisfies the Følner condition if for any finite R
in G and any epsilon > 0 there is a finite non-empty F in X with
|boundary_R F| < epsilon |F|.
[[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_25|Theorem
25]] (page 15): a pseudogroup of transformations is amenable exactly when
it satisfies the Følner condition; Item 26 (pages 16–17) proves the
Følner-to-mean direction by a weak-star cluster point of the counting
means mu_F, and Item 36 (page 21) the converse through Theorem 32 and
the metric d_R. The remaining chapters were not read.

The corpus cites the paper on one research page, as tier-0 literature
context, and no claim consumes it.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/tight_groupoid_localization/_index|L526's
tight_groupoid_localization lead]] cites Theorems 7 and 25 as the
amenability layer of its localization proposal: the Følner condition is
equivalent to an invariant mean, and the Tarski alternative holds --
invariant mean or paradoxical decomposition, never both, never neither --
so that "amenable or paradoxical" is well-posed for what it calls the
Collatz pseudogroup, the inverse monoid generated by the forward and
inverse Collatz germs with residue-class domains; its twin-fence
argument that the end-swap n -> −n makes the verdict sign-blind is the
lead's own. One hypothesis placement to carry: both theorems are stated
for pseudogroups in the sense of Definition 1, closed under restriction
to arbitrary subsets of a domain and under finite gluing, and a mean
invariant in the sense of Definition 4 is invariant on every subset of
every domain, so a consumer must pass from the germ monoid to the
pseudogroup it generates, as Example 2 does for group actions, before
either theorem applies; the lead does not state that step.

**Read status: claims checked.** Definition 1 (pages 2–3), Definitions 4
and 5 with Remark 6 (page 4), Theorem 7 with the paragraph locating its
proof (page 5), Definition 23 and Theorem 25 (page 15) and the openings
of the proof items 26 (page 16) and 36 (page 21) were read clause by
clause on the page images of the arXiv copy. No proof is verified:
Theorems 32 and 35, the rest of Chapter III and Chapters IV–VI were not
read, and the Steklov print is unread. The lead's paraphrase of the two
theorems agrees with the print; the pseudogroup closure noted above is a
placement of hypotheses, not a discrepancy.

**Thompson's group F (note of 2026-10-06).** Section II.4 of the held
copy, on Tarski numbers of paradoxical group actions, in the paragraph on
how the Tarski number behaves under extensions and HNN-constructions
(page 13), recalls that Thompson's group F has no
non-abelian free subgroups, is an HNN-extension of itself, is
inner-amenable and is not supramenable, and states that "one does not
know whether F is amenable or not" (page 13, quotation). The sentence was
read on the page image; Chapter VI, the post's later comments, was not
read and may revisit it. An unrefereed 2026 release preprint, carded at
[[openai_2026_thompsons_group_f_nonamenable/_index|OpenAI (2026): Thompson's group F is nonamenable]],
claims that F is not amenable
([[openai_2026_thompsons_group_f_nonamenable/theorem_1_1|its Theorem 1.1]];
claims checked there, proof not verified). If that theorem holds, the
question this page records as open is settled on the paradoxical side of
Theorem 7's alternative, and the certificate is a uniform violation of
the Følner condition of Definition 23 in the group-action case -- one
fixed finite set and a positive lower bound on the relative boundary of
every finite set -- rather than a free subgroup, which F lacks as this
page itself recalls. Nothing extracted here changes: Theorems 7 and 25
are statements about pseudogroups in general, and the corpus consumes
neither on a claim.

## Extracted results

- [[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_7|Theorem 7: the Tarski alternative for pseudogroups]].
- [[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_25|Theorem 25: amenability is equivalent to the Følner condition]].
