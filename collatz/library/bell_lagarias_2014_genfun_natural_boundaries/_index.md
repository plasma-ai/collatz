---
name: library/bell_lagarias_2014_genfun_natural_boundaries
desc: |
  Bell-Lagarias (2014): 3x+k inverse-orbit generating functions have the unit
  circle as natural boundary for almost all starting points -- the
  analytic-continuation no-go.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/bell_lagarias_2014_genfun_natural_boundaries

[[library/_index|..]]

[[library/bell_lagarias_2014_genfun_natural_boundaries/bell_lagarias_2014_genfun_natural_boundaries.pdf|bell_lagarias_2014_genfun_natural_boundaries.pdf]]: ...

***

## Source

[[library/bell_lagarias_2014_genfun_natural_boundaries/bell_lagarias_2014_genfun_natural_boundaries.pdf|bell_lagarias_2014_genfun_natural_boundaries.pdf]] is the canonical source.

## Digest and reading status

Jason P. Bell and Jeffrey C. Lagarias, *3x+1 Inverse Orbit Generating Functions
Almost Always Have Natural Boundaries*, arXiv:1408.6884v1 (2014; published Acta
Arith. 170 (2015) 101-120; 15 pp.). For the 3x+k map, the generating functions
of backward orbits are shown to have the unit circle as natural boundary for
almost all starting points (for k = 1, all points except the orbit of 1 are
conditional on the 3x+1 conjecture). A no-go for analytic-continuation attacks
through inverse-orbit generating functions: it marks where the analytic door is
walled. Consumed directly:
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172 resolves this
paper's section-7 open problem (Corollary C3) and links this PDF as its primary
source]], with the novelty scan recorded on
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|its
prior_art_positioning door]]. Context:
[[research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/_index|L180's
ap_dichotomy_indicator door]] runs the same Polya-Carlson dichotomy engine at
radius exactly 1 on a forward-orbit object.

Read status: claims checked — the consumed statement is the Section 7 open problem on the forward-orbit generating functions h_{k,n} (with its easy half, eventually periodic orbit implies rational h_{k,n}), read directly from the held PDF and quoted verbatim in L172's _proof.md (C3), author-recorded (the novelty scan records "a direct read of section 7 from the paper PDF"); L172's fresh-context verifier flagged the family scope k == +-1 (mod 6) from the quoted passage, with no re-read of the PDF recorded on its part. The paper's natural-boundary theorems (its main results) are not consumed and were not read against the text -- summary grade only. Proofs not verified (there is no proof to check behind an open problem; C3 supplies the missing implication itself).
