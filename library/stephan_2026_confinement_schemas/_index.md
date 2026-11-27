---
name: stephan_2026_confinement_schemas
title: "Stephan (2026): confinement schemas and the reach of block certificates"
desc: |
  Stephan (2026, unrefereed repository preprint, Palomar-registered Lean
  development): a closed-form depth criterion for Z_{p/q}(s, s + 1/p) = ∅, a
  machine-checked fragment of Bugeaud (2004); escape times; what block
  certificates can decide; and Z_{3/2}(2/7, 5/7) = ∅ (Theorem 7.1), which
  Dubickas's 2006 constant 0.285647... already implies. Not Mahler's window.
tags: []
sources: []
license: CC0-1.0
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T07:24:47Z
---

# Stephan (2026): confinement schemas and the reach of block certificates

[[_index|..]]

[[stephan_2026_confinement_schemas/corollary_3_7|corollary_3_7]]: For coprime p > q > 1, real s and ε = {(p − q)s}: if ε = 0, or q ≤ pε, or
q² ≤ p(p + q)ε and (p + q)ε ≤ q, then every ξ ≠ 0 has {ξ(p/q)^n − s} ≥ 1/p
for infinitely many n, so Z_{p/q}(s, s + 1/p) = ∅; page 8. The excluded ε
form two open intervals of total length 2q²/(p(p + q)) (Corollary 3.8).

[[stephan_2026_confinement_schemas/theorem_7_1|theorem_7_1]]: Z_{3/2}(2/7, 5/7) = ∅, and every ξ ≠ 0 has {ξ(3/2)^n} outside the closed
window [2/7, 5/7] for infinitely many n, that is ||ξ(3/2)^n|| < 2/7
infinitely often; page 19, by a rank-stratified block certificate. Implied
by Dubickas (2006), Corollary 1, whose constant 0.285647... is below 2/7.

***

## Source and access

