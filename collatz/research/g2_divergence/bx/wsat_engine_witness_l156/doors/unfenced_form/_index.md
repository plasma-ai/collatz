---
name: research/g2_divergence/bx/wsat_engine_witness_l156/doors/unfenced_form
desc: |
  Walled door: the unfenced statement (W-SAT properness at EVERY
  admissible root, periodic allowed). Cannot work: five eps = -1
  periodic roots {10, 34, 68, 82, 136} break finite-sublevel
  properness -- the backward cycle laps contract (slopes 8/9 and
  2048/2187 < 1), piling infinitely many bounded-size nodes on the
  cycle labels -- and u0 = 2 at eps = +1 breaks label injectivity.
  The non-periodicity fence is the repair and is part of the claim.
tags: []
sources: []
status: walled
created: 2026-07-23T21:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/bx/wsat_engine_witness_l156/doors/unfenced_form

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/_index|..]]

***

**Status: walled.**

**The idea.** State the witness with no restriction on the root:
W-SAT(eps; C1, S0) at EVERY even genuine root u0 with 3 not dividing
u0 -- periodic roots included -- satisfies the engine hypothesis
set. This was how part (i) was originally pinned.

**Why it cannot work.** Properness and label injectivity both fail
at periodic roots, and the failure is machine-witnessed, not
hypothetical. At eps = -1 the admissible root 10 lies on the forward
3-cycle 10 -> 5 -> 7 -> 10; one backward lap (edges O, O, E) returns
label 10 with size mapped by the affine lap map
s -> (8/9) s + (20/9) C1, slope 8/9 < 1, so the label-10 nodes'
sizes converge to 20 C1 and some sublevel set is infinite. The
11-cycle through 34 (four even, seven odd members) does the same at
lap slope 2^4 (2/3)^7 = 2048/2187 < 1 for the roots 34, 68, 82, 136.
At eps = +1 the periodic root u0 = 2 (cycle {1, 2}) breaks the
injectivity step of the Ratio-Floor Lemma directly: the backward
tree revisits labels, so "labels are distinct positive integers" is
false as written. The walling is the counterexample family itself --
`evidence/main.py` verifies each root's periodicity and both lap
slopes exactly.

**What survived.** The ratio-floor COMPUTATION is unaffected (it is
per-edge); only the injectivity/finiteness reading needs the root
non-periodic. Fencing the root repairs everything: under
non-periodicity a repeated label forces the root periodic (two
distinct return times compose to a period), a contradiction. The
fenced form -- the claim of the parent page -- was minted directly
at the corrected scope; the unfenced form never entered the record
of proved claims.
