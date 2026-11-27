---
name: theory/g0_cycles/L10322_run_occupancy_surrogate/_refutation
desc: A 94-letter rational cycle passes every run-start and spacing minorant but is steep at its only record.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:45:01Z
---

# theory/g0_cycles/L10322_run_occupancy_surrogate/_refutation

***

**Verification record.** Author-recorded exact computational refutation;
no independent verification or integer counterexample is claimed.

Take the concatenated word

$$
W=(1,2),(1^4,2),(1^6,2),(1^9,2),(1^{14},2),(1^{21},2),(3,2)^{16},2.
$$

It has $K=94$, $E=149$, $D=2^{149}-3^{94}>0$ and fixed
values $y_i=N_i/D$, where $N_i$ is the affine numerator of the
rotation at $i$. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] computes all these integers directly and
checks distinctness, positivity above one, all ranks and gaps, every
maximal cyclic ascent-run bound and the product minorant. The only
homogeneous record is zero, its depth is 13, and its largest nonclosing
exposure is exactly

$$
\frac{1118382897859981938281684222059814953617737971698238230401084931}
{491332521321931648815516254641306469863454962988295386197655552}>1.
$$

Thus there is no flat record. This does not give a positive integer
cycle. At phase 89 the five-step outgoing window is $(3,2,3,2,2)$,
whose least ordinary source is 5165, while its actual rational vertex
is smaller. The actual-window source condition detects arithmetic that
the stated run-length inequalities omit.
