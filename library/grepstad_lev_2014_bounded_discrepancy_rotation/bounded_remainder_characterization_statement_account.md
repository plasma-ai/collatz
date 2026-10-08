---
name: grepstad_lev_2014_bounded_discrepancy_rotation/bounded_remainder_characterization_statement_account
desc: |
  Corollary 3 of Grepstad–Lev, arXiv:1404.0165v2: the bounded-remainder
  characterization, its rotation and equidecomposition conventions, and
  the unresolved zero-measure endpoint of the printed statement.
tags: []
sources: []
created: 2026-09-14T09:34:37Z
updated: 2026-10-07T10:27:34Z
---

# grepstad_lev_2014_bounded_discrepancy_rotation/bounded_remainder_characterization_statement_account

***

Sigrid Grepstad and Nir Lev, *Sets of bounded discrepancy for multi-dimensional
irrational rotation*, [held primary
PDF](grepstad_lev_2014_bounded_discrepancy_rotation.pdf), arXiv:1404.0165v2
[math.DS]. The first-page margin stamp is dated 22 October 2014; the internal
date is 21 October 2014. The
holding has 39 file pages. Corollary 3 is in §1.3, file page 3, printed page 3,
at the bottom of the page. All page locators below use this preprint. The
inspected file pages 1–3, 6, 7 and 19 have the same printed numbers. No
journal-edition pagination or later version is being substituted.

Read status: **claims checked**, limited to the printed Corollary 3 and the
statement/definition clauses identified below. This is an author-recorded
statement account, not a proof verification or an independent examination.
The zero-measure qualification below remains unresolved.

## Corollary 3 — printed statement

The following transcribes **Corollary 3**, with mathematical typography
rendered in LaTeX:

> A Riemann measurable set $S$ in $\mathbb R^d$ is a bounded remainder set if and
> only if it is equidecomposable to some parallelepiped spanned by vectors in
> $\mathbb Z\alpha + \mathbb Z^d$, using translations by vectors belonging to
> $\mathbb Z\alpha + \mathbb Z^d$.

The definitions below supply the source's meaning of these terms; they are
separate from the quoted statement.

## Rotation, set and measure conventions

In §1.1 (file/printed page 1) the source assumes, and in §2.1 (file/printed
page 6) it names an *irrational vector*, a vector
$\alpha=(\alpha_1,\ldots,\alpha_d)\in\mathbb R^d$ such that
$1,\alpha_1,\ldots,\alpha_d$ are linearly independent over $\mathbb Q$.
The torus is $\mathbb T^d=\mathbb R^d/\mathbb Z^d$; the orbit used in the
source's discrepancy is $x+k\alpha$ on this torus. In expanded notation, the
translation subgroup in Corollary 3 is

$$
\mathbb Z\alpha+\mathbb Z^d
=\{m\alpha+z:m\in\mathbb Z,\ z\in\mathbb Z^d\}.
$$

Section 2.1 (file/printed page 6) defines BRS for a **bounded, measurable set**
$S\subset\mathbb R^d$. Its projection to the torus is counted with
multiplicity:

$$
\chi_S(x)=\sum_{k\in\mathbb Z^d}\mathbf 1_S(x+k),
$$

where $\mathbf 1_S$ is the indicator in $\mathbb R^d$; the periodic function
$\chi_S$ is regarded as a function on $\mathbb T^d$. This is also (1.3) on
file/printed page 2. The source allows sets which are not simple: §2.1 calls
$S$ simple when $\chi_S$ takes only the values $0$ and $1$, but imposes no
simplicity hypothesis in Corollary 3. The quantity $\operatorname{mes}S$ in
the discrepancy is the measure of the Euclidean set $S$, with this same
multiplicity convention for visits to the torus.

The final paragraph of §2.1 (file/printed page 7) defines a bounded set
$S\subset\mathbb R^d$ to be **Riemann measurable** if its boundary has measure
zero, equivalently if $\mathbf 1_S$ is Riemann integrable.

## Bounded-remainder convention

Equation (2.1), §2.1, file/printed page 6, requires a constant $C=C(S,\alpha)$
such that

$$
\left|\sum_{k=0}^{n-1}\chi_S(x+k\alpha)-n\operatorname{mes}S\right|
\le C
\qquad (n=1,2,3,\ldots),\qquad
\text{a.e. }x\in\mathbb T^d.
$$

