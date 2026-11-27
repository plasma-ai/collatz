---
name: theory/models_computation/pair_trace/L7811_record_discount_counterexamples/_proof
desc: "Proof of L7811 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7811_record_discount_counterexamples/_proof

***

For \(Y\ge1\), retain only sources \(1\le y\le Y\) in \(f_{q,Y}\).
Positive carry and \(q^R\le1\) imply
\[
0\le f_q(w)-f_{q,Y}(w)\le\sum_{y>Y}y^{-2}\le1/Y.
\]
Consequently
\[
f_q(Tx)-g^8f_q(x)
\le f_{q,Y}(Tx)-g^8f_{q,Y}(x)+1/Y.
\]

The checker completes every source through 4096, retaining its exact rational
clock, record count and first-hit endpoint. Failure to complete raises an error.
For \(q=4/9,x=11\), its rational upper bound is
\[
-\frac{
25840344522288369952122916734744890740416375372374012963553091132026056552403593}{
12325096559236823503048483970124116864840247065937775598597461841538736220815753216}
<-\frac1{500}.
\]
For \(q=7/8,x=161\), it is
\[
-\frac{
92915827634773939643103090819396067116722945908777325526512041701385137985504791}{
619401133245942252268795354250326970625429870402157667927013899778437015140604837888}
<-\frac1{10000}.
\]
The entry point recomputes the fractions and checks these short bounds
without floating-point decisions or cached output. The completed
trajectories of11 and 161 establish noncyclicity.

For any fixed \(q<1\), L7808's sourcewise record-growth estimate gives
\(f_q(x)\to 0\): fixed original sources have unbounded record counts along
unbounded reached endpoints, and \(1/y^2\) dominates the sum.
Thus the failures isolate Bellman payment. Untested constants and
source-dependent clocks are not refuted.
