---
name: theory/g2_divergence/L917_positive_residue_rewrite_simulation
desc: |
  Prefix-residue mixed-base rewrites preserve actual positive words
  and simulate the shortcut map exactly until one or the depth guard.
  An explicit lexicographic rank proves depth-one termination only.
tags: []
sources: []
id: L917
statement: |
  Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even x.
  Fix an integer B>=1 and M=2^(B+1). A valid word L a_1...a_s R
  starts at the exact integer 1. A binary b in {0,1} acts by p->2p+b,
  a ternary d in {0,1,2} acts by p->3p+d, and every digit is labeled
  by its incoming prefix modulo M. Binary and ternary symbols are distinct.
  Use the 6M rules b_q d_(2q+b) -> j_q c_(3q+j), where
  j=floor((3b+d)/2) is ternary and c=3b+d-2j is binary; the left rules
  L0_1->Lt_1, L1_1->Lf_1f_2, L2_1->Lf_1t_2, with f=binary 0
  and t=binary 1; and the terminal rules f_q R->R and t_q R->2_q R,
  the latter only for q not in {M/2-1,M-1}. All labels are modulo M.
  There are 8M+1 rules. They preserve the valid language, auxiliary rules
  preserve numerical value, and terminal rules realize exactly T.
  Every positive orbit avoiding -1 modulo M and never reaching one lifts
  to an infinite valid rewrite; every infinite valid rewrite projects,
  at its terminal steps, to such an orbit. Termination on all valid words
  is therefore equivalent to every positive orbit avoiding -1 modulo M
  reaching one. Auxiliary rewriting terminates by lexicographic rank
  (trit count, binary-before-trit inversion count). When B=1 every rewrite
  decreases (h(x), trit count, inversion count) in lexicographic N^3,
  where x is the value, h(x)=5x for odd x and h(x)=3x for even x.
  Hence the entire valid depth-one system terminates. No B>=2 termination
  is asserted. [map: shortcut T; depth v_2(x+1)]
status: proved
tier: 0
lean: Collatz.L917.claim
depends_on: []
created: 2026-10-21T06:59:27Z
updated: 2026-11-25T01:24:40Z
---

# theory/g2_divergence/L917_positive_residue_rewrite_simulation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_proof|_proof]]: Exact prefix and boundary identities give simulation on valid words;
auxiliary inversions and a parity-weighted value give depth-one descent.

[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/evidence/_index|evidence/]]: Entry point for the shared exact SAT evidence, with the
claim-specific proof and finite-check limitations stated on its card.

***

## Significance and scope

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/labeled_dynamics|positive-word interface]] retains
integrality and the exact positive boundary while supplying a sound
termination target. Termination is stronger than excluding divergent
capped orbits, because it would also exclude capped nontrivial cycles.
The result neither realizes arbitrary residue paths nor terminates
invalid strings. Its depth-one rank calibrates the interface; it does
not extend to depth two by assertion.

The rule identities, simulation and rank have written proofs. The
finite rule and word grids are controls for those proofs. The
four-coordinate feature implementation is not a source-style natural
matrix interpretation.

## Proof

[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_proof|The author-recorded proof]] gives the complete argument and its scope.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L917_positive_residue_rewrite_simulation/evidence/main.py
```

This entry point runs the shared exact SAT checks. Its
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|coverage record]] separates
the rational certificate from finite controls and written proofs.

## Current standing

Proved, tier 0: author-recorded by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L917.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); it states every part of the
claim, the rule count, the simulation and the depth-one rank included, and
proves it self-contained. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent review is asserted, so the card stays author-recorded
(tier 0).

## Roadmap

Nothing in this statement remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|all-depth SAT sketch]] retains the
separate termination or divergence-exclusion construction.
