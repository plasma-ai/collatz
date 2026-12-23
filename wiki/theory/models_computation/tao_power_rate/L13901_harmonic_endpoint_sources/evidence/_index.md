---
name: theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence
desc: |
  Compare reciprocal arrivals by direct enumeration, the
  signed source sum and cuts at two tilted minima. Check the
  contribution at the ordinary cycle separately.
tags: []
sources: []
created: 2026-12-22T21:26:24Z
updated: 2026-12-22T21:35:42Z
---

# theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|..]]

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence/main.py|main.py]]: ...

***

Run either command from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence/main.py --quick
~~~

Allow a few seconds. Both modes use exact integers and fractions
with the project evidence harness. Full mode takes dates $2\le n\le8$
and quick mode takes $2\le n\le5$. At each date enumerate positive
starts through $2^{2n}$ at times $n-1,n$ with common output cutoff
$2^n$. This range suffices since a step reduces the input by at most
a factor two. Compare every cell of the difference $D_n$, including
zeros, with both of the following constructions.

* Evaluate $K_i$ by (2) of the
  [statement](../_index.md) and sum the signed sources in (5)
  with the last position of each path retained. At $n=2$ add
  $B_2(4)=1/8$ at four. The row must be
  $(3/4,-5/8,-1/12,11/80)$. At larger dates the increment vanishes
  on the tested range.
* Enumerate inverse gaps at each cut $v$ in (6) of the
  [signed row proof](../signed_row.md), including the empty word
  and all initial halving runs. At tilt $1/b$ compare $x_i^b$
  strictly with $2^{H_i}v^b$ on the prefix and $2^d(T^dv)^b$
  weakly with $v^b$ at each suffix date $d$. The latter test
  implies $v\le 2^{n+\lceil n/b\rceil}$. Use $b=128,257$,
  checking $508$ cells per tilt in full mode and $60$ in quick mode.

At each date compare $D_n(1)+D_n(2)$ with the mass first hitting
one at $n+1$ by following the same starts. The starting range
also covers these hits since $2^{n+1}\le2^{2n}$. These checks
test the finite identities. They do not test the rates, the
existential constants or the convergence criterion. The numerical
power in (A) and (C) uses
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|the separate integer bounds of L14098]].
