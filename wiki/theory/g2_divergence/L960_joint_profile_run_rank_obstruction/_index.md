---
name: theory/g2_divergence/L960_joint_profile_run_rank_obstruction
desc: |
  A complete carry-circuit pump preserves both longest binary runs while
  making an expanding cycle of finite-window profiles. No coercive
  readout of their joint data can decrease on every depth-two step.
tags: []
sources: []
id: L960
statement: |
  Fix K,s>=1. For positive n, let P_K(n) record the first bit, all
  transition counts and the final state when its canonical binary word
  is read least significant bit first, with q initialized to the first
  bit and updated to (2q+b) mod 2^K. Let Z(n),O(n) be its longest
  zero and one run lengths, assigning zero to an absent digit. No
  real-valued function R(n)=F(P_K(n),Z(n),O(n),n mod 2^s) tends to
  plus infinity with n and satisfies R(T(n))<=R(n) for every n>=2
  with v_2(n+1)<=2. Nor can a function of those data into a well-founded
  strict order strictly decrease on every such step. The proof supplies
  a fixed r, finitely many actual positive 110 segments n_i(t)->y_i(t),
  t>=0, and integer offsets b_i with positive sum, such that all four
  run maxima are r, all endpoints are -5 modulo 2^s, and adjacent
  profiles match after t is advanced by b_i whenever both parameters
  are nonnegative. Each unit of t adds nine
  to every window-transition count. The matched integers need not be
  equal. This is an obstruction to a rank class, not a divergent orbit
  or a bounded-depth exclusion, and it applies at every larger cap.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L960.claim
depends_on: [L957, L959]
created: 2026-10-21T13:25:22Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L960_joint_profile_run_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L960_joint_profile_run_rank_obstruction/_proof|_proof]]: A finite quotient gives signed unit-boundary flows modulo a complete
carry circuit. Run-setting walks and bounded circuit decorations
realize them with fixed run maxima before the joint-data pump.

[[theory/g2_divergence/L960_joint_profile_run_rank_obstruction/evidence/_index|evidence/]]: Signed integer flows reconstruct a 36-leg positive profile cycle
with fixed longest runs. Complete-circuit pumps, actual guards,
canonical boundaries and exact joint-data matches are replayed.

***

**Dependency roles.**
[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|L957
supplies the integral carry lattice and its equal positive projections]].
The four explicit blocks in the proof of
[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_index|L959
set both run maxima on both sides of a multiplication-by-nine word]].
Both inputs are author tier 0.

The [proof](_proof.md) does more than combine two separate obstructions.
It constructs paths with the required joint data. A signed flow with
unit boundary is realized by a fixed run-setting walk, bounded-length
decorations of complete Euler circuits, and a short terminal path.
The complete circuit, rather than a constant-bit loop, supplies the
unbounded parameter. Its repetitions keep all longest runs fixed.

This rejects the joint signed-window and longest-run proposal in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
SAT construction]]. It covers arbitrary nonlinear readouts of the
specified data, not only finite maxima of rational costs. More general
ordered matrix products can distinguish the resulting words and remain
outside the claim. Restricting comparisons to a whole-future language
would require a separate proof that the actual orbit belongs to it.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L960.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. No independent review,
depth-two nondivergence theorem, or all-depth SAT exclusion is asserted.
The finite witness is a control for the uniform argument, not its
all-memory warrant.

## How to verify

Read the proof and its two stated premises. From the repository root,
run `uv run --no-sync python wiki/theory/g2_divergence/L960_joint_profile_run_rank_obstruction/evidence/main.py`.
The checker reconstructs finite positive words from retained signed
integer flows and checks their complete carry flushes, guards, profiles,
run maxima and pumping. It needs no solver.

## Roadmap

The stated joint-data obstruction has no remaining proof gap. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]] still owes an actual all-depth mechanism retaining information
beyond these data. The present claim supplies no orbit restriction.
