---
name: research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze
desc: |
  Open door: push the crash-stratum squeeze (iv) to everything the
  proof already buys. The proof's logarithmic floor kills ALL
  super-logarithmic prefix-discrepancy decay profiles, not only
  the linear ones the statement names; that strengthening
  graduated to its own claim, L111, with the exact liminf
  threshold -1/(6 log 6). What remains behind the door is the
  threshold itself: words within a bounded offset of the
  threshold line, and words above it, are untouched by this
  mechanism.
tags: []
sources: []
status: open
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T20:55:17Z
---

# research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze

[[research/wall/drift/quantified_drift_floor_l63/doors/_index|..]]

***

**Status: open** (the produced strengthening is landed and linked;
the residual -- words within a bounded offset of the threshold line
or above it -- needs input this floor does not have). Correction
(2026-10-07): this page formerly said that a word with liminf
D_p(w)/log p exactly -1/(6 log 6) is not excluded; L111's fence
spares only words within a bounded offset of the threshold line, and
the page now says so.

**The approach.** Clause (iv) states its exclusion for linear
prefix-discrepancy decay, but the proof is a floor, not a
rate-matching argument: D_p can fall no faster than
-(log n_0 + 1/2 + (1/6) log k_p)/log 6 along any divergent positive
orbit, and that display already contradicts every decay profile
that outruns logarithmic -- -p/log p, -p^eps, -(log p)^2 -- not just
-cp. An adversarial re-derivation of the claim observed this
surplus directly. By the discipline that statements never grow in
place (the verified statement is the verified statement), the
strengthening is a successor claim, not an edit:
[[theory/wall/drift/L111_superlog_crash_exclusion/_index|L111]] carries the full
sub-threshold exclusion with the exact liminf threshold
-1/(6 log 6).

**Where it stops.** The threshold itself is out of reach of this mechanism: the
floor's n_0-dependent constant absorbs any fixed offset, so a word whose
discrepancy stays within a bounded offset of the threshold line,
D_p(w) >= -(1/(6 log 6)) log p - K for some constant K, is not excluded (in
particular such a word with liminf D_p(w)/log p exactly -1/(6 log 6)), while a
threshold word whose offset below the line is unbounded can still be excluded
by the floor; and no realizability claim exists above the threshold. Pushing
past that line needs a genuinely different input -- a value floor (see the
[[research/wall/drift/quantified_drift_floor_l63/doors/value_floor_cap/_index|value_floor_cap]]
door), a window-discrepancy statement, or an upper bound on D_p, none of which
this page owns.
