---
name: research/spine_potential/two_rung_decoder_l692/leads
desc: |
  Leads of L692: the shared decoder kernel target — the single
  extension of KeyholeRigidityCore.lean that both the decoder
  roadmap box and the K_cmd chain's case analysis consume, with the
  tight-rung case split and the kernel-held residue clauses it
  wraps.
tags: []
sources: []
created: 2026-08-05T23:05:17Z
updated: 2026-09-07T06:00:46Z
---

# research/spine_potential/two_rung_decoder_l692/leads

[[research/spine_potential/two_rung_decoder_l692/_index|..]]

[[research/spine_potential/two_rung_decoder_l692/leads/shared_decoder_kernel_target/_index|shared_decoder_kernel_target/]]: Dedup lead: L692's proof and the K_cmd lead's re-derived Lemma D are
one finite case analysis — tight-rung collision forces [-3z]_{2^A} in
{0,1,2} (kernel res_succ_iff), mod 16 leaves {0,5,10}, anchor
numerators {0,7,14} vs threshold 5, converse res_zero_eq_res_one. One
case-analysis core over N extending KeyholeRigidityCore.lean serves
both kernel boxes (L692, L691(iv)) behind thin Z_2 wrappers;
Lemma D and its fresh-parameter leg inform, and do not replace,
independent verification. Tier 0.

***

One lead lives here: the shared decoder kernel target. L692's two-rung
decoder and the Lemma D re-derived on the coset-minimum descent card are
the same finite case analysis — a collision at the tight rung forces
`[-3z]_{2^A} in {0,1,2}`, reduction mod 16 leaves `{0, 5, 10}`, and the
anchor numerators kill 5 and 10 — so one case-analysis core over `N`
extending `KeyholeRigidityCore.lean` would serve both open kernel boxes,
L692's decoder kernelization and L691's clause (iv). Still owed are the
thin `Z_2` wrappers on top of that core (or the `N`-restatement both
cards accept) and the fresh-context card-pairing audits, for which
Lemma D and its fresh-parameter leg are triangulation material, not a
substitute. Everything here is tier-0 material, stated with its own
support and limits.
