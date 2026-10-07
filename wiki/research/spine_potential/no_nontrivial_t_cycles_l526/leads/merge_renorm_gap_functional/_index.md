---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/merge_renorm_gap_functional
desc: |
  Open lead, not yet probed: a Slater-form structure theorem for the
  carry spectrum — prove small doubling |C+C| <= cA|C| from the exact
  two-branch recursion, then replace the published additive-structure
  engine by the bespoke merge analysis to get an O_K(A) gap alphabet
  and a recursive gap-table generator, the shape address computed by
  renormalization and the displacement left oriented. Three
  pre-registered kills; the shape layer is honestly +1-free by
  license of the anchor decomposition.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-31T20:40:00Z
updated: 2026-10-07T21:03:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/merge_renorm_gap_functional

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: open.** Tier-0 throughout; the probe spec below has NOT
been run — this entry preserves a fully specified program, not a
result. The idea: the carry spectrum's exact two-branch recursion
C(A,K) = 2·C(A−1,K) ⊎ (3^(K−1) + 2·C(A−1,K−1)) should yield a
Slater/Marklof–Strömbergsson-form TWO-ARGUMENT gap functional for the
near-target windows of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/carry_spectrum_order_gaps/_index|carry_spectrum_order_gaps]]
— the shape layer computed by renormalization of the two-branch
system, the displacement layer left oriented.

## The three-part claim shape

1. **Doubling lemma (candidate, elementary):** prove
   |C(A,K) + C(A,K)| <= c·A·|C(A,K)| by Pascal-type induction on the
   mixed sumsets |C(A,K) + C(A,K')| descending the recursion.
   Measured support at toys: |C+C|/|C| = 12.4 at (K,A) = (3,9),
   26.4 at (3,12), 20.0 at (4,11), 22.2 at (5,11) — far below the
   generic ratio of about |C|/2 (42, 110, 165, 231 at these cells);
   four toy points do not fix the growth rate in A.
2. **Published bridge (currency named — additive structure):** feed
   the doubling into the Balog–Gowers–Szemerédi-type gap-alphabet
   bound to get a non-enumerative O(sqrt(binom(A,K))·A) alphabet — a
   borrow whose currency is translation-invariant and therefore
   lawful ONLY for the shape layer, never the decision.
3. **Bespoke replacement (the real target):** replace the published
   engine by merge analysis of the recursion itself — each level's
   merge of two affine copies mints boundedly many new gap values
   (observed +7/step at K = 3) — giving the true O_K(A) alphabet and
   the RECURSIVE GAP-TABLE GENERATOR: sorted C(A,K) =
   merge(2·C(A−1,K), 3^(K−1) + 2·C(A−1,K−1)), so gap tables at any
   window descend the recursion instead of enumerating words. This
   answers the route's first checkpoint (reproduce the A <= 11 tables
   non-enumeratively) in the two-argument form gap-at-element =
   F_spectrum(shape address; displacement).

## Pre-registered kills (any one falsifies the program as specified)

- **Mixed-sumset break:** the Pascal-type induction fails because the
  mixed sumsets |C(A,K) + C(A,K')| grow super-linearly — testable
  exhaustively at A <= 13.
- **Enumeration in disguise:** the generator's node count at depth
  scales like binom(A,K) — the recursion descent is then a candidate
  walk with extra steps, and the non-enumerative claim dies.
- **Alphabet mint law fails:** the per-level mint of new gap values
  is not bounded (grows with A), killing the O_K(A) alphabet.

## Honest risk, recorded

Nothing bounds the generator's work at the corner: as an ALGORITHM it
may be exponential there. The lead's value is the STRUCTURE THEOREM a
bound must ride — a candidate closed form for the shape layer's
(A, |Delta|)-functional — never a compute plan.

## Lens, twin, fences

Sign-site answered in two places: the +1 enters as every carry
monomial AND operationally as the literal displacement
x·Delta − S_neighbor that the second argument consumes — the shape
layer is honestly +1-free by license of the recorded anchor
decomposition (all 179 same-cell/same-rank pairs differ by exactly
the target displacement; the route's evidence). Twin duty
dischargeable and testable: at (7,11) the generator must output the
eleven zero upper gaps at the closure ranks. Fences: the
relative_phase_wall is respected, not evaded — the lead never claims
the shape layer decides containment; the displacement-tautology fence
is respected by design (no phase-sensitivity claim smuggles the
displacement); no S-degree <= 2 form is built (sumsets of the whole
spectrum); no cover of Z/Delta is built, and converting the recursion
into an interval-exclusion cover engages the interval-cover floor and
dies — this lead must stay a structure theorem; the p-adic depth wall
is untouched (the recursion descends A, never decodes a candidate's
valuations); no kernel, no aggregate. If anyone upgrades the
generator to a membership decider at the corner, the
extraordinary-claim calibration burden fires at that moment.
L5/L118/L167 (tier 0, read live from `wiki/lemmas.md`) unengaged: no
real relaxation, no local-blindness violation, no template
conclusion.
