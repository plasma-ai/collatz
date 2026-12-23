---
name: theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence
desc: |
  Check twenty odd inputs, the new cycle, the two reciprocal
  moments, both quadratic ranges, four phase sums and a failure
  after one original odd return. The computations use fractions.
tags: []
sources: []
created: 2026-12-23T03:05:56Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence

[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_index|..]]

[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/main.py|main.py]]: ...

***

Run either command from the repository root. Both perform the full
check in a few seconds using integers and fractions without input files.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/main.py --quick
~~~

The [[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_proof|proof of the cutoff inequalities]]
reduces the computation to the two ordered lists and four sets of
odd inputs. Starting with a positive step, follow the old and new
paths from the twenty inputs to the first of $1,175$. Check the
cycle and the old path separating $85$ from $175$. For all starts
through $3000$ compute the first visit to either target, allowing
time zero. Check the longest wait, 137 steps, and the least start
visiting $175$. The bound $545738$ on the sites needed for the
finite graph applies to the paths from the exchanged inputs and
the inputs through $675$.

Compute the scaled sums through power three. For the correction
use the prefix polynomial on each interval between consecutive
edited sites. For each set of odd inputs sweep the binary phase,
updating the quadratic at every wrap. Check endpoints and all
interior stationary points, including the strict margins in the
four rows. Finally check the two steps from $233$ and its exact
contribution at $R=16384$.

The density statements, the reduction from all real cutoffs and
the conclusions for arbitrary invariant marks use the proof.
