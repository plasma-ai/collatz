---
name: theory/g2_divergence/L961_complementary_matrix_rank_obstruction
desc: |
  Two exact positive carry families reject finite sums and maxima of
  nondegenerate complementary two-state ordinary matrix ranks, even
  mixing determinant signs, persistent modes and shear modes.
tags: []
sources: []
id: L961
statement: |
  Fix s>=1 and a nonempty finite family of ordinary two-by-two values
  H_j(n)=u_(j,r) A_(j,b_0)...A_(j,b_(ell-1)) v_(j,r), where the
  canonical binary word is read least significant bit first,
  r=n mod 2^s, and all boundary-vector entries are positive rationals.
  Each digit pair has positive rational scalar factors A_0=x C_0,
  A_1=y C_1. It is either C_0 with rows (a,c),(d,b), C_1=J C_0 J,
  J with rows (0,1),(1,0), with a,b,c,d>0 and
  kappa=(a-b)^2-(c-d)^2 nonzero, or the positive shear pair
  C_0 with rows (1,h),(0,1), C_1 with rows (1,0),(k,1), h,k>0.
  All displayed matrix parameters are rational.
  Take R to be the finite sum or maximum of the H_j, optionally
  including binary length as an additional summand or maximum entry.
  No such R tends to plus infinity with n and satisfies
  R(T(n))<=R(n) for every n>=2 with v_2(n+1)<=2.
  The proof uses actual positive 110 segments, not arbitrary residue
  paths. Their endpoints share residue -5 modulo 2^s and the output
  has one more bit. A period-six carry loop or a period-eighteen
  carry loop defeats the entire finite mixture. The conclusion applies
  at every larger cap, but excludes this rank class, not divergence.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L961.claim
depends_on: []
created: 2026-10-21T14:04:39Z
updated: 2026-10-21T14:07:03Z
---

# theory/g2_divergence/L961_complementary_matrix_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_proof|_proof]]: A common quadratic norm, with an alternating-bit change for the
second sign, gives strict loss on two input words. Exact carry loops
attain a largest component's rate on output and defeat finite mixtures.

[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence/_index|evidence/]]: Exact controls check the period-six and period-eighteen carry loops,
complementary words, common-norm identities, full positive boundaries
and rank increases for same-sign and mixed-mode examples.

***

The [proof](_proof.md) chooses one component's largest normalized
growth rate. Its preferred constant or alternating word is the output
of an exact multiplication-by-nine carry loop. Every component grows
strictly more slowly on that loop's input. Pairing the loop with its
complement cancels all unequal digit scalars. Thus changing the active
component cannot repair the comparison.

This decides the mixed ordinary-matrix proposal in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative|ordered
SAT construction]]. In particular it includes arbitrary mixtures of
the two symmetric determinant signs and positive shears. It also
includes strictly positive asymmetric complementary pairs with
nonzero kappa. Pairs with kappa zero, noncomplementary pairs,
higher dimensions and general max-plus products are outside the claim.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The uniform argument is
elementary linear algebra and exact positive-word simulation.
No independent review or bounded-depth nondivergence theorem is asserted.
The [[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence/_index|finite
controls]] supplement the proof; they do not exhaust its parameters.

The declaration named in the `lean:` field, `Collatz.L961.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

## How to verify

Read the proof, including its common-norm and finite-mixture steps.
Run `uv run --no-sync python wiki/theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence/main.py`.
The checker uses rational arithmetic and the retained positive-word
helper; no solver or external certificate is needed.

## Roadmap

No gap remains in the stated rank-class obstruction. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]] still owes a general all-cap mechanism or a proved restriction
on one actual whole-future positive language. These finite segments
do not constitute one infinite orbit.
