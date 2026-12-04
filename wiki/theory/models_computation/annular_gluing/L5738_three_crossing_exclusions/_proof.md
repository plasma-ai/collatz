---
name: theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/_proof
title: "Three complete first-crossing source exclusions \u2014 proof"
desc: "Exact signed-shell source partitions exclude three specified integer anchors from the first-crossing class of a P16 failure."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# Three complete first-crossing source exclusions — proof

For each of the three integer anchors compute the actual
\(\lambda=F_z(H(z))\), and set
\[
M=\operatorname{iroot}_{225}\!\left(
 \left\lfloor(2^{8(\lambda+12)}-1)/z^{15}\right\rfloor\right),
\qquad D=\lfloor(\lambda+11)/3\rfloor.
\]
Every hypothetical failure in this class has an odd original source in
\([3080831,M]\) and reaches its anchor by depth \(D\).
Use the strengthened common-gain suffix options in L5737 and the exact
L5730 partition. Test the actual anchor equation before any pre-anchor
guard. A singleton is discharged by its own first comparison or complete
P16 window; it is never discarded merely because its residue is rare.

| Anchor z | lambda | M | D | Nonempty cells | Singleton checks | Full windows |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 32428961494589 | 737 | 13062743 | 249 | 139337 | 61985 | 2 |
| 28825743550745 | 745 | 16035070 | 252 | 222300 | 96541 | 2 |
| 102328708446629 | 872 | 337060149 | 294 | 3251121 | 1219149 | 23 |

The respective disjoint source counts by first-letter, envelope, and rank
cuts are \((2495478,2433494,61985)\),
\((3238560,3142019,96541)\), and
\((83494830,82275681,1219149)\). They sum to all 4990957, 6477120 and
166989660 initial odd sources. No pending cells, depth cuts, core cuts or
anchor hits remain. The retained checker regenerates every partition and
fails on any visit limit, incomplete child partition or failed rank check.

The bridge to the finite computation is exactly the two cited construction
theorems and the finite-core premise inherited by L5737. This is author
evidence, not an independently reviewed computational theorem. Native
occupied cycles do not meet the literal core/drift hypotheses; original
integer controls remain occupied before their rank tests.
