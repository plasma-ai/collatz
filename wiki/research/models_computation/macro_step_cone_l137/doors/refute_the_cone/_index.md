---
name: research/models_computation/macro_step_cone_l137/doors/refute_the_cone
desc: |
  Walled attack brief against L137: table re-derivation, sub-cone
  split probe, independent dual verification, independent
  re-decision, and normalization presses. The fresh-context review
  described on the claim card ran the program with zero breaches;
  no record of it is retained, so the claim stays author-recorded
  (tier 0). Its encoder/simplex and j%16 duals are preserved
  verbatim under evidence/verify/ as the frozen verify leg, re-run
  whenever this claim's verification is reassessed. The wall
  reopens on a failing dual, a SAT cell, or a demonstrated missing
  D-side table row.
tags: []
sources: []
status: walled
created: 2026-07-23T17:59:00Z
updated: 2026-10-07T21:10:42Z
---

# research/models_computation/macro_step_cone_l137/doors/refute_the_cone

[[research/models_computation/macro_step_cone_l137/doors/_index|..]]

***

**Walled record.** The five attack surfaces below, in decreasing
order of leverage, stand as the door's reopening program — that
program remains the door's value. Each surface carries what the
fresh-context review described on the claim card did when it ran
the program with zero breaches ("the verifier" below); no record
of that review is retained, so it warrants no tier and the claim
is author-recorded (tier 0).

1. **The tables.** Everything rests on the row tables being exactly
   the step relation on the invariant language. Attack: re-derive
   both systems' tables independently from the 2-tag productions
   and diff against this claim's tables; simulate words along full
   runs and check every state transition. This claim's own evidence
   already does the word-level cross-validation, and the D'-side
   emptiness survives even a spurious-row defect (a relaxation's
   UNSAT still yields emptiness), but a MISSING row on the D side
   would break exactness — the sharpest single target. The verifier
   extracted both tables by raw simulation on a 40x40 box and
   matched them against the claim's tables.
2. **The sub-cone split.** Exactness needs the residue splits
   u = M t + off to partition each guard region bijectively and the
   key residues to be constant per sub-cone. Attack: enumerate
   states in a box, compute Phi(pre) - Phi(post) directly from a
   candidate coefficient vector, and compare against the generated
   constraint evaluation — any state where the two disagree
   convicts the generator. (A box check cannot prove the split; it
   can refute it cheaply.) The verifier pressed states in a box and
   found no disagreement.
3. **The duals.** Re-verify all thirty committed certificates with
   an independent checker: regenerate the systems from an
   independent generator, match rows semantically (not textually),
   and check y >= 0, y^T A <= 0, y^T b > 0 in independent exact
   arithmetic. A single failing dual reopens its cell. The verifier
   confirmed all thirty on-disk duals under the independent checker.
4. **The decision claim itself.** Re-run the LP per cell with an
   independent encoder and simplex; a SAT anywhere in the grid
   refutes the claim outright (and on the D side would also
   contradict L138's localization with L139 Corollary S, which
   already empty every MS-Aff class — the falsifier gates in the
   original search harness were built for exactly that event and
   never fired). The
   verifier re-decided all 32 cells UNSAT with self-verified duals,
   including both j%16 systems, plus an 18-cell off-grid extension;
   the engine and its duals are frozen in-tree.
5. **The normalization prose.** (N1)-(N4) are the only steps
   between "the LP is UNSAT" and "the class is empty". Attack: find
   a per-shape-affine keyed MS certificate that survives outside
   the normal form — e.g. one with image bounded below but no
   common denominator trick, or a key pattern the global shift
   breaks. The proof's (V)-normalization argument closes each of
   these; a counterexample to any single step reopens every cell.
   The verifier pressed exactness and normalization with
   planted-SAT and corrupted-dual controls in both directions.

**The wall.** The brick is the frozen verify leg at
`evidence/verify/`: the verifier's encoder/simplex and both j%16
duals, preserved verbatim and re-run whenever this claim's
verification is reassessed. The door reopens on a failing dual, a
SAT cell, or a demonstrated missing D-side table row.
