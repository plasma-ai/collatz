---
name: theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence
desc: |
  The reduction of section words is checked exactly for 3x+1.
  On the control map 3x-1, with three known cycles, sections with
  distinct labels are checked to be distinct functions. A printed
  comparison of disagreement counts with fair failure estimates
  is an observation on that map and proves nothing here.
tags: []
sources: []
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T09:24:30Z
---

# theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|..]]

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence/main.py
~~~

Allow one minute. With `--quick` the control table stops at
$2^{16}$ in place of $2^{21}$ and the run takes a few seconds. The
program uses Python integers and the repository checker. Only the
printed comparison uses random numbers, from fixed seeds.

**The map $3x+1$.** For each of the 301 pairs of a slope
$A=2^i3^j$ with $i+j\le4$ and an offset $0\le s<A$, the reduction
of clause (c) takes $i$ steps, ends at a slope $3^k$ with
$j\le k\le i+j$ and an offset in range, and $T^i(An+s)$ equals the
reduced form at every $1\le n\le40$.

**The control map $3x-1$.** This map has the cycles through 1, 5
and 17, so it has nonconstant invariant functions. The theorem is
not proved for it. The program labels every start through the
table by its cycle, following complete trajectories and assigning
no guessed label. It checks that the 40 sections $f(3^jn+s)$ with
$j\le3$ are pairwise different on $1\le n\le1024$, for the cycle
label and for each of the three basin indicators. It checks that
section words through depth three agree when their reduced pairs
are equal and differ when they are not.

**The printed comparison.** For each of eleven pairs
$n,3^a n+I$ put $H=\lfloor(N-I)/3^a\rfloor$, with $N$ the
table limit. The first column is the fraction of integers
$\lfloor H/2\rfloor<n\le H$ with unequal control labels. The
second estimates the fair failure probability at the nearest
integer to $\log_2 N/\gamma$. The fair simulation uses the plus
map with intercept $-I$, by negation of the inputs. In each
column the program also prints ratios to the value for the
pair $n,\ n+1$. No check reads these numbers. They test the
transported clause (b) at one finite scale on another map, and
the [[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_proof|proof]]
does not use them.
