---
name: theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth
desc: "Polynomial growth on the map after deleting two exit rules."
tags: []
sources: []
id: L1203
statement: |
  Let Rprime be the prefix-mod-16 T7 system after deleting only
  f_7 R_14 -> R_7 and f_15 R_14 -> R_15. For every nonnegative integer
  weighted automaton value V on finite binary numerals, if V vanishes on
  multiples of 3 and is weak on every canonical T-step simulated by Rprime,
  then V(n)<=C(floor(log_2 n)+1)^d for some C,d and all positive n.
  [map: shortcut T; labels: incoming prefix residues modulo 16]
status: refuted
tier: 0
depends_on: ["L1200"]
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth/_refutation|_refutation]]: A legitimate two-rule preprocessing step leaves an exponentially growing automaton value.

***

The [counterexample](_refutation.md) is V(n)=n when n=7 modulo 8 and
3 does not divide n, and V(n)=0 otherwise. A digit-value automaton with
a residue-24 filter computes it. It is weak on every remaining canonical
step, but V(2^L-1)=2^L-1 for every odd L>=3.

The two deletions are legitimate scalar arctic and natural removals: only
R_q carries weight 1 for q not 7 modulo 8, and 0 otherwise. This rank
weakly orients all 163 rules and strictly orients exactly those two D copies.
It is preprocessing, not a termination proof. The counterexample is a
value automaton; it is not asserted to be an interpretation of the entire
rewrite system or a successful rank.

## Dependency roles

[[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|L1200 fixes the exact labelled rewrite system]].
[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|The E4 mask construction]] supplies a qualified repair,
under a stronger remaining-rule invariant.

## Standing

Refuted, tier 0, by the explicit author-recorded counterexample. No
independent verification tier is asserted.

## How to verify

Read the residue argument and the two-coordinate value matrix in the
refutation. From the repository root run `uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.  The checker verifies all 163 weak inequalities and exactly
the two strict exit rules in both semirings and both orientations.

## Roadmap

The stated universal implication is false. Retaining all 50 live dynamic
copies permits the E4 mask and restores the hypotheses of
[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|the guarded growth theorem]]; arbitrary earlier deletions
have no such warrant.
