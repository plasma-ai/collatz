---
name: theory/g0_cycles/L8678_localized_return_descent
desc: "L8678: A closed literal unit word with localized anchors is ordinary integral and gives strict descent when shorter than its integer source."
id: L8678
statement: >-
  Let one positive unit integer cycle have least odd period K.
  Suppose a cyclic list of actual integer source values X_j is given,
  and put y_j=alpha_j(X_j+1)-s_j with alpha_j>0 and
  alpha_j,s_j in Z[1/6]. Assume y_j>1 and for every j a specified
  positive-exponent literal unit word w_j sends y_j to y_(j+1),
  including the last-to-first boundary. If 0<k=sum |w_j|<K, their
  concatenation is a nontrivial positive ordinary integer unit cycle
  of least odd period at most k. Thus a nontrivial positive unit
  integer cycle of globally least odd period cannot satisfy these
  hypotheses. For one common chart alpha(X+1)-s and a source return
  (3^l X+C)/2^B, a target word of length l and sum B has the required
  affine identity exactly when its numerator is
  alpha(C+D)-sD, where D=2^B-3^l.
status: proved
tier: 0
lean: Collatz.L8678.claim
depends_on: []
created: 2026-10-28T11:35:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L8678_localized_return_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8678_localized_return_descent/_proof|_proof]]: A closed literal unit word with localized anchors is ordinary integral and gives strict descent when shorter than its integer source.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|return-decoder sketch]] explains its role in literal period descent.

**Standing.** Author-recorded, tier 0. No independent review or proof of L526
is asserted. The uniform source and decoder suppliers remain open. The
declaration named in the `lean:` field, `Collatz.L8678.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/_index|exact return, word and
control evidence]] from the repository root. The default command includes the
complete finite obstructions; the reduced mode does not check L8682.

## Roadmap

The stated conditional result or obstruction is complete at author standing.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|whole-target coverage and compatibility gaps]] are separate
obligations, not consequences of this result.