Thus the constant is independent of $n$ and $x$, and the starting-point
qualification is almost everywhere. The discrepancy is the unnormalized
sum minus $n\operatorname{mes}S$, as in (1.2) on file/printed page 1.
No bound at every starting point is asserted by this definition.

## Parallelepiped and equidecomposition conventions

Immediately after Theorem 1 in §1.2 (file/printed page 2), the source defines a
parallelepiped spanned by $v_1,\ldots,v_d$ as

$$
P=\left\{\sum_{k=1}^{d}t_kv_k:0\le t_k<1\right\},
$$

where $v_1,\ldots,v_d$ are linearly independent vectors in $\mathbb R^d$.
Corollary 3 requires each spanning vector to belong to
$\mathbb Z\alpha+\mathbb Z^d$. The half-open coefficient intervals and linear
independence are part of the printed definition. No parallelepiped construction
is supplied in this account.

The opening paragraph of §1.3 (file/printed page 3), repeated for a group $G$
in §4.1 (file/printed page 19), defines equidecomposability by partitioning
$S$ into **finitely many measurable subsets** and reassembling them by the
allowed motions to form, **up to measure zero**, a partition of the other
set. When the sets belong to a restricted class, the pieces must belong to
that same class. Accordingly, in Corollary 3 the pieces are Riemann measurable,
and each allowed motion is a translation by a vector in
$\mathbb Z\alpha+\mathbb Z^d$. The translated pieces form a partition of the
parallelepiped up to measure zero. Theorem 2 on file/printed page 3 explicitly
confirms the Riemann-measurable-piece and restricted-translation requirements.

## Source dependencies and endpoint qualification

The sentence immediately preceding Corollary 3 identifies its ingredients as
**Theorems 1, 2 and Corollary 2**. Theorem 1 (file/printed page 2) states the
bounded-remainder property of parallelepipeds with spanning vectors in
$\mathbb Z\alpha+\mathbb Z^d$. Theorem 2 (file/printed page 3) concerns two
Riemann measurable BRS of the same measure, and gives an equidecomposition by
Riemann measurable pieces using translations in that group. Corollary 2
(file/printed page 3) gives a bounded-remainder parallelepiped spanned by
vectors in that group, of measure $\gamma$, for a **positive** number
$\gamma=n_0+n_1\alpha_1+\cdots+n_d\alpha_d$ with integers $n_0,\ldots,n_d$. These are source-stated ingredients; their proofs are not
reproduced or verified here. The source's §4, beginning on file/printed page
19, announces the proof of Theorem 2 and its combination with Theorem 1 and
Corollary 2 to yield Corollary 3.

**Zero-measure endpoint.** The quoted Corollary 3 prints no explicit
$\operatorname{mes}S>0$ assumption, whereas the parallelepiped definition
requires $d$ linearly independent spanning vectors and Corollary 2 explicitly
assumes positive $\gamma$. This account records that scope ambiguity; it does
not add a positive-measure hypothesis to the quotation or introduce a
degenerate-parallelepiped convention. The zero-measure endpoint remains
unresolved here.

## Reading coverage and prospective use

The author compared the quoted statement and the displayed definitions with
the held page images: Corollary 3 and its §1.3 context (page 3), the rotation
and discrepancy conventions (§1.1, pages 1–2; §2.1 and (2.1), page 6), the
Riemann-measurable definition (page 7), the parallelepiped definition after
Theorem 1 (page 2), and the equidecomposition definition in §4.1 (page 19).
Theorems 1 and 2 and Corollary 2 were read at statement level for the
source-dependency account above. This coverage does not extend to their
proofs, the parallelepiped construction, or the paper's other characterizations.

The [[../wiki/research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor/_index|L321 missing-floor literature frame]]
names this rotation-discrepancy theory as reference-only and prospective.
The source result supplies a criterion for suitable sets satisfying its own
conventions. An application to $\log_2(3)$ address sets would still have to
identify the relevant set, establish those hypotheses and the permitted
equidecomposition, and connect its discrepancy to the desired drift or floor
quantity. None of those bridges is established here. Higher-scale drift
instruments remain prospective as well.
