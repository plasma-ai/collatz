---
name: theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence
desc: |
  Exact signed prefixes, their lifts at 10,752 positive pairs
  and a comparison of the entry parents of 8 with the actual
  common sites. Quick mode covers 1,536 pairs.
tags: []
sources: []
created: 2026-12-22T23:08:51Z
updated: 2026-12-22T23:14:57Z
---

# theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence

[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_index|..]]

[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/main.py --quick
~~~

Allow about ten seconds for the full run in the repository
environment. Both modes use integer arithmetic without data files.

For the [[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_proof|affine prefixes]],
iterate the signed rule from $-241$ and $-1445$ for 15 and 39 steps.
Check the endpoints, odd counts, the lap from $-5$ and the fixed
point $-1$. For every pair of integers $Z\le z<2Z$ and
$L-W\le m\le L$ in each sample below, trace the two positive
paths to one. A path that fails to reach one within 20,000 steps
fails the check. Check $W^5\le L^3<(W+1)^5$, the left residue,
both affine displacements at every prefix date, avoidance of
$[1,85]$ there, the endpoints and counts and the agreement at
dates 15 and 18 of adjacent left paths.

Compare opposite entry through 5 and 16 with the path intersection
being exactly $\{8,4,2,1\}$. The column for 5 and 85 counts pairs
visiting these two targets in either order across the paths.
The final column counts values of $z$ giving at least two such
pairs. Quick mode checks the first row.

| $L$ | $\log_2 Z$ | $W$ | Pairs | First meeting at 8 | Via 5 and 85 | Repeated for one $z$ |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | 8 | 5 | 1536 | 142 | 53 | 13 |
| 43 | 9 | 9 | 5120 | 522 | 238 | 35 |
| 97 | 8 | 15 | 4096 | 642 | 256 | 21 |

The signed identities extend by the argument in the proof.
The positive samples check finite instances only. They establish
no convergence of averages, density or distribution of arrival times.
