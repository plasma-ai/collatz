---
name: research/models_computation/transducer_dk_rederivation_l67/doors/refute_route_a
desc: |
  Walled door: the refutation program against the claim. Attack
  surface -- the trailing-pad closure (the one padding-sensitive
  operation), the independence framing, the exact |R_j| table, the
  wall location, fresh-oracle discrepancy hunting. Each attack ran
  and failed; the wall is the machine evidence re-run, a prose
  judgment rather than a theorem brick.
tags: []
sources: []
status: walled
created: 2026-07-23T16:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/transducer_dk_rederivation_l67/doors/refute_route_a

[[research/models_computation/transducer_dk_rederivation_l67/doors/_index|..]]

***

**Walled** -- by prose judgment, not by a theorem: the claim
is a finite machine-checked statement, so the wall is the evidence
itself, re-established on every run, plus the failure of every attack
below. A refuter who finds a fresh angle should push here first.

**The attack surface, catalogued.** The claim can be false in
exactly four ways, and each names its attack:

1. **The encoding bridge lies.** If any pipeline operation broke
   value-based acceptance, language equality would stop meaning set
   equality. The padding-sensitive point is unique -- the
   trailing-pad closure after composition/projection (_proof.md
   Step 1) -- so the attack is to exercise short-vs-padded encodings
   across compositions and hunt for a value-dependent discrepancy.
   Ran and failed: integer-only oracles feed canonical encodings, so
   any value-vs-word slack surfaces as an oracle mismatch; none
   found. The evidence keeps a mutation leg (skipped closure) that
   demonstrates the checks would see this failure mode.
2. **The isomorphism is an artifact of shared error.** If D_k^A and
   B_k shared a wrong ingredient, isomorphism would confirm nothing.
   The shared surface is the generic DFA infrastructure only; the
   attack is an independent checker with its own minimality, its own
   equality decision, and its own orbit oracle, importing nothing
   from either builder. Ran and failed: an independent second
   implementation confirms minimality, language equality against the
   certificate bundle, and orbit agreement, with negative tests
   (corrupted certificates rejected).
3. **The data rows are transcription noise.** The attack is to
   regenerate |T_rel|min, the |R_j|min table, the growth ratios, the
   wall locations, and the (3,+1)/(3,-1) identity from scratch and
   compare against the stated values. Ran and failed: regenerated
   values equal the statement's table exactly (ratios 2477/821 ≈
   3.02, 4435/943 = 4.70...; walls at j = 7/7/6 at count 400,001).
4. **The oracle range hides a high witness.** Agreement on a finite
   range plus isomorphism of minimal automata leaves no room for a
   divergence beyond the range (two equal minimal DFAs have no
   disagreement anywhere), so the only living version of this attack
   is against the ORACLE legs' coverage of the automata themselves:
   drive fresh exhaustive and randomized large-integer oracles
   against every certified automaton. Ran and failed: zero
   discrepancies, including random large inputs far beyond the
   exhaustive range.

**Why walled and not open.** Every named attack has been run to
completion at least once against the recorded artifacts and failed;
the evidence re-runs the load-bearing ones (1)-(4) deterministically.
No theorem excludes a future refutation -- the wall is the judgment
that this attack surface is exhausted for the stated finite claim,
whose whole content is machine-checkable on demand.
