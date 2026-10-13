---
name: research/wall/format/windowed_format_infeasibility_l175/doors/kl_separation
desc: |
  Dormant door: a tree-internal certified version of the K-L
  separation. L175's consequence (iii) separates the certified
  C1 = 0 ceiling from the published Krasikov-Lagarias level-3 value
  by >= 0.001062, but only as arithmetic on a quoted literature
  constant. Upgrading it to a certificate needs a certified LOWER
  bound above 0.6102 on the level-3 value, which an exact feasible
  point of the K-L level-3 LP supplies; the open identity lemma is
  needed only to read that bound as the untruncated Perron value.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T22:38:15Z
---

# research/wall/format/windowed_format_infeasibility_l175/doors/kl_separation

[[research/wall/format/windowed_format_infeasibility_l175/doors/_index|..]]

***

**The gap.** Consequence (iii) of
[[theory/wall/format/L175_windowed_format_infeasibility/_index|L175]] says
the certified C1 = 0 ceiling sits at least 0.001062 below
gamma_3 = 0.6112620. The inequality is exact, but its right-hand
side is the Krasikov-Lagarias level-3 value AS PUBLISHED -- a
seven-decimal literature constant (the k = 3 row of Table 2 of the
Krasikov-Lagarias preprint read, a numerical bound the paper takes from
earlier work), not a certificate of this corpus.
The statement is therefore arithmetic about a quoted number; it carries
no warrant of its own, and the theorem it decorates is itself
author-recorded (tier 0).

**What upgrading it needs.** A certified LOWER bound exceeding
0.6102 on the level-3 value. An exact-rational feasible point of the
Krasikov-Lagarias level-3 linear program supplies one, bounding the
published constant's defining expression from below
([[research/wall/format/windowed_format_infeasibility_l175/leads/level3_perron_certificate/_index|the
level3_perron_certificate lead]]). The open identity lemma connecting
the untruncated operator's spectral radius to that expression is
needed only to read the bound as the untruncated Perron value. Both
are the untruncated-ceiling terrain's problems, not the windowed
format's: nothing in L175's potential or corner machinery reads the
untruncated operator or the Krasikov-Lagarias program.

**Why dormant rather than open.** No route within this claim's
objects leads to the missing bound; the door waits on terrain owned
elsewhere. It reopens the day a certified lower bound on the
untruncated level-3 value lands anywhere in the tree, at which point
the separation becomes a two-certificate corollary (that bound plus
L175's bigint ceiling digit).
