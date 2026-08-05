---
name: spine_potential/L692_two_rung_decoder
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
updated: 2026-08-05T23:20:25Z
---

# spine_potential/L692_two_rung_decoder

[[spine_potential/_index|..]]

[[spine_potential/L692_two_rung_decoder/evidence/_index|evidence/]]: Dispatcher running the shell-rendering lead's decoder certificates: the
exhaustive two-rung partition at its stated heights across the full pinned
spine list, the collision-mechanism rows, and both mutation audits failing
closed.

[[spine_potential/L692_two_rung_decoder/leads/_index|leads/]]: Leads of L692: the shared decoder kernel target — the single
extension of KeyholeRigidityCore.lean that both the decoder
roadmap box and the K_cmd chain's case analysis consume, with the
tight-rung case split and the kernel-held residue clauses it
wraps.

***

## Significance

The decoder makes the keyhole coordinate's faithfulness finite at one
height: a single high tight rung plus the fixed `(4,3)` anchor cuts
`Z/2^A` into singletons plus `{0,1}`. The H1/DIV* renderings and the
finite-reading impossibility theorem on the shell-rendering lead consume
exactly this row's partition.

## Proof

The `keyhole_shell_rendering` lead's two-rung decoder theorem (candidate
proof, full argument in its evidence and the rigidity vocabulary): at the
tight rung `(A,1)` fibers have size at most two and collided seeds are
adjacent; by the translate criterion (L691 (iii), kernel-backed as
`Collatz.KeyholeRigidity.res_succ_iff`) a collision requires
`[-3z]_{2^A} in {0,1,2}`; reducing mod 16 leaves `z == 0, 5, 10 (mod 16)`,
and the `(4,3)` anchor numerators `{0, 7, 14}` against threshold `5` kill
the last two. The converse is the universal collision (L691 (i), kernel
`res_zero_eq_res_one`). The content survived an in-chain graded audit and
the renderings steward's independent hostile docket — its decoder
component adjudicated refutation-failed — on the node's record.

## Scope and sign-site

Pure coordinate mathematics; the decoder reads residues, not orbits — no
cycle kill, no divergence statement, no TIF*/L527 progress, and the `+1`
is spent nowhere here. Orbit-side consumers spend the sign at their own
transfer identity.

## How to verify

```sh
python3 evidence/main.py
```

The dispatcher runs the shell-rendering lead's `renderings_main.py`
(decoder partition rows across the pinned spine list, exhaustive at its
stated heights) and `renderings_independent.py`, then both mutation
batteries. The kernel-backed clauses build with the corpus: `lake build`
and `lake exe audit --check` from `lean/`.

## Current standing

Proved, tier 0 — author-recorded. The content survived two independent
verification passes (an in-chain graded audit; the renderings steward's
docket — the decoder component and its consuming rendering components all
adjudicated refutation-failed); this card/statement pairing is newly
minted and has not itself been audited.

## Roadmap

- [x] Exact statement; exhaustive partition certificates; kernel-backed
  criterion clauses via L691.
- [ ] Fresh-context adversarial audit of this card's statement pairing.
- [ ] Kernelize the decoder theorem (finite case analysis at each height)
  against this row.

**Next:**

1. A verify steward adversarially audits the card-to-lead rendering.
2. The kernel decoder is finite case analysis over `N` per height —
   a natural extension of `KeyholeRigidityCore.lean`.
