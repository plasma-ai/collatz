---
name: theory/models_computation/moving_scale_hubs/L8717_uniform_pair_norm_four/_refutation
title: An eighteen-label return collision
desc: A positive vector on actual exits has first-two-term quadratic ratio 17/2.
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# An eighteen-label return collision

At \(A=512\), the eighteen distinct complete first-exit labels
\[
 593,728,566,620,674,530,548,584,638,
 656,719,518,572,581,626,644,668,752
\]
all have completed first exit \(1079\) at height \(1024\).
Each is an inhabited old exit. Give them unit mass and all other labels
zero. Then \(\|v\|_2^2=18\), \(\|G_{A,1}v\|_2^2=18^2\), so
\[
 \frac{Q_A(v)}{\|v\|_2^2}
 \ge1+\frac5{12}\,18=\frac{17}{2}>4.
\]
All later terms are nonnegative. The substituted vector is not the actual
full mass vector: that vector has \(Q_{512}/E_{512}<3\) in the complete
finite test. Thus the counterexample does not refute an actual-mass
comparison, the finite heavy supplier, or an unspecified eventual variant.
The checker reconstructs both complete partitions from literal integer paths
and verifies every old label and its common destination.
