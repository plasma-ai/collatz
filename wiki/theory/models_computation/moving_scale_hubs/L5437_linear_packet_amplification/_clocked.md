---
name: theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_clocked
title: "Exact dip ages do not linearize packet energy"
desc: "An ordinary-clock analogue of the packet-collapse failure retains exact ages and still requires quadratic source weights."
created: 2026-10-27T20:41:45Z
updated: 2026-10-27T20:41:45Z
---

# Exact dip ages do not linearize packet energy

This is an author-recorded finite counterexample for ordinary-clock energy.
It is distinct from the proper odd-fork statistic in the
[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_refutation|original packet-amplification refutation]].

Use the plus shortcut map, sources (1\le n<2A), and first dip below (Y).
Let (p_{r,u}) be the number of original sources whose first dip is at clock
(r) and value (u), including (r=0,u=n) for (n<Y). Define

\[
 h_s(a)=\sum_{r\le s,u<Y}p_{r,u}\mathbf1_{T^{s-r}u=a},\qquad
 z_s(a)=\sum_{r\le s,u<Y}\mathbf1_{p_{r,u}>0}\mathbf1_{T^{s-r}u=a}.
\]

Thus (z_s) replaces each packet by one source while preserving its exact
birth clock. Let (P_{\max}) be the largest packet whose future visits
([A,2A)) by an overall clock (H). The proposed inequality

\[
 \sum_{A\le a<2A}h_s(a)^2
 \le P_{\max}\sum_{A\le a<2A}z_s(a)^2
\]

is false. At (A=1024,Y=181,H=1127,s=54), the complete values are

\[
 P_{\max}=6,\qquad \sum_a h_s(a)^2=3087,
 \qquad \sum_a z_s(a)^2=482,
 \qquad 3087>6\cdot482.
\]

At the individual hub (1822), the masses are (h_s=35,z_s=11).
All original sources are reconstructed by the shared evidence; the list of
eleven contributing packet labels is also printed. The failure concerns
the constant-one linear factor displayed above. It proves no asymptotic
impossibility for other weighted estimates.

The valid replacement keeps packet squares. If (M\) bounds the number of
compatible packet labels in a clock/annulus cell, Cauchy gives

\[
 \sum_{s,a}h_s(a)^2\le M\sum_i p_i^2V_i,
\]

where (V_i) is the exact annular occupation after that packet's birth.
The [[research/models_computation/moving_scale_hubs/clocked_hubs|weighted population sketch]]
retains the still-open upper estimate for this selected overlap.

From the repository root, run the
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --clocked-only
~~~

The input `assets/clocked_witnesses.json` pins the domain and exact totals;
`util/clocked_population.py` reconstructs them without a cycle catalog.
No independent verification or tier promotion is claimed.
