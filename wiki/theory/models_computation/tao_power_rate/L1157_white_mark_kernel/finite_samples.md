---
name: theory/models_computation/tao_power_rate/L1157_white_mark_kernel/finite_samples
title: "Exact finite enclosures for the white-point weight"
desc: "Thirty-four sampled dyadic enclosures and their limited interpretation; no maximum-frequency or asymptotic assertion."
tags: []
sources: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# Exact finite enclosures for the white-point weight

***

The [[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_proof|integer recurrence and tail enclosure]]
are evaluated at $\epsilon=1/256$ and $H=4n+32$ for
$n=40,80,160,320,640$. At each level the sample contains $\xi=1$ and
the five primitive residues
$2^{\lfloor n\log_2 3\rfloor+j}\bmod3^n$ for
$j=-16,-8,0,8,16$. At levels 80 and 160 it also includes two
frequencies found by a finite beam search for large relaxed entry budgets,
with penalties four and eight. These are 34 frequency-level pairs.
The exact frequencies and dyadic numerator endpoints are retained in
the evidence asset weighted_samples.json; no discovery search is needed
to rerun their checks.

Within this sample, the largest upper endpoint at every level occurs at
$j=-8$. Rounded logarithms of those endpoints are approximately
$-0.827395,-1.351530,-2.379263,-4.435800,-8.559431$ in increasing
level order. These displays are descriptive floating renderings; the
actual enclosures use only integers. They are not upper bounds for the
maximum over all primitive frequencies and support no limiting exponent.

At level 160, both relaxed-budget search frequencies have log upper
endpoints near $-10.55$, whereas the power sample's largest endpoint is
near $-2.38$. This finite comparison distinguishes the weighted
expectation from the worst relaxed-chain objective. It motivates retaining
the probability recurrence; it does not establish its uniform contraction.

The evidence independently enumerates all retained Pascal words at height
16 for $n=4,5,6,7,8$ and $\xi=1,2,5,31$ at $\epsilon=1/16$,
and compares their exact weighted numerators with the dynamic program.
The larger value of $\epsilon$ is used only in these indexing tests.
It is not imported into the separated-triangle mixing bridge.
