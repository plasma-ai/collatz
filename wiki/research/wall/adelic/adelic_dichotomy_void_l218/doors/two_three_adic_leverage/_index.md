---
name: research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage
desc: |
  Walled door: extract additional per-word exclusion power from the
  places 2 and 3 — sharper congruences, LTE strengthenings, dlog
  refinements, halo-type laws, or p-adic transcendence bounds at
  p = 2, 3. The wall is L218 clause (iii) in per-word form: the
  local expansions of xi_w are word-determined identities realizing
  the full modulus 2^N 3^K; there is nothing left at 2 or 3 for a
  per-word argument to extract. Ensemble arguments are out of this
  door's scope.
tags: []
sources: []
status: walled
created: 2026-07-23T22:30:00Z
updated: 2026-11-25T08:44:18Z
---

# research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage

[[research/wall/adelic/adelic_dichotomy_void_l218/doors/_index|..]]

***

**The approach.** The primes 2 and 3 are where this family's exact
structure lives, so a refuter-of-cycles hunts for more leverage
there: a sharper congruence family, a strengthened LTE or
discrete-logarithm law, a deeper halo-type valuation law, or a
p-adic linear-forms bound (Yu-type) at p = 2 or 3 strong enough to
exclude candidates the window test cannot.

**The wall — per word.** For each fixed word, L218 clause (iii) is
the spent-places theorem: the FULL 2-adic and FULL 3-adic
expansions of xi_w are word-determined identities (the two pinning
congruences of the proof), realizing the entire modulus
M = 2^N 3^K — the largest modulus the two S-unit primes can
furnish at exponents (K, N) — and the certified void (L218 clause
(ii)) shows no candidate fails integrality by a small local
margin. Hence no per-word congruence or valuation refinement at 2
or 3 — however clever, including any strengthening of the LTE
ruler, the dlog closure, mod-4 dichotomies, or halo-type laws —
can add exclusion power beyond the window test. Any route claiming
2/3-adic leverage must in fact be consuming either the wild places
or the archimedean window through the residue reformulation.

**Bounds versus identities (the calibration).** The quantitative
gap between the best p-adic transcendence bounds and the identities
they would replace, at the corner exponent q' (the m = 92 wedge
pair's odd-step count, q' = 205632218873398596256 on
[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]], with
v2(q') = 5): a published rational two-term p-adic bound
of Yu type, instantiated at p = 2 on v2(3^{q'} - 1), allows a
valuation as large as ~1.87e13 (a literature figure from a secondary
source this page does not identify; not re-derived and not checked
here); the exact value
by the LTE ruler is v2(q') + 2 = 7. Overshoot factor ~2.7e12 on a
two-term form — and on the K-term expanded cycle form the Yu-type
prefactor alone is (16e)^{2(K+1)} ~ 2^{2.24e21}, vacuous, while the
halo law of [[theory/wall/adelic/L219_halo_law/_index|L219]] pins the same
objects exactly. At 2 and 3 the truth is not merely better than the
bounds: it is closed-form.

**Scope fence — per word only.** The wall covers per-word
arguments. Cross-word and ensemble arguments at 2 and 3 —
statistics over the admissible-word family — are NOT walled by the
spent-places reading; what is proved about those is the pairwise
counting no-go recorded on
[[theory/wall/adelic/L220_anti_collision_place_two/_index|L220]]'s walled
door (the second moment of the residue exponential sum is pinned at
the random-injection value, neutral for a zero-count decision),
which closes the pairwise-data lane but not every conceivable
ensemble argument.

**What survives the wall.** The exact local structure itself: the
window test consumes it loss-free, the halo law and anti-collision
laws of [[theory/wall/adelic/L219_halo_law/_index|L219]] and
[[theory/wall/adelic/L220_anti_collision_place_two/_index|L220]] are its
packaged forms, and the forcing direction (deep agreement IS a
cycle, [[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]])
extracts everything the places 2, 3 have to give.

**No new leverage from the formal proof of the Riemann hypothesis.**
The
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis and the Riemann
hypothesis for Dirichlet L-functions, whose source holds the tools
named here]] defines a discrete l-adic logarithm
(`GroundTheory.Global.Cyclotomic.padicUnitsLog`) and the analytic
p-adic logarithm and exponential on characteristic-zero local fields,
and states and proves their basic properties (statements read at the
cleanup commit its card names, proofs not read, nothing built here;
outside the five theorems the card accepts, and no record cited there
covers them): among them
`GroundTheory.Global.Cyclotomic.padicUnitsLog_surjective` and
`GroundTheory.Global.Cyclotomic.ker_padicUnitsLog` for the first, and
`GroundTheory.LocalField.logSeries_sub_self_mem`,
`GroundTheory.LocalField.logValBallEquiv` and
`GroundTheory.LocalField.expSeries_logSeries` for the second, whose
exact statements the two pages linked below give.
These are formal counterparts of identities this door already counts
as spent: the dlog reading of
[[research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the
depth–dlog ruler's dictionary, whose page names the counterparts]] and
the logarithmic run law of
[[theory/g0_cycles/L10338_exact_run_valuation/_index|L10338, whose
proof names them for its isometry and exponential inverse]]. A search
of the development's source by the names of the results and of their
authors, at the cleanup commit its card names, found no lower bound
for linear forms in logarithms, archimedean or p-adic, no effective
irrationality measure, no Padé construction and no finiteness theorem
for S-unit equations; a search by name is not a proof of absence. So
that search finds no formal counterpart there of the p-adic bounds
weighed in the calibration above, and the wall, which rests on the
per-word expansions being exact identities, needs no input of that
kind. The development's form of Sinnott's lemma (also outside the five
accepted theorems, statement read only) concerns several l-adic units
at one prime and needs their pairwise ratios not to be rational, so it
admits no family of two or more Collatz multipliers;
[[research/g2_divergence/b1/bad_set_structure_l9/leads/furstenberg_slicing_import/_index|the
Furstenberg slicing lead states it and records why it carries no digit
independence]]. The wall stands as stated.
