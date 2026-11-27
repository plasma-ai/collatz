---
name: siegel_2026_hydra_map_numen_formalisms
title: "Siegel (2026): Hydra maps and numens over number rings"
desc: |
  Preprint framework for affine branches indexed by ideal residue classes,
  their composition functions and non-Archimedean analysis. Definitions
  5.3 and 5.4 conflict literally; the Collatz example exposes the issue.
  Retained for context, with no analytic theorem imported or proof verified.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-11-04T00:15:10Z
updated: 2026-11-25T08:37:39Z
---

# Siegel (2026): Hydra maps and numens over number rings

[[_index|..]]

[[siegel_2026_hydra_map_numen_formalisms/siegel_2026_hydra_map_numen_formalisms.pdf|siegel_2026_hydra_map_numen_formalisms.pdf]]: ...

***

## Source and access

Maxwell C. Siegel, *The Hydra Map and Numen Formalisms for Collatz-Type
Problems*, [arXiv:2601.17030v4](https://arxiv.org/abs/2601.17030v4),
September 2, 2026, 30 pages. This is a preprint; the author's related
*Non-Archimedean Spectral Theory*,
[Part I](https://doi.org/10.1134/S2070046624020055) (2024) and
[Part II](https://doi.org/10.1134/S2070046625020062) (2025), have journal
publications. Those publication records do not certify the generalizations
in this separate work.

Part I is also [arXiv:2007.15936](https://arxiv.org/abs/2007.15936v4), whose
version 4, of October 28, 2026, postdates the journal publication. It adds a
note and a Corrections section withdrawing Part I's Correspondence Principle
for Divergent Points, the theorem that an integer value of the numen χ_q at
an irrational 2-adic input is a divergent point of T_q: from a backward
orbit of 1 under T_3 it builds an irrational 2-adic z with χ_3(z) = 1,
credited there to Zhongshu Wu. It states that the periodic-point
Correspondence Principle stands, and the paper's own abstract restates that
principle for nonzero rational 2-adic inputs, while the arXiv listing, read
on 2026-11-25, keeps the earlier abstract. The version 4 TeX source was read
for the note, the statements of both principles and the Corrections section;
the rest of the paper, its proofs and its comparison with the journal text
were not read.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/reformulation_quarry_census/_index|The
reformulation census records its own counterexample to the same theorem as
stated]].

The held [author preprint](siegel_2026_hydra_map_numen_formalisms.pdf)
comes from [the versioned PDF](https://arxiv.org/pdf/2601.17030v4).
Its [transcription](siegel_2026_hydra_map_numen_formalisms.md) is a reading
aid converted from the matching arXiv HTML; the PDF governs page locators
and mathematical readings. The [arXiv record](.arxiv/siegel_2026_hydra_map_numen_formalisms.json)
records the version and license. The arXiv version record links
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), observed on
2026-11-04 UTC. The PDF is retained unchanged; the transcription changes
formatting and is not an author-issued edition.

A separate earlier paper, *Functional Equations Associated to Collatz-Type
Maps on Integer Rings of Algebraic Number Fields*,
[arXiv:2111.07882](https://arxiv.org/abs/2111.07882), was withdrawn on
April 16, 2022. Its withdrawal notice identifies an error concerning
quotients of rings of algebraic integers by ideals. The present source has
its own identifier and definitions; the withdrawn work supplies no result
to this digest.

## Framework and scope

In the number-field setting, the construction indexes affine branches
$H_j(z)=r_j(z)+c_j$ by a proper nonzero ideal quotient
$j\in\mathcal O_K/\Lambda$. Here $r_j$ is an invertible
$\mathbb Q$-linear endomorphism of $K$, which need not be
multiplication by a field element. The displayed branch-selection rule is

$$
H(z)=H_{[z]_\Lambda}(z),
\qquad p=|\mathcal O_K/\Lambda|.
$$

The integer $p$ counts branches and need not be prime. The intended
condition that each branch take its assigned coset into $\mathcal O_K$
requires the correction discussed below. Definitions 5.1–5.4 are on
pages 9–10, and the ordinary and shortened Collatz examples are on page 11.

Section 6 constructs the constant term $X_H$ of a finite branch
composition and studies extensions indexed by $p$-adic digit strings.
Its Correspondence Principle, Theorem 6.1, relates rational $p$-adic
inputs to periodic points under additional hypotheses. Section 7 develops
Fourier-analytic objects associated with the construction. These sections
are identified for navigation; their theorems are not imported here.

## Definition conflict in the held edition

Definition 5.3 on page 10 requires $H_j(z)\in\mathcal O_K$ for
every $z\in\mathcal O_K$ and every branch $j$. Definition 5.4(I)
on the same page calls a Hydra integral when

$$
H_j(z)\in\mathcal O_K
\quad\Longleftrightarrow\quad
z\in j+\Lambda
\qquad(z\in\mathcal O_K).
$$

Taken literally, these conditions cannot both hold: a proper ideal has
at least two cosets, so there is an algebraic integer outside any given
branch's coset. Definition 5.3 requires its image under that branch to be
integral, while Definition 5.4 forbids it.

The worked shortened Collatz example in Remark 5.6, page 11, makes the
conflict concrete. It is described as an integral Hydra, but its branch
$H_0(z)=z/2$ has $H_0(1)=1/2\notin\mathbb Z$, contradicting
Definition 5.3 as printed. Requiring integrality only for
$z\in j+\Lambda$ in Definition 5.3 would match that example and the
branch-selection rule. This is an inferred intended correction, not a
correction supplied by the source. It does not establish the subsequent
analytic statements or the Correspondence Principle.

## Reading status and use

**Read status: claims checked for the branch definitions and the Collatz
example; proofs not verified.** Pages 9–11 were checked on the PDF images,
including the incompatible quantifiers above. The introduction was read
for the scope of Sections 6–7; their proofs have not been verified. No
theorem from this preprint is consumed by a corpus claim.

The prospective connection to
[[../wiki/theory/g0_cycles/L6_cycle_algebra_package/_index|the affine
composition formulas in L6]] is the passage from scalar parity branches
to ideal-indexed affine branches. The
[[collatz|Collatz source guide]] places this framework beside
[[kionke_2017_higher_dimensional_collatz/_index|Kionke's lattice dynamics]].
Any use of a later theorem requires resolving the definition conflict and
checking that theorem at its stated scope first.
