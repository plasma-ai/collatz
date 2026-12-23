---
name: theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence
desc: |
  Exact sums from four with duration at most 10n and binomial
  tail bounds enclose the first four harmonic averages. Both
  the finite and the full averages decrease from two to three.
tags: []
sources: []
created: 2026-12-22T22:23:45Z
updated: 2026-12-22T22:28:15Z
---

# theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence

[[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_index|..]]

[[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes use
integers and rational arithmetic without data files. Full mode
covers $1\le n\le4$. Quick mode stops at $n=3$.

For the [[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_proof|harmonic widths in Section 6]],
enumerate every list $1\le t_1<\cdots<t_j\le10n$ at each
$1\le j\le n$. Take the successive differences from $t_0=0$
as inverse gaps starting at four. Keep integral paths, check
that the sources are distinct within each row and replay every
gap forward, adding two to the final gap to reach one. Require
all odd departures to exceed one. At $n=1$ the list of sources
is $5,21,85,341,1365$.

Use the exact row weights $w_{H_n}(n-j)$ on the reciprocal sums.
Before weighting, bound the omitted part of row $j$ by
$$
 \frac{(10/3)^j}{4\cdot2^{10n}}\sum_{i=0}^{j-1}\binom{10n}{i}.
$$
Under independent gaps of masses $2^{-g}$ the duration exceeds
$10n$ exactly when there are fewer than $j$ successes in $10n$
fair trials. The factor $(10/3)^j/4$ bounds the reciprocal weight
divided by the gap probability, as proved in Section 6.

The counts run in order from $j=1$ to $j=n$. The outer integers
satisfy $L\le10^6\widehat A_n\le10^6 A_n\le U$.

| $n$ | Counts | $L$ | $U$ |
|---:|---|---:|---:|
| 1 | 5 | 197286 | 197898 |
| 2 | 10, 30 | 336548 | 336585 |
| 3 | 15, 70, 212 | 193293 | 193296 |
| 4 | 20, 127, 525, 1588 | 194984 | 194985 |

Both modes check $\widehat A_1\ge3/20$, $\widehat A_2>1/3$
and $A_3<1/5$. This tests the early decrease at one. The
eventual increase, its onset, the fixed-width theorem and the
law on odd starts are outside the finite check.
