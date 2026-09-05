---
name: research/models_computation/regular_over_approximation_l18/doors/refute_the_invariant
desc: |
  Walled door: the refutation program against the invariant --
  membership triangulation by three independent testers, diffing
  the parameter table against the stepper on every R-word to a
  length bound with a coverage guard, exact step-count prediction
  against the (delta) phase analysis, and boundary pressure on the
  halted-word set. All attacks run to ground; the bricks are the
  five-case closure proof and the re-realized machine legs with
  mutation controls.
tags: []
sources: []
status: walled
created: 2026-07-23T16:41:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/regular_over_approximation_l18/doors/refute_the_invariant

[[research/models_computation/regular_over_approximation_l18/doors/_index|..]]

***

**Status: walled.** Every attack below was run to ground. Where the
brick is a theorem it is the five-case analysis on
[[theory/models_computation/L18_regular_over_approximation/_proof|_proof]];
the machine legs are re-realized in the claim's `evidence/main.py`
with mutation controls.

**Attack 1 (break a membership tester).** The whole claim quantifies
over "w in R"; a biased tester would let a closure defect hide
behind a membership defect. Triangulate three independently written
deciders -- an anchored regular expression, a hand-rolled shape
parser, and a constructive enumeration of R by shape parameters --
and demand agreement on ALL words over {a, b, c} up to a length
bound, not just on R-members. Run to ground: the three agree
everywhere; the parser's canonical parse doubles as the (gamma)
witness, so a disagreement would have surfaced twice.

**Attack 2 (falsify a table row).** The (gamma) table is where a
closure proof leaks: a wrong successor row would leave (beta) true
on small cases while corrupting every downstream constraint harness
built on the table. Diff the parameter-table step against the raw
string stepper as WORDS, on every R-word up to a length bound, with
an uncovered-case guard that raises on any canonical parameter
combination the table does not handle. Run to ground: the table and
the stepper agree exactly and the guard never fires; the
corrupted-row mutation control (S3 appending i+2 instead of i+3)
shows the diff catches exactly this family of defects.

**Attack 3 (boundary of the halted set).** The claim's halted-word
inventory (empty, "a", "c"; "b" excluded from R) is load-bearing for
(delta): a halted word wrongly classified as stepping, or "b"
slipping into R, would break the descent counts. Check the inventory
against the length-< 2 convention on the exhaustive corpus. Run to
ground: the halted words of R are exactly the three claimed; "b"
fails all three shapes.

**Attack 4 (step-count drift in (delta)).** "Reaches a pure-a word
eventually" is weak; the proof claims EXACT counts. Re-derive the
phase analysis independently (per-shape landing word and step
count), predict, then simulate every R-word up to a length bound and
demand the first pure-a hit or halt occur at exactly the predicted
step with exactly the predicted word. Run to ground: zero drift; the
per-case counts of _proof.md (delta) match the simulation everywhere
tested. An off-by-one in the odd-i pivot (the one case that chains
four table rows) would have surfaced at length 3.

**Attack 5 (starve the language).** R could be silently too big
(weakening (delta)'s force) or too small (breaking (alpha) or
closure). The truncated-language mutation control drops the third
shape c(bc)\*a\* and demands closure FAIL -- it does, at case 2 of
the five-case analysis (S1(1, j) steps into the third shape), which
is precisely why the third shape is in R. Perturbed-production
controls (mirrored P(a) = cb, lazy P(b) = b) confirm closure is a
fact about D, not an artifact of the harness. One control taught a
sharpening rather than passing as designed: weakened tripling
P(c) = aa does NOT break closure -- the a\*-tails of the shapes
absorb any pure-a production, so R is a step-closed invariant for
the whole family P(c) = a^k -- and the harness pins that mutation
where it does bite, the exact (delta) descent counts.
