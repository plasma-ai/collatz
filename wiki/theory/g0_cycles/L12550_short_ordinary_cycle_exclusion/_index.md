---
name: theory/g0_cycles/L12550_short_ordinary_cycle_exclusion
desc: "Exact minimum bounds and finite stopping induction exclude ordinary odd periods below 8192."
tags: []
sources: []
id: L12550
statement: |
  Every primitive nontrivial positive ordinary odd cycle has at least
  8192 odd phases. For 1<=K<=8191 the exact cyclic product implies
  min_i x_i <= 4687852. Every odd start from 3 through 4687852 reaches
  a smaller positive odd integer under the actual accelerated 3x+1 map;
  strong induction therefore excludes a nontrivial cycle in that period
  range. The computational conclusion is author-recorded and uses exact
  integer arithmetic, with no linear-forms premise.
status: proved
tier: 0
lean: Collatz.L12550.claim
depends_on: []
created: 2026-10-29T20:48:16Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L12550_short_ordinary_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_proof|_proof]]: Complete author argument and qualifications for L12550.

***

**Standing.** Author-recorded, tier 0. The retained argument and exact computations have not received independent review.
The declaration named in the `lean:` field, `Collatz.L12550.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the card is author-recorded (tier 0).

The [_proof.md](_proof.md) gives the complete argument at the stated scope.



The [[research/g0_cycles/source_context_carries/_index|context-carry sketch]] explains the use of this auxiliary result and the remaining ordinary selection gap.

**How to verify.** Read the proof and run the full exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/evidence/main.py
```

## Roadmap

This result supplies its stated auxiliary conclusion. Useful ordinary carry selection and L526 remain open.
