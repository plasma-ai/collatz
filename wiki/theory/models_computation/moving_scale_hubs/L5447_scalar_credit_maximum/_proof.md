---
name: theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_proof
title: "Scalar pooled credit equals the complete potential maximum \u2014 proof"
desc: "Stage-causal scalar accounting removes repeated variation charges but leaves an explicit complete maximal bound open."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Scalar pooled credit equals the complete potential maximum — proof

***

Group every extracted contracting cell as one component, and every residual
packet as one component. Let \(P_j\) and \(S_j\) be the total positive
component changes and magnitudes of nonpositive component changes at stage
\(j\), after the first free block. Thus

\[
Q_{j+1}-Q_j=P_j-S_j.
\]

A cell deposits its net saving. Depositing its individual decreases while
ignoring its individual increases would not satisfy this identity.

Start a scalar bank \(B_1=0\) and cumulative unpaid charge \(A_1=0\).
All savings of a stage are available before paying that stage's charges;
there is no borrowing from a later stage. Define

\[
A_{j+1}=A_j+(P_j-B_j-S_j)_+,\qquad
B_{j+1}=(B_j+S_j-P_j)_+.
\]

Induction gives

\[
B_j=Q_1+A_j-Q_j,\qquad
A_j=\max_{1\le i\le j}(Q_i-Q_1)_+.
\]

Indeed substituting the first identity into the recurrence gives
\(A_{j+1}=\max(A_j,Q_{j+1}-Q_1)\); the bank identity follows in both
cases. Any stage-causal scalar account with nonnegative bank has cumulative
unpaid charge at least \(Q_j-Q_1\) at stage \(j\), even if some savings are
discarded. Its final cumulative charge therefore dominates this running
maximum. The displayed account attains it.

More generally, with zero initial credit, total positive charge \(P\),
withdrawals \(W\), and all undeposited, discarded and final remaining credit
counted in \(\mathit{Unused}\), conservation says

\[
D_{\rm net}:=P-W=Q_{\rm final}-Q_1+\mathit{Unused}.
\]

Initial credit \(C_0\) adds \(-C_0\) on the right. An upper bound
\(D_{\rm net}\le K\) is equivalent to
\(Q_{\rm final}+\mathit{Unused}\le Q_1+K\), not to a lower bound on
unused credit. For example the potential sequence \(10,9,K,8,0\),
\(K>10\), has optimal unpaid charge \(K-10\) and final unused credit
\(K\). Conservation alone neither supplies nor forbids a small upper bound
from additional arithmetic.

The [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|complete adaptive schedule]]
absorbs every original source at a first upper exit or its internal cycle
minimum. Thus \(Q_{\rm final}=R^{3/4}N(R,R^3)\), with one unit per
distinct initial integer. Cell savings are nonnegative by
[[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|the exact cell inequality]].
The positive variation of the whole potential is at most the total positive
residual charge. The [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|complete low-source payment]]
bounds its low part by \(2R^{27/20}\). Consequently

\[
R^{3/4}N(R,R^3)\le Q_1+A(R),\qquad
A(R)\le D_{\rm hi}(R)+2R^{27/20}.
\]

Since \(Q_1<R^{5/4}\), the cofinal hypothesis gives
\(N(R,R^3)=o(R^{21/32})\). The eventual hypothesis gives
\(N(R,R^3)=O(R^{5/8})\). Apply
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the distinct-climber implications]],
noting \(3(21/32)/(21/32-5/8)=63\).

No converse to the bound on \(A\) is proved. In a complete finite cohort at
\(R=32\), aggregate positive variation is strictly positive while the real
quarter-power maximum excess is zero. The evidence certifies both by integer
root enclosures. All ternary finite tests terminate, while the quinary control
has finite upper exits; no finite quinary trace is identified with divergence.
The scalar accounting itself is map-independent. The consumer uses the
literal ternary boxed predecessor floor.
