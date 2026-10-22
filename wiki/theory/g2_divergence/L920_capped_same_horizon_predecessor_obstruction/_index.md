---
name: theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction
desc: |
  A sufficiently large actual (1^B0)^r prefix has no smaller capped
  predecessor of its endpoint within the same horizon. Arbitrarily
  large convergent whole-survivor examples exist for every B>=2.
tags: []
sources: []
id: L920
statement: |
  Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even x.
  For integers B>=2 and r>=1 put w=(1^B0)^r and H=(B+1)r.
  Suppose n>=6^H is an integer whose first H actual step parities form
  w, and put y=T^H(n). Every positive integer m reaching y in h<=H
  steps along a parity word with no run of B+1 ones satisfies m>=n.
  Equality for a nonempty path occurs only when h=H, the word is w,
  and m=n. For h=0, m=y>n. For every such B,r there are arbitrarily
  large n satisfying the hypotheses whose complete positive T-orbits
  reach one and satisfy v_2(T^t(n)+1)<=B for every t>=0.
  No divergent orbit is exhibited or excluded.
  [map: shortcut T; 1 denotes an odd step; depth v_2(x+1)]
status: proved
tier: 0
depends_on: []
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T07:01:59Z
---

# theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_proof|_proof]]: A terminal-zero word has a unique maximal capped gain; an exact
carry comparison excludes smaller predecessors, with integer
power-of-two completions giving arbitrarily large whole survivors.

[[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/evidence/_index|evidence/]]: Entry point for the shared exact SAT evidence, with the
claim-specific proof and finite-check limitations stated on its card.

***

## Significance and scope

This rejects the same-horizon predecessor supplier in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/inverse_surgery|integer inverse-surgery attempt]]. The
well-ordering consumer would be sound on a least capped divergent
start, but these convergent controls show that the proposed universal
supplier cannot provide it. Longer paths, other endpoints and
divergence-specific suppliers remain outside the obstruction.

The proof gives the gain maximum, an explicit carry bound, and actual
whole-survivor completions for all B,r. The finite inverse grids are
controls, not the parameterized proof.

## Proof

[[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_proof|The author-recorded proof]] gives the complete argument and its scope.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/evidence/main.py
```

This entry point runs the shared exact SAT checks. Its
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|coverage record]] separates
the rational certificate from finite controls and written proofs.

## Current standing

Proved, tier 0: author-recorded by Plasma AI.
No independent review or formalization is asserted.

## Roadmap

Nothing in this statement remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|all-depth SAT sketch]] retains the
separate termination or divergence-exclusion construction.
