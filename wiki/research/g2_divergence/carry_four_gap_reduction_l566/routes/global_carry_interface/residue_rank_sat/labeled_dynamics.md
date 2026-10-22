---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/labeled_dynamics
desc: |
  Exact rules, projection and lifting on positive finite words, with a
  three-coordinate depth-one rank and its four-coordinate affine feature
  realization. The proof is uniform in the residue modulus; termination
  is established only at depth one.
tags: []
sources: []
created: 2026-10-21T06:46:04Z
updated: 2026-10-21T06:46:04Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/labeled_dynamics

The exact positive-word simulation and depth-one termination are
[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917, author tier 0]]. Its
[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_proof|proof specifies every rule, boundary and label]],
proves both simulation directions on the valid language, and checks the
sign convention. It consumes the mixed-base digit rules from the held
Yolcu--Aaronson--Heule source without relying on the unread theorem for
arbitrary strings or external termination certificates.

For the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|all-depth SAT sketch]], the held
interface is M=2^(B+1), exact positive initial prefix one, 6M exchanges,
three left conversions, M even terminal rules and M-2 guarded odd rules.
Every actual guarded orbit avoiding one lifts to valid rewrites. Labels
alone do not realize positive integers. A termination argument on all
valid words would also exclude capped cycles and is stronger than the
divergence target.

The depth-one rank is lexicographic (h(value), trit count,
binary-before-trit inversions), with h(x)=5x for odd x and 3x for even x.
Its four-coordinate affine feature calculation additionally tracks binary
count. It is not a natural-matrix interpretation in the source's order.
The rank provides a calibration, not an extension to B=2.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|shared exact controls]] test
the complete 33/65-rule catalogues, positive-word projection, guards,
rank and sign boundary. The next link is termination or another actual
positive divergence-exclusion mechanism for every finite B. No such
construction is supplied by the simulation itself.
