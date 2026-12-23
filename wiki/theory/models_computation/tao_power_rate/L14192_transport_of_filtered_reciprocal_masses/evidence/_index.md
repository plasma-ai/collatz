---
name: theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence
desc: |
  Check both layer identities by label at 18 height cutoffs,
  using rational arithmetic and prime valuations for the
  logarithmic weights.
tags: []
sources: []
created: 2026-12-22T22:24:36Z
updated: 2026-12-22T22:29:17Z
---

# theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence

[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|..]]

[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. The program
uses the shortcut step, integer arithmetic and rational weights.
It needs no input files.

For $Y=2^b-1,2^b,2^b+1$ with $3\le b\le8$, iterate every
$1\le x\le Y$ to its first visit to $\{1,2\}$, first exit or
first repeat. Group by the resulting label before filtering.
For each group check both
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_proof|identities in (7)]].
In the first, compare rational masses directly. In the second,
expand each $\ln n$ in prime logarithms and require zero residual
at every prime through $3Y+1$, an upper bound on all the arguments.
At $Y=256$ the paths $127,191,287$ and $79,119,179,269$
test the lower-half exit at $m_Y$ and the loss at $m_Y+1$.

The full run covers 1,512 starts counted with multiplicity,
276 cutoff and label pairs and 25,351 prime coefficients.
Quick mode takes $b=4,8$ only, with 816 starts, 144 pairs
and 18,084 coefficients. Neither mode tests the asymptotics
or supplies an example of an additional cycle.
