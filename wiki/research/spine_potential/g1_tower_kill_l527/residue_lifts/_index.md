---
name: research/spine_potential/g1_tower_kill_l527/residue_lifts
title: "One-seed residue lifts and the cofinal obstruction"
desc: "A whole-target L527 sketch retaining nested dyadic lifts, the exact ternary quotient, and the open complete-chain arithmetic bound."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# One-seed residue lifts and the cofinal obstruction

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|evidence/]]: Self-contained integer and Fraction checks for the lift interface, terminating windows, packet obstructions, theta identities, and control cycles.

[[research/spine_potential/g1_tower_kill_l527/residue_lifts/interface|interface]]: Nested dyadic residues, ternary quotients, finite pd horizons, and the distinction between a prefix and one infinite integer realization.

[[research/spine_potential/g1_tower_kill_l527/residue_lifts/packet_arithmetic|packet_arithmetic]]: Exact pd-packet surplus, intermediate-bank charges, adaptive grouping failure, and the corrected uniformity quantifiers.

[[research/spine_potential/g1_tower_kill_l527/residue_lifts/theta_continuation|theta_continuation]]: Exact two-variable identities for a strict aperiodic ramp, their finite-closure obstructions, and the unresolved 2-adic value statement.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]:
no positive integer shortcut-Collatz orbit satisfies H1, the eventually-always
tending condition on depths at present-dominated times. This is an inherited
whole-target argument outside the Hankel construction. The cofinal lift
obstruction is equivalent to L527, not a weaker keystone.

**Standing.** The coordinate identities and the six linked obstructions have
author-recorded proofs. The complete-chain arithmetic estimate below is open.
There is no proof or refutation of L527 here, and no independent review of
the new results. Finite compatible words, a dyadic bank, and changing positive
realizers do not supply one finite positive integer realizing an infinite word.

## Whole argument

1. Suppose a positive integer orbit satisfies H1.
   [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies recurrent pd anchors and tending clearances]],
   and [[theory/g1_tower/L601_tape_infinitude_form/_index|L601 supplies the positional formulation and divergence implication]].
   The tending quantifier is essential; merely unbounded anchor depths do not
   assert H1.
2. Choose a sufficiently late pd anchor once and read the remaining reset
   tape with its fixed odd bank M. This one finite restart is legitimate
   because H1 is unchanged by removing a finite prefix. The
   [[research/spine_potential/g1_tower_kill_l527/residue_lifts/interface|exact lift interface]] identifies every cut's dyadic
   residue and ternary quotient. For this one M the least residues stabilize
   at M once 2^T exceeds M.
3. Eliminate intermediate non-pd anchors into positive odd packets.
   [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the positive packet toll bound]],
   and [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies Q_i=3d_(i+1)-2G_i>0 at successive late pd anchors]].
   Consequently the packet surplus is greater than delta*d_(i+1), where
   delta=(5-3 log2(3))/2>0. This is an inherited deduction, not a new
   density theorem.
4. **[GAP 1]** Prove a complete-chain arithmetic estimate for the same M,
   with error o(F_n), F_n=sum_(i<n)d_(i+1). One nonvacuously stronger
   supplier is the all-chain O(n) bound stated in
   [[research/spine_potential/g1_tower_kill_l527/residue_lifts/packet_arithmetic|the packet argument]]. Neither supplier is proved.
5. The positive surplus and the elementary height bound give a positive
   multiple of F_n as a lower bound for the supposed o(F_n) quantity.
   The fixed finiteness of M then yields a contradiction. This closing
   implication is proved conditional on step 4.

Restricting the missing o(F_n) statement to actual H1 chains makes it
equivalent to L527, because the converse follows vacuously from the absence
of such chains. Extending it to all actual chains makes it false on the
1--2 cycle. The stronger all-chain O(n) supplier respects that control;
its converse to L527 is unknown.

## What the tests decide

[[theory/g1_tower/residue_lifts/L3230_stabilized_pd_windows/_index|L3230 realizes finite pd/D3 windows after residue stabilization]],
so even global future-score labels on a finite window do not force a new
lift. The least-prefix realizer alone need not preserve those labels:
the bank M=5, seed 9, is the explicit scope counterexample.

[[theory/g1_tower/residue_lifts/L3231_proper_packet_subsum_valuations/_index|L3231 determines every proper subsum's valuation]],
but coalescing an initial segment retains the intermediate bank. Its exact
height cost is the joining-bank term in the packet argument.
[[theory/g1_tower/residue_lifts/L3232_positive_packet_grouping_loss/_index|L3232 rules out compressing diffuse ramps into sublinearly many positive groups without losing surplus]].
[[theory/g1_tower/residue_lifts/L3235_positional_packet_surplus_sharpness/_index|L3235 proves that all positional pd exclusions still permit the limiting surplus constant delta]].
These failures leave arithmetic of the complete one-seed chain as the missing
input; they do not prohibit a different arithmetic construction.

The [[research/spine_potential/g1_tower_kill_l527/residue_lifts/theta_continuation|strict Thue--Morse theta continuation]] is a
tested auxiliary family route. Its exact two-variable identities survive,
but [[theory/g1_tower/residue_lifts/L3234_shifted_theta_independence/_index|L3234 prevents natural finite linear closure]],
and [[theory/g1_tower/residue_lifts/L3233_finite_alphabet_qshift_periodicity/_index|L3233 excludes a finite linear q-shift equation for the signed component]].
Operator products, bilateral completion from the available phases, and raw
binary tail truncation do not produce the needed arithmetic value theorem.
Even that family's positive-integer exclusion remains open; arbitrary H1
has no Thue--Morse grammar hypothesis.

## Reopening condition

A continuation needs a specified arithmetic construction that controls the
complete compatible row without silently discarding intermediate bank height,
or eliminates the growing shifted values in the family route with a useful
dyadic-order versus height estimate. Repeating the same uniformity request,
or naming a finite functional system already ruled out here, does not supply
that construction. No credible construction through this gap is presently
given by this argument.

The [[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|self-contained exact evidence]] checks the finite
diagnostics and controls. It does not convert these scoped obstructions into
an exclusion of all integer H1 orbits.
