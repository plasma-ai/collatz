---
name: theory/g2_divergence/L14022_cost_of_a_time_shift/evidence
desc: |
  Check the small inputs, the bounds on the constants,
  the lift and the overlap accounting.
tags: []
sources: []
created: 2026-12-16T19:28:46Z
updated: 2026-12-16T19:28:46Z
---

# theory/g2_divergence/L14022_cost_of_a_time_shift/evidence

[[theory/g2_divergence/L14022_cost_of_a_time_shift/_index|..]]

[[theory/g2_divergence/L14022_cost_of_a_time_shift/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14022_cost_of_a_time_shift/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14022_cost_of_a_time_shift/evidence/main.py --quick
~~~

Both runs check the entry times through 128, the correction
inequality of Section 1 and the time coefficient of Section 4
in [[theory/g2_divergence/L14022_cost_of_a_time_shift/_proof|the proof]].
The full run tests the lift through 4096 and the signed
overlap bounds for $4\le b\le16$. The quick run tests the
lift through 128 and the overlap through $b=8$. For $b=4$
the difference equals $-1/21$. The lower bound in (5)
uses disjointness only at sufficiently large scales.
The checks take a few seconds or less and do not test
the asymptotic estimates.
