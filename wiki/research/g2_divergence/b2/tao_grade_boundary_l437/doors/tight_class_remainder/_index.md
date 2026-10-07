---
name: research/g2_divergence/b2/tao_grade_boundary_l437/doors/tight_class_remainder
desc: |
  Open door: does the O(1)-slack tight class admit ANY divergent
  member? Two faces neither kill lemma covers -- aperiodic-itinerary
  families that spread their excess across boxes, and
  periodic-itinerary divergence inside a NON-SPLIT O(1)-tight member
  at Ax5-supplied depth. The absorption lemma is slack-limited, not
  shape-limited, and closes neither.
tags: []
sources: []
status: open
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T21:02:24Z
---

# research/g2_divergence/b2/tao_grade_boundary_l437/doors/tight_class_remainder

[[research/g2_divergence/b2/tao_grade_boundary_l437/doors/_index|..]]

***

**The question.** The claim's kill lemmas settle the periodic-ray
case: O(1)-slack per-box counting (any depth range containing a fixed
k >= 1) excludes every S*-type witness, and o(log N)-slack at full
depth excludes eventually-periodic-itinerary divergence intrinsically.
Whether the O(1)-slack tight class admits ANY divergent member at all
remains open, with two genuinely distinct faces:

1. **Aperiodic spreading.** A divergent family whose itineraries are
   aperiodic can distribute its log-many points below N across many
   depth-k words instead of concentrating in at most p of them --
   (beta-1) and (beta-2) both live off concentration and say nothing
   about spreading. No construction and no impossibility argument is
   on record.
2. **Non-split periodic divergence at supplied depth.** (beta-1)
   consumes tight counting at FULL depth k = ceil(log2 N), beyond the
   k <= (1/2) log2 N supply of Ax5 (equivalently Ax3) on
   [[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]]; (beta-2)
   needs the split S = S0 + R with S0 separately tight. A member
   whose base word-count deficits compensate a ray's log-excess
   inside the same boxes -- or whose ray points have in-member
   predecessors, breaking the split -- is excluded by neither at
   Ax5-supplied depth.

**Why the claim's tools stop here.** The ray-absorption lemma
((alpha-2) of the claim) is slack-limited, not shape-limited: it
shows N^(1/2)-grade slack tolerates every expanding ray but says
nothing at O(1) slack, so it closes neither face. The concentration
arguments are shape-limited: they need a periodic word to pigeonhole
into. Closing the door means either constructing a divergent
O(1)-tight member (settling the class boundary negatively for the
kill) or proving the tight class has an empty divergent set --
which, by the claim's (beta-3), would be a genuinely finer input than
anything Tao's argument consumes, and by
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] (a) and (c)
would have to coexist with O(1)-tight members whose model bad set has
positive density (badness and divergence are different predicates: S_W
is O(1)-tight with a bad set of lower density >= 1/5, and its divergent
set mirrors the genuine map's -- conjecturally empty, unknown).
