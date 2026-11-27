---
name: theory/models_computation/moving_scale_hubs/L5401_disjoint_dip_partitions/_proof
title: "Disjoint first-dip and last-dip hitting partitions: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Disjoint first-dip and last-dip hitting partitions: argument

***

Every hitter has either no low value before its first hit of \(a\),
or a unique last such value \(m\). Two possible last-low values cannot
occur on one path to \(a\); their predecessor sets are disjoint.
A predecessor of a selected \(m\) cannot have visited \(a\) earlier,
because \(a\to m\to a\) would be a cycle. Conversely every predecessor
of \(m\) is a hitter assigned to its last-low class. This proves the
last-dip equality.

The first value below \(D\) is unique, so its fibres are disjoint even
when their low labels later merge. The same nonperiodicity argument
prevents a selected first dip occurring after the first hit of \(a\).
A crossing from at least \(D\) to below \(D\) is an even halving step,
so it lands at least \(\lceil D/2\rceil\). All other low fibres contain
only their low initial value.

These identities do not give a decreasing-height upper recurrence:
the cutoff in \(P_m(a)\) is still \(a\); the first-dip count may wait
arbitrarily long, and its low label's eventual hit still has to be decided.
For the analogous identity without nonperiodicity, even in the natural
extended domain \(D\le a\), \(a=D=2\) gives \(E=2,H=1,L=\{1\}\)
and \(P_1(2)=2\), an incorrect right side of three.
