---
name: bell_lagarias_2014_genfun_natural_boundaries
title: "Bell–Lagarias (2014): 3x+1 Inverse Orbit Generating Functions Almost Always Have Natural Boundaries"
desc: |
  Bell-Lagarias (2014): 3x+k inverse-orbit generating functions have the unit
  circle as natural boundary for almost all starting points -- the
  analytic-continuation no-go.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-12-09T06:13:11Z
---

# Bell–Lagarias (2014): 3x+1 Inverse Orbit Generating Functions Almost Always Have Natural Boundaries

[[_index|..]]

[[bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface|inverse_orbit_natural_boundary_interface]]: Bell–Lagarias Theorems 1.1–1.4: inverse-orbit rationality, natural
boundaries, exact exceptional-target qualifications, and the missing
bridge to a forward value-set indicator.

***

## Source

The copy read was
`bell_lagarias_2014_genfun_natural_boundaries.pdf`
(179,593 bytes). The arXiv record names arXiv's non-exclusive distribution
license (arXiv:1408.6884), every other right reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

The edition read is [arXiv:1408.6884v1](https://arxiv.org/abs/1408.6884v1).
The first file page identifies Jason P. Bell and Jeffrey C. Lagarias and bears
the arXiv date 28 August 2014; its internal date line reads 22 August 2014,
v4.3. These are two labels within the same edition read. The PDF contains
15 physical file pages. Page references for the copy read use one-based file
pages; the first page visibly carries printed page number 1. The journal
citation below is the existing bibliographic record, not a claim that the
bytes read are the published journal edition.

## Digest and reading status

Jason P. Bell and Jeffrey C. Lagarias, *3x+1 Inverse Orbit Generating Functions
Almost Always Have Natural Boundaries*, arXiv:1408.6884v1 (2014; 15 pp.;
published Acta Arith. 170 (2015) 101-120). The main inverse-orbit statements are
[Theorems 1.1–1.4 and their definitions](inverse_orbit_natural_boundary_interface.md),
read against this edition. Theorem 1.1 characterizes rationality for a
finite set-union of backward orbits. Theorem 1.4 asserts a unit-circle natural
boundary for all but finitely many positive inverse targets for each fixed
integer k congruent to +1 or -1 modulo 6. For k=1, Theorem 1.2 is unconditional
outside the four possible exceptions m=1,2,4,8: those four functions are
rational if the 3x+1 conjecture is true, and all four have a natural boundary
if it is false. For k=-1, Theorem 1.3 gives a natural boundary for every
positive target. This obstruction concerns the specified inverse-orbit
series; the forward-indicator comparison below supplies no application
of these conclusions to a forward orbit.

Consumed directly in the separate Section 7 account:
[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172
(proved, tier 0, author-recorded) states a resolution of this paper's section-7
open problem (Corollary C3) and cites it as its primary source]], with
the novelty scan recorded in L172's _proof.md and tracked by
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|its
prior_art_positioning door]]. Comparison:
[[../wiki/research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/_index|L180's
ap_dichotomy_indicator door]] states a Pólya–Carlson dichotomy at radius exactly
1 for a forward value-set indicator in its paragraph headed "The dichotomy
(proved; _proof.md Remark I)". The
[inverse-orbit interface](inverse_orbit_natural_boundary_interface.md)
distinguishes that indicator from both the inverse sets and the forward
sequence series, and lists the missing hypotheses for any transfer. The
comparison is limited to that paragraph; its proof and AP equivalence are
not assessed here.

## Reading coverage

**Inverse-orbit account:** claims checked, author-recorded — Theorems 1.1–1.4
(file pp. 3–4); the map, integer domains, forward/backward sets and positive
coefficient convention (file pp. 1–3, (1.1), (1.3), (1.5)); the recalled
Pólya–Carlson Theorem 2.2 (file p. 6); and the definition/radius passage for
(7.2) (file p. 14) solely for the object dictionary. These statements were
read and the extraction compared clause by clause against page images.
File p. 5 supplies contextual effectivity and proof-section pointers.
[Detailed coverage and unresolved source/application limits](inverse_orbit_natural_boundary_interface.md)
identify the neighboring material not extracted. No source proof is verified
and no independent statement-fidelity acceptance is asserted.

**Existing Section 7 record:**

Read status: claims checked — the consumed statement is the Section 7 open
problem on the forward-orbit generating functions h_{k,n} (with its easy half,
eventually periodic orbit implies rational h_{k,n}), read directly from the PDF
and quoted verbatim in L172's _proof.md (C3), author-recorded (the novelty
scan in L172's _proof.md records "a direct read of section 7 from the paper
PDF"); the fresh-context refutation review described on L172's card, whose
harness is retained without a report and so is no verification record, flagged
the family scope k == +-1 (mod 6) from the quoted passage, with no reading of
the PDF recorded on its part. Proofs not verified (there is no proof to check
behind an open problem; C3 supplies the missing implication itself).

The [[../wiki/research/models_computation/source_arithmetic_tools/rigidity/type_refinements/limits|positive-source continuation analysis]] uses the recalled classical Pólya-Carlson Theorem 2.2 only for the complex radius-one dichotomy. Its finite-alphabet polynomial-clearing argument is given separately, and neither observation supplies a native ordinary-source exclusion.
