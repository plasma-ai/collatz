---
name: theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling
title: "Constant-fiber rescheduling and reserve exhaustion"
desc: "Equal affine constants decode smaller literal sources, including a legal suffix when the replacement exhausts its ternary reserve."
tags: []
sources: []
id: L5281
statement: "In shifted coordinates E(a)=(a+1)/2 and O(a)=3a/2, write W(a)=(3^o*a+B)/2^L. If W is actual at U=3^i*w, i>=1, w>0, gcd(w,6)=1, and a length-L word V has the same B and o+delta odd letters with delta>0, then for delta<i it gives the canonical co-orbit source R/2^delta, R=2^i*w. For delta=i and w>1, odd-part normalization gives a payer of rank at most (w+1)/2<R; w=1 is impossible. For delta>i, reverse V until its first illegal odd inverse: after consuming i+o odd inverses and any subsequent even inverses, a remaining prefix of length r and constant B_rem gives the positive integer cut a=(w+B_rem)/2^r, prime to 3. It pays whenever B_rem<(2^(i+r)-1)w, with even cost at most that already reversed. The odd-count supports obey the exact two-branch constant recurrence and need not be intervals."
status: proved
tier: 0
lean: Collatz.L5281.claim
depends_on: [L5272, L5273, L5274]
created: 2026-10-27T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# Constant-fiber rescheduling and reserve exhaustion

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_proof|_proof]]: Equal affine constants decode smaller literal sources, including a legal suffix when the replacement exhausts its ternary reserve.

***

The [proof](_proof.md) is author-recorded, tier 0. The stated
scope does not settle the universal smaller-source supplier or Collatz.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L5281.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0).

**Dependency roles.** [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies faithful canonical endpoints and the unique parent return]]; [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274 supplies the complete weighted child grammar]]. The Lean proof uses [[theory/models_computation/source_elimination/L5272_restricted_sibling_roots/_index|L5272]] for the canonical-rank predicate.

## Roadmap

The stated proposition is proved here. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
explains its role and the remaining unchanged-source coverage gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The evidence scope]] distinguishes finite
witness checks from the written proofs for all parameters.