Ralf Stephan, *Confinement schemas and the reach of block certificates for
powers of rational numbers modulo one*, a preprint whose date line reads
September 12, 2026, 23 pages, unrefereed; the author's affiliation is IGDORE.
The copy read is the file `paper2.pdf` of the GitHub repository
[rwst/Confinement-Certificates](https://github.com/rwst/Confinement-Certificates/tree/e773310aa60d010038c3b1a02ee09dcaacce064d),
cited at its commit `e773310aa60d010038c3b1a02ee09dcaacce064d` of 2026-09-12,
the repository's head when read through the GitHub API on 2026-11-25 and the
commit the paper's Palomar record names; an earlier commit of the file, of
2026-09-09, was not compared. The paper is the sequel of
[[stephan_2026_confinement_certificates/_index|Stephan (2026), confinement
certificates]], which it calls [Ste26] and "the corpus" (its own word for that
paper's set of certificates, not this library). The repository's file
`PRIOR_ART.md`, read at the same commit, records the author's literature
search for this paper, finds its Section 3 in print as a fragment of Bugeaud's
2004 Theorem 1, and records novelty as unknown.

The repository's `LICENSE` file is the CC0 1.0 Universal public domain
dedication, the term the GitHub API and the Palomar record both report for it,
read on 2026-11-25; the PDF prints no notice. No file of this source is held.

## Digest and reading status

Notation (p. 1) as in the first paper: Z_{p/q}(s, s + t) is the set of ξ > 0
with every {ξ(p/q)^n}, n ≥ 0, in [s, s + t). Five groups of results (p. 2–5).
Theorem A (Theorems 3.5 and 3.6, p. 8): if s admits escape data of depth K
(Definition 3.3, p. 7), then Z_{p/q}(s, s + 1/p) = ∅, for every ξ ≠ 0, with an
explicit sufficient pair of inequalities in ε = {(p − q)s}; §3.3 (p. 10) states
that this is a machine-checked fragment of Bugeaud's 2004 Theorem 1 and not
new mathematics. Theorem B,
[[stephan_2026_confinement_schemas/corollary_3_7|Corollary 3.7 (p. 8)]] with
Corollary 3.8: the depth-one case, a criterion on ε alone that settles every
position outside two open intervals of total length 2q²/(p(p + q)), at every
coprime base, and contains the thirty certificates of the first paper's
Theorem 7.17 (Theorem 3.10); Corollary 3.9(i) gives Z_{p/q}(0, 1/p) = ∅ at every
coprime base, at 3/2 the window [0, 1/3). Theorem C (Theorem 4.4, p. 12): an
explicit escape time for 0 < L ≤ ξ ≤ X, for windows with escape data and for
unranked certificates. Theorem D (Theorems 5.5, 5.7 and 6.3, pp. 15–18): a
finite hold set forces emptiness; an infinite hold set admits no unranked
certificate at any depth; and a valid unranked certificate leaves a hole of
measure at least 1/(2(K + 2 + log_{p/q} 2B)). Theorem E,
[[stephan_2026_confinement_schemas/theorem_7_1|Theorem 7.1 (p. 19)]]:
Z_{3/2}(2/7, 5/7) = ∅, and every ξ ≠ 0 has ‖ξ(3/2)^n‖ < 2/7 infinitely often.
§7.1 (pp. 19–20) identifies the ceilings of the certificate method at the base
3/2 with the two constants of Dubickas's 2006 Corollary 1 and states
Conjecture 7.2, not formalized, on the periodic orbits that approach them.

No result here concerns Z_{3/2}(0, 1/2): the windows are of length 1/p or are
other windows at the base 3/2, so the paper answers questions on generalized
Z-numbers and settles no instance of Mahler's question. At the base 5/2 the
position s = 5/6 among the thirty of Theorem 3.10 gives a window that the
definition cuts to [5/6, 1), as on the first paper's card.

**Formal record.** Appendix A (pp. 21–22) names a Lean 4 declaration for every
numbered statement except Conjecture 7.2 and Remark 7.3, and reports no
`sorry`, no axiom beyond `propext`, `Classical.choice` and `Quot.sound`, and no
natively compiled decision procedure. The Palomar entry
[PALOMAR-2026-09-12-000003](https://palomar-registry.org/entry?id=PALOMAR-2026-09-12-000003&version=1),
registered 2026-09-12 and read on 2026-11-25, records the repository at the
commit above, a comparator run over the 14 statements of `Challenge2.lean` that
carry the labels of Theorems A to E (all but Theorem D(ii)), trust "high" with
the note that the challenge file exceeds the registry's preferred audit size,
and review outcome "neutral". At that commit the repository pins the Lean
toolchain `leanprover/lean4:v4.34.0-rc2` (its `lean-toolchain` file). The Lean
kernel soundness defect disclosed on 2026-08-02 in an
[oss-security advisory](https://openwall.com/lists/oss-security/2026/08/02/1)
affects, as the advisory states the range, all Lean 4 versions up to and
including v4.31.0 and the nightlies through 2026-07-27, fixed in
nightly-2026-07-29; v4.34.0-rc2 lies outside that range. The check is the
registry's, reported and not counted: nothing was built or replayed here.

**Read status: claims checked.** Theorem 7.1 was read clause by clause on the
page image of p. 19. Definition 3.3, Theorems 3.5, 3.6, 3.10, 4.4, 5.5, 5.7 and
6.3, Corollaries 3.7, 3.8, 3.9 and 3.11, §3.3, §7.1 with Conjecture 7.2, Remark
5.12 and Appendix A were read in the text layer of the PDF. No proof is
verified here and no Lean was run.

## Extracted results

- [[stephan_2026_confinement_schemas/corollary_3_7|Corollary 3.7: the depth-one schema for windows of length 1/p]].
- [[stephan_2026_confinement_schemas/theorem_7_1|Theorem 7.1: the centered window [2/7, 5/7) at base 3/2 is empty]].

## Corpus hook

[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem records the paper among its known results without a claim page]], as
answering the generalized-window variant. Its window statements at length 1/p
sit beside the
[[flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington
card]] and the
[[dubickas_2009_powers_small_interval/_index|Dubickas (2009) card]], and its
ceilings are the constants the
[[dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas (2006)
card]] records. No corpus page consumes it.
