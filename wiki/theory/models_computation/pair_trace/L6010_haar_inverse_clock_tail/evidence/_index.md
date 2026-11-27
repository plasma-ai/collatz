---
name: theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/evidence
desc: "Exact first-crossing cylinder unions and model-control arithmetic, with no independence assumption on arithmetic branches."
tags: []
sources: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:13:10Z
---

# theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/evidence

[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_index|..]]

[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/evidence/main.py|main.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/evidence/main.py
~~~

Default and --quick modes perform the same complete finite checks.
The program uses integer and rational arithmetic, the Python standard
library, and the repository tools harness. Runtime is normally below
ten seconds. It writes no files and fails on any violated obligation,
including under Python optimization.

The inverse binary tree is enumerated through depth 12 at thresholds
3/2, 2, 3, and 4. Each first-crossing word is converted to its full
ternary cylinder; the program computes both the union measure and the
sum of the measures, comparing the exact values stated on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_clock_models|model comparison page]].
It also checks the tilted mass bound, the three shared-digit pairs,
the independent model's moment supersolution constants, the exact
multiplier-five finiteness inequalities, and the self-inclusion control.

The written proof establishes the all-depth Haar statement. Neither
these finite calculations nor the independent branching model supplies
an actual-source improvement on every positive integer orbit.
