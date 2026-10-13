---
name: research/spine_potential/two_rung_decoder_l692/leads/shared_decoder_kernel_target
desc: |
  Dedup lead: L692's proof and the K_cmd lead's re-derived Lemma D are
  one finite case analysis — tight-rung collision forces [-3z]_{2^A} in
  {0,1,2} (kernel res_succ_iff), mod 16 leaves {0,5,10}, anchor
  numerators {0,7,14} vs threshold 5, converse res_zero_eq_res_one. One
  case-analysis core over N extending KeyholeRigidityCore.lean serves
  both kernel boxes (L692, L691(iv)) behind thin Z_2 wrappers;
  Lemma D and its fresh-parameter leg inform, and do not replace,
  independent verification. Tier 0.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-08-05T22:32:18Z
updated: 2026-10-07T21:04:28Z
---

# research/spine_potential/two_rung_decoder_l692/leads/shared_decoder_kernel_target

[[research/spine_potential/two_rung_decoder_l692/leads/_index|..]]

***

**Dedup lead, tier 0 (author-recorded).** A cross-front coincidence with a
usable consequence: two pages on two fronts carry the same finite proof
and independently name the same kernel target, so one Lean artifact serves
both kernel roadmap boxes, and the duplicate derivation is triangulation
material for the owed card-pairing audits. No new mathematics is asserted
here and no tier motion is implied anywhere.

## One case analysis on two fronts

The two fronts' owning pages:

- **Rigidity stack:** this claim's card (L692, tier 0) and
  [[theory/spine_potential/L691_keyhole_ladder_optimum/_index|L691]] (tier 0, the
  ladder optimum whose clause (iv) this card makes heightwise finite) — the
  edge is that both cards' Proof sections run the decoder argument and both
  roadmaps hold an open kernelization box against it.
- **K_cmd chain:** the
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/_index|K_cmd lead]]
  (tier 0), whose section-1 Lemma D re-derives the two-rung decoder over
  `Z/2^A` — the edge is that Lemma D is load-bearing there (its decoded
  residue `R_N` defines the word `W_N(z) = q^{-1}(R_N(z))` that the
  condition's clause (K0) reads through).

The proofs are the same finite case analysis, step for step: a collision at
the tight rung `(A,1)` forces adjacency, and by the translate criterion the
collision requires `[-3z]_{2^A} in {0,1,2}` — the threshold-3 instance of
the kernel-held iff `Collatz.KeyholeRigidity.res_succ_iff`
(`lean/Collatz/SpinePotential/L690_KeyholeLadderRigidity/KeyholeRigidityCore.lean`);
reduction mod 16 leaves `z == 0, 5, 10 (mod 16)`; the `(4,3)` anchor
numerators `[11z]_16 in {0, 7, 14}` against the threshold `16 - 11 = 5`
kill 5 and 10; the converse is the kernel-held universal collision
`res_zero_eq_res_one`. The arithmetic is finite and checkable in place
(`3^{-1} = 11 mod 16`; `[11*5]_16 = 7`, `[11*10]_16 = 14`). Lemma D's page
states the relation plainly — "the elementary content informed by
L691–L692 (tier 0), re-derived here rather than consumed as
outside-subtree warrant" — and carries a hostile fresh-parameter refutation
leg, preserved runnable at that lead's `evidence/verify/fresh_params.py`,
that attacks the decoder exhaustively at height 17.

The exchange is exactly this wide and no wider: the K_cmd lead's
coset-minimum clause and the rigidity stack's fiber law otherwise exchange
nothing, and as of 2026-08-05 no math page outside L690–L692 read
`KeyholeRigidityCore` (the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/_index|keyhole_iff_program]]
route has since named it as the vocabulary its `NatKR` lock and this
decoder core extend, as targets, not as warrant).

## What one kernel artifact serves — and what it does not

Both cards' Next items independently name the identical extension: L692's
"finite case analysis over `N` per height — a natural extension of
`KeyholeRigidityCore.lean`" and L691's "the mod-16 reduction and the
anchor-kill are finite case analysis over `N`". One finite case-analysis
core over `N` therefore serves both open kernel boxes — this card's
decoder kernelization and L691's clause-(iv) kernelization. Scope, stated
honestly:

- **Thin wrappers owed.** L691(iv) and L692 state their claims over `Z_2`
  (with a ladder/cofinal wrapper); each discharge needs its wrapper on top
  of the `N`-core, or the `N`-restatement both cards' Next items already
  accept. "Serves both boxes" is the honest verb, not "simultaneously
  discharges".
- **L690 is not covered.** L690's separate ladder-level kernel box
  (its Lemma 1 / Theorem 2) is a different obligation and is not counted
  here.
- **Consumption differs per family.** Among the three sufficiency-card
  families, only the K_cmd chain consumes the decoder (Lemma D via `W_N`
  in (K0)). The
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor card]]
  cites L690–L692 as "coordinate context, not support", and the
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality card]]'s
  certificate "does not consume those tier-0 rows" — for those two
  families the kernel extension hardens a rendering license, not a
  consumed leg.

## The audit seam, stated exactly

There is a quantifier delta between the two derivations: this card states
its iff over `Z_2`, Lemma D over `Z/2^A`. The two are equivalent because
`kappa_A` factors through reduction mod `2^A` (`r_{4,3}` depends on
`z mod 16` and `16 | 2^A` for `A >= 4`; `r_{A,1}` on `z mod 2^A`). That
delta sits **outside** this card's owed pairing audit: the audit is
card-to-lead, and the
[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|shell-rendering lead]]'s
two-rung decoder theorem is stated over `Z_2`, the same iff as this card's
statement (the card adds the partition and decoding corollaries) — there
is no `Z_2 <-> Z/2^A` delta inside the audited
pairing. The reduction is the bridge an auditor must certify only if they
bring Lemma D in as auxiliary triangulation.

And the tier law bounds what Lemma D can be to that audit: it is not
fresh-context material — its own page calls it re-derived, informed by
L691–L692, and brands its verification cycle "author-side scrutiny under
the tier law". The pairing audits cannot be commissioned against it in
place of a fresh-context verifier. Lemma D plus its fresh-parameter leg
*informs* the audit as an existing derivation to triangulate against; it
substitutes for nothing.

## Honest rung

Tier-0 composition throughout. The kernel-held clauses (`res_succ_iff`,
`res_zero_eq_res_one`) carry kernel warrant with no tier row of their own;
everything composed around them is tier-0 prose on both sides — L692 and
L691 are author-recorded candidate content with unaudited card pairings,
and the K_cmd chain carries one author-side hostile refutation pass, which
under the tier law leaves it tier 0. This lead asserts no tier motion: its
deliverable is deduplication — one kernel artifact where the roadmaps
list two — plus triangulation material for the audits, not warrant.

## First act (posed)

Shape and estimate only. Kernelize the decoder at one height — `A = 5`,
pure finite case analysis over `N` extending `KeyholeRigidityCore.lean`
(`2^5` residues at the tight rung, the 16-entry anchor table, decide-shaped
goals in the file's existing vocabulary) — to confirm the general-height
shape compiles; or, cheaper, a one-page correspondence memo pinning the
`Z_2 <-> Z/2^A` reduction between this card's statement and Lemma D,
framed as auditor triangulation material for the pairing audits to
consult, never as the audits' content.

## What would upgrade this

The per-height core landing in the kernel corpus (both cards' kernel boxes
flip at their `N`-restatement, wrappers owed and named); or either pairing
audit landing fresh-context, which retires this lead's triangulation role
and leaves only the dedup fact.
