---
name: theory/g2_divergence/L11816_postidentification_clean_checkpoints
title: "Clean pd checkpoints after source identification"
desc: "Complete smaller-source unions certify 37 clean shallow pd checkpoints for 77671 and 11 depth-zero checkpoints for 94959 after their binary identification clocks."
tags: []
sources: []
id: "L11816"
statement: "For positive shortcut T and d(x)=v2(x+1), D(x)=sup_{j>=0}(3d(T^j(x))-2j), call t pd when D(T^t(n))=3d(T^t(n)). For n=77671 the first meeting of its actual orbit by any positive m<n is at t=105, its first descent, to 59173. Exactly 37 clocks with 17<=t<105 are pd of depth at most two; the last is t=103 with value 236692. For n=94959 the first such meeting is its first descent at t=91 to 60218; exactly 11 clocks with 17<=t<91 are pd of depth zero, the last at t=90 with value 120436. Both sources have bitlength 17 and 11 ternary digits and reach the (1,2) cycle. Thus the budget (V+1)*(1+floor(log_3 n)) does not bound the number of clean pd checkpoints of depth at most V after binary identification: the first fixture has 37>33. No divergent ordinary source or general source-dependent budget is refuted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Clean pd checkpoints after source identification

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11816_postidentification_clean_checkpoints/_proof|_proof]]: Complete finite forward unions certify all inverse lengths, and periodic-tail envelopes certify every pd checkpoint over the full future.

[[theory/g2_divergence/L11816_postidentification_clean_checkpoints/evidence/_index|evidence/]]: Local entry point for the exact retained finite checks and their scope.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
and [[theory/g2_divergence/L11816_postidentification_clean_checkpoints/evidence/_index|local executable evidence]] state the exact scope.
No independent review or formal verification is claimed.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/_index|The whole-source joining sketch]]
uses this result to distinguish a complete search from an unproved supplier
for a permanent divergent H2 minimum. L528 remains open.

## Roadmap

The stated scoped result is proved at author standing. The separate
H2-dependent acquisition obligation remains open in the linked research sketch.
