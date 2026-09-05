---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/FORMULATION
title: P-3 formulation registered before the stage-(b) smoke computation
desc: |
  Stage-(b) pre-registered formulation — the mixed-base carrier, the
  local +1 deposit, and the smoke-test acceptance criteria.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# P-3 formulation registered before the stage-(b) smoke computation

## Route formulation (verbatim)

> Draft the stage-(b) rule schema on paper against the registered domain:
> the mixed-base carry rules for one multiplication step and the counter
> interface for one quota check, faithfulness tested by the same
> driver/audit pair already in evidence/.

The stage-(b) obligation is the “faithful finite local mixed-base auxiliary rule system plus the quota-counter interface,” with the nonregularity fence: no generation of `bin(3^D)` from unary `D`, no finite binary-only carry table pretending to close the dynamics, and no bounded counter in place of the quota.

## Testable sharpening

Represent `b_N` by exactly `D_N` ternary digits (leading zeros allowed), so the modulus `3^D` is represented by word length rather than by the nonregular binary word `bin(3^D)`. A hop appends the ternary digits for `3^d b+1`, then applies a finite-state base-3 long-division transducer for `q=2^e`, `e=1+d_next in {2,3}`. Its nondeterministic initial carry is `j in [0,q)`; only the unique branch with final remainder zero completes. A parity bit is accumulated from output ternary digits. The all-odd restriction continues only on parity one.

The quota tape is genuinely unbounded unary. Divide the registered credits by gcd 5: initialize it with `2000*slack` tokens, append 581 tokens on `d_next=2`, and require/delete 1419 tokens on `d_next=1`. Hitting the left boundary before 1419 deletions blocks that branch. The large finite constants are implemented by finite controller chains, not by bounding the tape.

The exact local rule schema, phase measures, and the one-round encoding lemma are stated in `RULE_SCHEMA.md` before execution.

## Pre-registered verdict

- `SCHEMA-DRAFTED-FENCE-LEGAL` iff: (i) every rule family has a finite alphabet/state set independent of D and b; (ii) the schema never constructs `bin(3^D)` and its counter tape is unbounded; (iii) a fresh stage-(a) producer and its independent audit pass; (iv) the schema emulator reproduces all 2,360 registered transitions exactly, with a unique accepting initial carry equal to stage-(a)'s j, output value/parity exact, the deleted-+1 mutation firing, and the quota-interface smoke checks passing.
- `FENCE-BLOCKED` iff any faithful rule requires states growing with D, global binary conversion of `3^D`, or a bounded quota tape.
- `INCOMPLETE` otherwise, with the first missing rule/faithfulness leg named.

This probe drafts and smoke-tests one transition schema only. It does not run SAT, produce a termination interpretation, prove extinction, or establish the full door-bar equivalence. Whole-run guard: 1,800 seconds; registered transition domain: the fresh 2,360-row stage-(a) driver domain.
