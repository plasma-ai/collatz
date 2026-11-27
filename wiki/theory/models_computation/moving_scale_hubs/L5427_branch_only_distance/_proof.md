---
name: theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_proof
title: "The all-arm branching distance retains the three-cone floor \u2014 argument"
desc: "An exact ancestry decomposition leaves a separate branch-pair statistic, with all arm lengths and the same boundedness consumer."
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# The all-arm branching distance retains the three-cone floor — argument

[[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_index|Claim and standing]]

Every pair of distinct source parts with the same upper label has a unique
first common odd vertex \(v\). Its two prefixes are disjoint and its common
suffix contributes no distance. If one prefix is empty, that source is \(v\)
itself; the other source contributes its incoming distance to \(\ell(v)\).
The two orientations therefore total \(2s(v)\ell(v)\).

Otherwise the two prefixes enter \(v\) through different children. For a
child \(u\), \(L_u\) is the sum of all distances from sources in that
subtree to \(v\), including their final incoming weight \(\omega(u)\).
There are \(C(v)-h(u)\) sources through other children. Summing the distance
of each arm, in both orientations, gives

\[
Z_{\rm br}=2\sum_v\sum_{u\to v}(C(v)-h(u))
                  \bigl(\ell(u)+h(u)\omega(u)\bigr).
\]

No source is counted twice within a subtree: the complete exiting forest
is acyclic and the endpoints have distinct odd parts. The edge \(u\to v\)
is allowed only when its entire ordinary shortcut segment stays below the
upper boundary. Summing the two cases proves the asserted decomposition.

In L5419, the two chosen same-height populations come from distinct inverse
cones of the fixed \(w\). Their prefixes are nonempty and disjoint before
\(w\), and each contains its designated root. All pairs used for that lower
bound therefore belong to \(Z_{\rm br}\), with exactly the same distance.
Its exponent contradiction applies unchanged. This is a sufficient criterion;
neither a converse nor strict weakness relative to boundedness is proved.

The identity itself is valid for both control maps. Literal \(3x+1\) inverse
arithmetic and the boxed floor, at their retained standing, supply the lower
bound and separating exponent.
