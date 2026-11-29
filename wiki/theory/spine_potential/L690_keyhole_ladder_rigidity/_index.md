---
name: theory/spine_potential/L690_keyhole_ladder_rigidity
desc: |
  L690: keyhole ladder rigidity. At a single admissible rung the seeds
  sharing the keyhole residue with a given seed form exactly a run of
  consecutive integer translates, and under the ladder condition (LC) the
  whole residue family determines the 2-adic seed up to a translation
  ranging over an explicit interval of at most min_j ceil(2^{A_j}/D_j)
  values. Coordinate mathematics on the keyhole surface; no kill, no sign
  spend.
tags: []
sources: []
id: L690
statement: |
  Setting: rungs `(A_j, K_j)` with `K_j >= 1`, `A_1 < A_2 < ...`, and
  `D_j = |2^{A_j} - 3^{K_j}|` odd with `1 < D_j < 2^{A_j}` (an admissible
  ladder). For a 2-adic seed `nu in Z_2` write `R_j = nu mod 2^{A_j}`,
  `Xhat_j = [D_j R_j]_{2^{A_j}}` (the canonical bridge numerator),
  `r_j = Xhat_j mod D_j` (the keyhole residue), `ell_j` for the number of
  canonical lifts of `r_j` in `[0, 2^{A_j})` (with `2^{A_j} = Q_j D_j + S_j`,
  `0 <= S_j < D_j`: `ell_j = Q_j + 1` if `r_j < S_j`, else `ell_j = Q_j`),
  and `i_j` for the lift index of `Xhat_j` (so `Xhat_j = r_j + i_j D_j`).
  LEMMA 1 (single-rung fiber): the seeds sharing `r_j` with `nu` are exactly
  `{ nu + delta mod 2^{A_j} : -i_j <= delta <= ell_j - 1 - i_j }` — a run of
  `ell_j` consecutive integer translates. THEOREM 2 (ladder rigidity): under
  the ladder condition (LC) `ell_j + ell_{j+1} - 2 < 2^{A_j}` for every
  consecutive pair, two seeds `nu, nu'` satisfy `r_j(nu') = r_j(nu)` for all
  `j <= J` if and only if `nu' == nu + Delta (mod 2^{A_J})` with
  `-min_{j<=J} i_j <= Delta <= min_{j<=J} (ell_j - 1 - i_j)`; in particular
  the whole reading determines the seed exactly up to a run of at most
  `min_{j<=J} ceil(2^{A_j}/D_j)` consecutive integer translates, and the
  same statement holds for `J = infinity` with `2^{A_J}` replaced by the
  2-adic limit. [map: keyhole coordinate; no orbit content]
status: proved
tier: 0
lean: Collatz.L690.claim
depends_on: []
created: 2026-07-31T16:55:23Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/L690_keyhole_ladder_rigidity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/_index|derivation/]]: Tier-0 sharpening of the keyhole information ledger.  The residue family
read by the keyhole surface at every rung of a ladder determines the
2-adic seed exactly up to an additive integer translation from an
explicitly computable interval of at most min_j ceil(2^{A_j}/D_j) values
-- at most 7 on the pinned transport spine -- and the canonical lift
index at ONE rung restores exact faithfulness.  Exhaustive fiber tables
and a deep-ladder probe are executable beside the page.

[[theory/spine_potential/L690_keyhole_ladder_rigidity/evidence/_index|evidence/]]: Dispatcher running the rigidity lead's exhaustive certificates: the
single-rung fiber law and the ladder-rigidity interval over full residue
rings, with the planted-mutation audit failing closed.

***

## Significance

The rigidity layer of the keyhole coordinate: the reading family is a
faithful-up-to-bounded-translation coordinate, with the translation interval
explicit in rung data. Downstream consumers (the bare-spine composition's
reading-only reconstruction, the two-rung decoder, the intrinsics
characterization) stand on this row.

## Proof

The proof is Lemma 1 and Theorem 2 in this claim's
[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/_index|derivation package]]
(candidate proofs recorded there with the full argument, including the
converse direction and the `A_J -> infinity` upgrade); the content survived
the independent hostile verification cycle of the rigidity package,
graded on the record. The finite core of the mechanism is kernel-backed:
`Collatz.KeyholeRigidity.res_succ_iff` (the single-rung translate criterion)
and `Collatz.KeyholeRigidity.res_zero_eq_res_one` (the universal adjacent
collision) in
`lean/Collatz/SpinePotential/L690_KeyholeLadderRigidity/KeyholeRigidityCore.lean`
prove the one-step translate law and the unavoidable pair over `N`, with no
2-adic machinery; the whole statement above, Lemma 1 and Theorem 2 for finite
`J` and for `J = infinity`, is proved in
`lean/Collatz/SpinePotential/L690_KeyholeLadderRigidity/Proof.lean` over `Z_2`
itself.

## Scope and sign-site

Pure coordinate mathematics: no cycle kill, no divergence statement, no
TIF*/L527 progress, no sign spend — the `+1` enters nowhere because no orbit
is read. Consumers who attach orbit content must spend the sign at their own
transfer identity.

## How to verify

```sh
python3 evidence/main.py
```

The dispatcher runs the local derivation package's exhaustive certificate
(`derivation/evidence/main.py`) and its planted-mutation audit.
The kernel core builds with the corpus: `lake build` and
`lake exe audit --check` from `lean/`.

## Current standing

Proved, tier 0 — author-recorded. The derivation content survived one
independent fresh-context adversarial verification cycle (the rigidity
package's verification report, graded on the record); this card/statement
pairing has not itself been audited. The declaration named in the `lean:`
field, `Collatz.L690.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
states Lemma 1 and Theorem 2 (finite `J` and `J = infinity`) in full over
`Z_2`. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the tier stays as recorded.

## Roadmap

- [x] Exact statement, candidate proof, exhaustive finite certificates,
  kernel-backed single-rung core.
- [ ] Fresh-context adversarial audit of this card's statement pairing.
- [x] Kernelize Lemma 1 and Theorem 2 (the ladder-level statement) against
  this row.

**Next:**

1. An independent reviewer adversarially audits the card-to-derivation
   correspondence.
