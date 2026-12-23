---
name: theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/evidence
desc: |
  Check the progressions at step 16, the image estimate,
  all 5051 short windows and the transition to late dates.
tags: []
sources: []
created: 2026-12-23T04:47:24Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/evidence

[[theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/_index|..]]

[[theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/evidence/main.py
~~~

The default and `--quick` modes both take a few seconds
and run the complete integer and rational checks. The
program computes every $Y_k$ in the [proof](../_proof.md)
and the fraction covered by one earlier progression up to
rounding. It propagates the maximum counts from 570806
starts and adds the tail estimate to each short window.
It checks both phases at the two cutoff dates and the
integer comparisons for later dates. The progression
argument, infinite sums and implications from hitting
times are proved on paper.
