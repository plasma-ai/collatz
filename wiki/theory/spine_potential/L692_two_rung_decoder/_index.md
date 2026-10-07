---
name: theory/spine_potential/L692_two_rung_decoder
desc: |
  L692: the sharp two-rung decoder. For every height A >= 5 the joint
  keyhole reading (r_{4,3}, r_{A,1}) partitions Z/2^A into singletons plus
  the single unavoidable pair {0,1} — heightwise-finite faithfulness: one
  fixed anchor rung plus a single tight rung per height already decodes,
  so any cofinal set of tight heights carries the full parity word of
  every seed outside {0,1}. No kill, no sign spend.
tags: []
sources: []
id: L692
statement: |
  Vocabulary as in L690; write `r_{A,K}(z) = ([D(z mod 2^A)]_{2^A}) mod D`
  with `D = |2^A - 3^K|`, and `kappa_A(z) = (r_{4,3}(z), r_{A,1}(z))`. For
  every `A >= 5` and all `z, z' in Z_2`:
  `kappa_A(z) = kappa_A(z')` if and only if `z == z' (mod 2^A)` or
  `{z mod 2^A, z' mod 2^A} = {0, 1}`. Hence the joint two-rung reading
  partitions `Z/2^A` into singletons plus the single double fiber `{0,1}`;
  along any unbounded set of heights `A` carrying `(A,1)`, the keyhole
  reading family decodes the residue — and with it the full parity word —
  of every seed `z` with `z mod 2^A` outside `{0,1}` at each height, the
  heightwise-finite form of L691's ladder optimum. [map: keyhole
  coordinate; no orbit content]
status: proved
tier: 0
depends_on: [L691]
created: 2026-07-31T16:55:23Z
updated: 2026-10-07T19:47:48Z
---

# theory/spine_potential/L692_two_rung_decoder

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|derivation/]]: Open lead (direction EQUIVALENT): the tape predicates in keyhole
coordinates. On a spread subsequence a 2-adic seed is natural iff
its residue family eventually vanishes; on a tight subsequence the
anchor (4,3) plus one high rung (A,1) pins the seed mod 2^A up to
{0,1}, giving DIV*, H1 and word-periodicity coordinate forms. No
fixed finite reading family decides DIV* or H1. The coordinate is
the rigidity leads' residue family, NOT L568's coset minimum.
Equivalence, never reduction; tier 0.

[[theory/spine_potential/L692_two_rung_decoder/evidence/_index|evidence/]]: Dispatcher running the shell-rendering lead's decoder certificates: the
exhaustive two-rung partition at its stated heights across the full
pinned spine list, the collision-mechanism rows, and both mutation
audits failing closed.

***

## Significance

The decoder makes the keyhole coordinate's faithfulness finite at one
height: a single high tight rung plus the fixed `(4,3)` anchor cuts
`Z/2^A` into singletons plus `{0,1}`. The H1/DIV* renderings in the local
derivation package consume exactly this row's partition; its finite-reading
impossibility theorem shows that the decoder's unbounded tail of heights is
necessary.

## Proof

The two-rung decoder theorem in this claim's
[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|derivation package]] (candidate
proof, full argument in its evidence and the rigidity vocabulary): at the
tight rung `(A,1)` fibers have size at most two and collided seeds are
adjacent; by the translate criterion ([[theory/spine_potential/L691_keyhole_ladder_optimum/_index|L691]] (iii), kernel-backed as
`Collatz.KeyholeRigidity.res_succ_iff`) a collision requires
`[-3z]_{2^A} in {0,1,2}`; reducing mod 16 leaves `z == 0, 5, 10 (mod 16)`,
and the `(4,3)` anchor numerators `{0, 7, 14}` against threshold `5` kill
the last two. The converse is the universal collision (L691 (i), kernel
`res_zero_eq_res_one`). The content survived the renderings package's
independent hostile verification — its decoder component (D2) adjudicated
refutation-failed, a verdict the commissioning chain's grading record
accepts — on the record at
[[theory/spine_potential/L692_two_rung_decoder/derivation/evidence/verify/_index|derivation/evidence/verify/]].

## Scope and sign-site

Pure coordinate mathematics; the decoder reads residues, not orbits — no
cycle kill, no divergence statement, no TIF*/L527 progress, and the `+1`
is spent nowhere here. Orbit-side consumers spend the sign at their own
transfer identity.

## How to verify

```sh
python3 evidence/main.py
```

The dispatcher runs the local derivation package's `renderings_main.py`
(decoder partition rows across the pinned spine list, exhaustive at its
stated heights) and `renderings_independent.py`, then both mutation
batteries. The kernel-backed clauses build with the corpus: `lake build`
and `lake exe audit --check` from `lean/`.

## Current standing

Proved, tier 0 — author-recorded. The content survived one independent
verification pass, the renderings package's fresh-context verification of
the derivation as it stood on 2026-07-31: the decoder component (D2) and the
H1/DIV* rendering components that consume it (D3, D4) were adjudicated
refutation-failed, verdicts the commissioning chain's grading record accepts.
This card/statement pairing has not itself been audited. (Corrected
2026-10-07: this paragraph had counted the commissioning chain's grading of
that pass as a second independent verification pass.)

## Roadmap

- [x] Exact statement; exhaustive partition certificates; kernel-backed
  criterion clauses via L691.
- [ ] Fresh-context adversarial audit of this card's statement pairing.
- [ ] Kernelize the decoder theorem (finite case analysis at each height)
  against this row.

**Next:**

1. An independent reviewer adversarially audits the card-to-derivation
   correspondence.
2. The kernel decoder is finite case analysis over `N` per height —
   a natural extension of `KeyholeRigidityCore.lean`.

## Research

Approaches and exploratory work concerning L692 are collected in
[[research/spine_potential/two_rung_decoder_l692/_index|its research collection]].
