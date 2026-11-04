---
name: kionke_2017_higher_dimensional_collatz
title: "Kionke (2017): divergent points of higher dimensional Collatz mappings"
desc: |
  Geometric cones of divergent lattice orbits and a density-one stopping
  theorem. An explicit rank-two family has finite stopping time for density
  one of its starts while the lower density of divergent starts approaches
  one. Statements checked against arXiv v1; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-11-04T00:15:10Z
updated: 2026-11-04T00:22:18Z
---

# Kionke (2017): divergent points of higher dimensional Collatz mappings

[[_index|..]]

[[kionke_2017_higher_dimensional_collatz/proposition_3|proposition_3]]: An explicit two-parameter family on Z^2 has lower divergent density at
least 1 - arccos((1 + (bd)^(-2))^(-1/2))/pi; for d >= 3 its finite-stopping
set also has density one. Claims checked; proof not verified.

[[kionke_2017_higher_dimensional_collatz/theorem_1|theorem_1]]: A relatively prime lattice Collatz map with an acute shift set has a
divergent orbit from every lattice point in its tame cone. The cone is
defined by all separating hyperplanes. Claims checked; proof not verified.

[[kionke_2017_higher_dimensional_collatz/theorem_2|theorem_2]]: Under Theorem 1's hypotheses, the lower density of divergent starts is
at least the volume fraction of the tame cone in the chosen unit ball.
Density is measured in lattice balls. Claims checked; proof not verified.

[[kionke_2017_higher_dimensional_collatz/theorem_3|theorem_3]]: For a relatively prime map on a rank-e lattice, product m_omega < d^(d^e)
implies density one of starts with finite stopping time. No acute-shift
hypothesis is required. Claims checked; proof not verified.

***

## Source and access

Steffen Kionke, *A geometric approach to divergent points of higher
dimensional Collatz mappings*, **Monatshefte für Mathematik** 182 (2017),
851–863, [doi:10.1007/s00605-016-0947-4](https://doi.org/10.1007/s00605-016-0947-4).
The publisher records online publication on June 29, 2016. The edition read
here is the 11-page author preprint
[arXiv:1511.05893v1](https://arxiv.org/abs/1511.05893v1), submitted November
18, 2015, available as a [PDF](https://arxiv.org/pdf/1511.05893v1).
All page and result locators below refer to that preprint, not the journal
pagination. The page images supply the mathematical statements.

The arXiv record links the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
observed on 2026-11-04 UTC. Its term is `reserved`. No PDF or transcription
is held because no license on record permits redistribution under the
library's holding policy.

## Setup and results

Let \(\Lambda\) be a free abelian group of rank \(e\), with real span
\(E=\Lambda\otimes_{\mathbb Z}\mathbb R\). Fix an integer \(d>1\).
For each residue class \(\omega\in\Lambda/d\Lambda\), choose a positive
integer \(m_\omega\) and a vector \(r_\omega\in\Lambda\) satisfying
\(m_\omega\omega+r_\omega\equiv0\pmod{d\Lambda}\), and put

\[
T(x)=\frac{m_\omega x+r_\omega}{d}\qquad(x\in\omega).
\]

Relatively prime type means \(\gcd(m_\omega,d)=1\) for every class.
The shift set \(S_r=\{r_\omega\}\) is acute if some real linear form is
strictly positive on all its nonzero members. A divergent orbit means one
that is not eventually periodic. These conventions are on pages 1–3.

[[kionke_2017_higher_dimensional_collatz/theorem_1|Theorem 1]] locates
divergent starts in the tame cone, and
[[kionke_2017_higher_dimensional_collatz/theorem_2|Theorem 2]] bounds their
lower density by its solid angle. Independently,
[[kionke_2017_higher_dimensional_collatz/theorem_3|Theorem 3]] gives density
one of finite stopping time when the product of the branch multipliers is
less than \(d^{d^e}\).
[[kionke_2017_higher_dimensional_collatz/proposition_3|Proposition 3]]
constructs maps on \(\mathbb Z^2\) satisfying that stopping conclusion
whose divergent starts have lower density arbitrarily close to one.

The number-field example (Example 1, page 3; Example 4, page 8) acts on
\(\mathbb Z[\sqrt2]\): divide by \(\sqrt2\) when divisible, otherwise
apply \((3z+1)/\sqrt2\). Its second iterate is a map of the displayed
lattice form with \(d=2\). In the coefficient basis \((1,\sqrt2)\), its
tame cone is the union of the open second and fourth quadrants, giving
lower density at least \(1/2\) of divergent starts. This example and the
family in Proposition 3 are different maps.

## Reading status and use

**Read status: claims checked; proofs not verified.** The setup and
Examples 1 and 4, Theorems 1–3, and Proposition 3 were checked clause by
clause against the preprint's page images. Their proof passages were read
for the dependency descriptions on the result pages; no independent proof
verification or orbit computation is claimed.

Prospective use: [[collatz|the Collatz source guide]] and the
[[../wiki/theory/g2_divergence/_index|divergence chapter]] distinguish
density-one descent from global orbit behavior. This paper supplies
explicit comparison systems for that distinction and a geometric method
for finding invariant regions. A proposed transfer to ordinary Collatz
must preserve the map, dimension and hypotheses; these examples do not
establish a divergent positive integer Collatz orbit. No corpus claim
consumes these results.
