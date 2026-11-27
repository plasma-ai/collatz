---
name: theory/models_computation/pair_trace/L6006_predecessor_join_obstruction
desc: "Start 27 excludes both a universal equal-time equal-count predecessor rule and a universal strictly-before-descent join rule."
tags: []
sources: []
id: L6006
statement: |
  For shortcut T and A_t(n) its odd-input count, there are no
   integers 1<=n<27 and t>=0 with both T^t(n)=T^t(27) and
   A_t(n)=A_t(27). Furthermore the least t>=0 for which there exist
   1<=n<27 and s>=0 with T^t(27)=T^s(n) is 59, its first descent;
   T^59(27)=23=T(15). Thus requiring a smaller-source join strictly
   before first descent for every start is false even when length
   and odd count may change.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6006_predecessor_join_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_proof|_proof]]: Proof of L6006: Start 27 excludes both a universal equal-time equal-count predecessor rule and a universal strictly-before-descent join rule.

[[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/evidence/_index|evidence/]]: Complete finite-orbit certificates verify rigid and pre-descent join obstructions and control failures.

***

These are scoped obstructions to convenient predecessor suppliers.
They neither refute an arithmetic construction with different length
and odd count nor prove convergence. Any such construction must keep
its new source a positive integer smaller than the original one.

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/evidence/main.py`.

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.
