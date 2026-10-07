---
name: research/models_computation/m5_survival_lower_bound_l493/doors/c5_sharpness
desc: |
  Dormant door: the constant c5 is not sharp (about 1.6 percent
  below the estimated limit). The true limiting never-dip fraction
  at m = 5 (the limit exists, f being non-increasing and bounded
  below) is not pinned by the weight mechanism; sharpening means a
  better weight, a finer census, or a genuinely different tail
  bound. Nothing in this tree consumes sharpness -- the gap claim
  needs only positivity.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T22:34:08Z
---

# research/models_computation/m5_survival_lower_bound_l493/doors/c5_sharpness

[[research/models_computation/m5_survival_lower_bound_l493/doors/_index|..]]

***

**Dormant** (no consumer needs a sharper constant; the door
records where slack lives for whoever wants it).

**Where the slack is.** Three places, in decreasing size. (1) The
census: dmax(L) = floor((13L + 29)/30) charges every window the
worst case; the actual Sturmian word of slope log_5 2 realizes the
+29 slack rarely. A finer census (window-exact jump counts over the
actual word, or a better rational upper approximant of log_5 2 than
13/30) tightens B and hence D. (2) The weight: c = 17/13 was chosen
for clean arithmetic, not optimality; the contraction/growth
trade-off over c > 1 has a nonempty feasible region and an optimum
this page never computes. (3) The jump inequality: Step 2 uses
V_{j+1} <= (1 + c) V_j, discarding the subtracted boundary term
c g_j(0); keeping it couples the recursion but strictly improves
every jump step.

**What sharp would mean.** The monotone limit lim_k f(k) exists
(bounded monotone); whether it is positive is settled by this claim
(yes), but its value is open. A sharp lower bound program would aim
at the limit itself; note that f(600) ~ 0.17603 already bounds the
limit above by monotonicity, so the gap between c5 (~0.17319) and
the limit is under 0.3 percent of mass -- the mechanism is close to
the truth at the base point, and nearly all remaining error is the
slack in the tail bound D, the census its largest part. The
fresh-context review described on the claim card (no record of it is
retained; the claim is author-recorded, tier 0) placed the limit
with its own machinery: f(600) = 0.1760302... computed exactly from
a from-scratch g-recursion, deep-k estimates putting the limit near
0.176026, and c5 = 0.173192... -- so the constant is conservative by
about 1.6 percent in relative terms, and since f(600) exceeds the
estimated limit by only about 4e-6, nearly all of the slack is the
excess of the tail bound D over the true tail f(600) - lim_k f(k).

**Effort honesty.** Any sharpening spends exact-arithmetic compute
on a constant no theorem consumes. Open this door only with a named
consumer.
