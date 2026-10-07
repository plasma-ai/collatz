---
name: research/models_computation/immortal_tag_configurations_l19/doors/refute_the_witnesses
desc: |
  Walled door: the refutation program against the witnesses and the
  census -- exact trace recomputation with minimality and
  distinctness, an independent census with third-cycle and guard
  tripwires, the successful attack on the original R-avoidance prose
  (repaired to the two-pattern criterion; conclusion unaffected),
  and grounding of every first-hit pure-a value. All run to ground;
  the bricks are exact finite computations re-realized with
  mutation controls.
tags: []
sources: []
status: walled
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T21:10:00Z
---

# research/models_computation/immortal_tag_configurations_l19/doors/refute_the_witnesses

[[research/models_computation/immortal_tag_configurations_l19/doors/_index|..]]

***

**Status: walled.** The claim is a bundle of exact finite
computations, so the attack surface is the harness, not the
mathematics: every attack below either re-derives a computation
independently or tries to catch the census lying. One attack
SUCCEEDED against a prose justification and is recorded honestly;
the statement carries the repaired criterion.

**Attack 1 (fake periodicity).** Recompute both traces from scratch
with an independent stepper: step^4(u) = u and step^40(v) = v, with
minimality checked as the absence of the start word strictly inside
the trace and, for the 40-cycle, all iterates pairwise distinct --
a period claimed as 40 that is really 8 or 20 would survive a bare
fixed-point check but not distinctness. Run to ground: exact
equality, exact minimality; the perturbed-word controls (all 20
single-letter substitutions of u fail step^4-return; all 28 of v
fail step^40-return) show the check cannot pass a wrong word.

**Attack 2 (a third cycle, or a silent cap).** The census claim
"exactly two cycles, zero unresolved" dies if any in-path repeat
falls outside the known cycles or if a step/length guard quietly
truncates a run. Re-run the census with tripwires that RAISE on
both events rather than tallying them, and triangulate the immortal
counts per start length (0 below 9; 486 / 3,888 / 10,692 at
9 / 10 / 11). Run to ground: zero tripwire hits, counts exact, every
immortal orbit lands in the two known cycles. The census covers
START words of length <= 11 only: a third cycle (period 120,
on-cycle lengths 15..32), found by an independent verification's
pump-family search, first draws start words at length 13, beyond
this census (the claim card's scope remark).

**Attack 3 (the R-avoidance prose).** The original justification --
"each loop word has an a-block strictly between b/c letters" -- was
attacked by classifying every on-cycle word against the two patterns
an R-word forbids. The attack SUCCEEDED: 9 of the 40 period-40 words
(v itself among them) have their a-blocks at the word ends, not
strictly between b/c letters. The mechanical conclusion (all 44
words outside R, by two independent testers) was unaffected; the
criterion in the statement and on
[[theory/models_computation/L19_immortal_tag_configurations/_proof|_proof]]
is the repaired two-pattern form, and the evidence pins the exact
9/35 split so a regression in either direction is loud.

**Attack 4 (ground the funnel).** Clause (iii)(b) leans on the runs
from a^k halting for every first-hit k <= 29; a wrong bound or an
unhalting a^k would corrupt the whole mortal classification.
Simulate D from a^k to the literal halt word "a" for every
k = 2..29 directly -- no appeal to any lemma -- and cross-check that
the T-orbit of each k reaches 1, confirming
[[theory/models_computation/L17_tag_system_equivalence/_index|the L17
route]] predicts
the same. Run to ground: all 28 runs halt at "a"; the bound 29 is
attained in the census and later pure-a words on a run can exceed
it (a^21's run passes a^32), so first-hit semantics is load-bearing
and correctly stated.

**Attack 5 (census harness vacuity).** Constants that reproduce
themselves are not a check. Two controls keep the census honest: the
scan re-run over all 9,840 words of length <= 8 with an EMPTY
known-cycle set completes with zero immortals and no tripwire hit,
so the mortal verdicts do not lean on the known-cycle list (no word
in that range reaches a cycle, so this control shows the third-cycle
wire raises no false alarm; it never makes the wire fire on a real
repeat) -- and the periodicity harness is proven sharp by the
mutant sweeps (every single-letter substitution of u and of v fails
its period-return; mirrored, weakened, and lazy production mutations
each break the period-4 cycle). A harness that passed any of these would be
quoting, not computing.
