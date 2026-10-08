---
name: openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three
title: "OpenAI (2026): A translational tile with no fully periodic tiling in dimension three"
desc: |
  A finite set T in Z^3 that tiles Z^3 by translations but has no tiling
  invariant under a finite-index subgroup, and whose unit-cube thickening
  tiles R^3 with no lattice-invariant tiling, real translations allowed: a
  negative resolution of the periodic tiling conjecture in dimension three,
  driven by a Greenfeld-Tao p-adic Sudoku line rule whose arrays can have
  every column nonconstant but then never a vertical period. Unrefereed;
  claims checked; Theorem 1.1 formally verified, the rest not.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T14:10:42Z
---

# OpenAI (2026): A translational tile with no fully periodic tiling in dimension three

[[_index|..]]

[[openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three/openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three.pdf|openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three.pdf]]: ...

***

OpenAI, *A translational tile with no fully periodic tiling in dimension three*,
OpenAI Math Release preprint, September 23, 2026. Released under the Apache
License 2.0 at <https://github.com/openai/math> (revision adc7f1241), folder
`preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026`;
the held PDF, `paper.pdf` in the release, is retained as
[openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three.pdf](openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_translational_tile_no_fully_periodic_tiling_dimension_three/`
sidecar. The term was read in the release's root LICENSE file (Apache License
2.0) on 2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle
were copied from the release at that revision.

```bibtex
@misc{OAI:A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026,
  author = {{OpenAI}},
  title = {{A translational tile with no fully periodic tiling in dimension three}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf}{OAI:A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1 and the definitions of
Section 1, Definition 2.1, Lemmas 2.2, 2.3 and 2.5, Proposition 2.4, Theorem
5.2, Corollary 6.3 and Propositions 7.2 and 7.5, read clause by clause in the
canonical reading copy with labels and pages checked against the PDF. The
proofs of Lemma 2.3, Proposition 2.4 and Lemma 2.5 were read, not verified;
Sections 3-7 were followed for the architecture only. The paper's proofs are
not checked here; Theorem 1.1 is formally verified instead, as recorded below.

## Contents

The held copy has 26 letter-size pages, 465,691 bytes. The paper numbers its
results by section (Theorem 1.1, Proposition 2.4); the converter's canonical
reading copy beside the PDF numbers them consecutively (Theorem 1, Proposition
5). This card cites the PDF's labels and pages. The print's cross-references
call every numbered result "Theorem" whatever its heading: the global affine
approximation is headed "Lemma 2.2" (page 4) and cited as "Theorem 2.2" in
Lemma 2.3 and in the proof of Proposition 2.4 (page 5), and Lemma 2.5,
Corollary 6.3 and Propositions 7.2 and 7.5 are cited as "Theorem 2.5",
"Theorem 6.3", "Theorem 7.2" and "Theorem 7.5" (pages 3, 19, 21, 23 and 25);
the canonical's cross-references to them are bare numerals.

Main theorem (Section 1, page 1). For subsets A, F of an abelian group G, the
tiling equation A (+) F = G means that every element of G has a unique
expression a + f with a in A and f in F; a finite nonempty F is a translational
tile when such an A exists, and a tiling is fully periodic when A is invariant
under a subgroup of finite index. In R^3 a bounded measurable set of positive
measure tiles when its translates partition space up to null sets, and full
periodicity means invariance of the translation set under a lattice of full
rank. Theorem 1.1: there is a finite nonempty T in Z^3 such that (i) T tiles
Z^3 by translations but no translation set A with A (+) T = Z^3 is invariant
under a finite-index subgroup of Z^3, and (ii) T + [0,1]^3 tiles R^3 by
translations up to null sets but no such tiling has a translation set
invariant under a full-rank lattice. The paper says the result concerns full
periodicity only: neither connectedness of the tile nor the absence of every
individual nonzero period is asserted, and since a tile may admit both
periodic and nonperiodic translation sets, what the theorem excludes is every
periodic translation set for this tile. Dimension three is the least possible
for the lattice statement by Newman (dimension one) and Bhattacharya
(dimension two), results the paper cites and does not reprove.

The engine (Section 2, pages 3-7), the part two corpus pages ask about. Fix a
prime p > 200, N = p^2, the alphabet Sigma = F_p^x of nonzero residues, and the
column interval I = {0, ..., N-1}. Definition 2.1: a word w: I -> Sigma is
allowed when there are integers a, b, not both divisible by p, such that
w(n) = an + b mod p where p does not divide an + b, w(n) = (an + b)/p mod p
where p divides an + b exactly once, and w(n) is unrestricted where p^2
divides an + b; an array W: I x Z -> Sigma satisfies the line rule when
n -> W(n, dn + e) is an allowed word for every integer slope d and intercept
e. The paper attributes this two-digit p-adic Sudoku rule to Greenfeld and Tao
(2025, their Definition 4.5) and follows their affine-square and rescaling
framework, giving the complete argument for this obstruction. Lemma 2.2: an
array satisfying the line rule agrees with some nonzero affine form
An + Bm + C over F_p wherever that form is nonzero. Lemma 2.3: every column is
nonconstant exactly when B is nonzero, and then every positive vertical period
is divisible by p. Proposition 2.4 (page 5): no array satisfying the line rule
has every column nonconstant and a positive vertical period; the proof
normalizes the affine form, rescales rows by p, and descends on the least
period. Lemma 2.5 (page 6): the array W(n, m) = f(m), with f(t) the last
nonzero p-adic digit of t and f(0) = 1, satisfies the line rule and has every
column nonconstant, so the rule is consistent.

From the rule to a tile (Sections 3-7, pages 7-26, followed for the
architecture only). Sections 3-5 encode the line rule and column nonconstancy
as a finite system of simultaneous tiling equations A (+) F_nu = G, one common
unknown A in G = Z^2 x V for a finite cyclic group V, using channels whose
active symbols are tested by cycle and activation tiles and two seed channels;
Theorem 5.2 (page 19) states that the system has a common solution and that no
common solution is invariant under a finite-index subgroup of G. Corollary 6.3
(page 20) stacks the equations into one tile F in Z^2 x Z/QZ with the same two
properties. Section 7 lifts F to Z^3 with two component shapes sharing a large
common part and one displaced marked cube; Proposition 7.2 (page 23) gives the
tilings of Z^3 and R^3, and Proposition 7.5 (page 24) excludes every
lattice-invariant Euclidean tiling, with real translation vectors handled
directly.

The release's Lean catalog (`lean/formalization.yaml` in the release) lists a
declaration for this paper's main result in its `OAI` namespace, which the
paper does not mention; the build recorded below covers it. The release README
warns that unformalized results "could have issues".

**Formal verification.** Theorem 1.1 is formally verified. This corpus's
verification built
`OAI.PeriodicTilingThree.periodic_tiling_counterexample_and_minimality` from
the release's Lean development at revision adc7f1241 with toolchain
`leanprover/lean4:v4.34.1` on 2026-10-08 and checked its axioms, which are
exactly `propext`, `Classical.choice` and `Quot.sound`; the release's
comparator challenge `lean/ComparatorChallenges/PeriodicTilingThree.lean` pins
the declaration, and its fingerprint was found identical to the challenge. An
audit of the Lean statement clause by clause against this card found Theorem
1.1 in full: a finite nonempty T in Z^3 that tiles Z^3 by translations, with
no tiling invariant under a finite-index subgroup, and whose unit-cube
thickening tiles R^3 up to measure zero, with no tiling by any set of real
translations invariant under a full-rank lattice. The declaration also states
that three is the least such dimension: every finite nonempty tile of Z^d with
d <= 2 that tiles has a fully periodic tiling.

## Bears on

**Bears on.** A recorded non-transfer on two pages that ask for a
two-dimensional rigidity theorem:
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/reformulation_quarry_census/_index|the reformulation census's "Spacetime CA rigidity" entry]],
which wants a printed rigidity theorem that consumes the 3x+1 carry, and
[[../wiki/research/spine_potential/no_divergent_orbit_l529/doors/unexplored_leads_cross_gap/_index|the cross-gap door's Collatz spacetime shift of finite type]],
where cycles are vertically periodic tilings. Proposition 2.4's hypothesis is
a word rule imposed along every integer-slope line of an abstract strip, whose
carry is the p-adic digit structure of an affine form in the column index; the
Collatz spacetime carries a local nearest-neighbour rule along rows and
columns, its carry is the map's +1, and no encoding of one into the other is
on the page or in the corpus. Nothing is consumed, and no verdict changes.
