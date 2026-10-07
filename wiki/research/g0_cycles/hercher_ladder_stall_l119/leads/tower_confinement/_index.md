---
name: research/g0_cycles/hercher_ladder_stall_l119/leads/tower_confinement
desc: |
  Open lead: a recorded confinement observation on the per-m
  exclusion ladder -- through band ~100 the live tower is confined
  to K = a*q_43 + b*q_42 with K >= q_43 -- judged provable in two
  lines but never minted; conventions (band range, coefficient domain)
  must be pinned at mint time. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T00:00:00Z
updated: 2026-10-07T20:59:13Z
---

# research/g0_cycles/hercher_ladder_stall_l119/leads/tower_confinement

[[research/g0_cycles/hercher_ladder_stall_l119/leads/_index|..]]

***

**Status: open.** A **lead**, not a claim; tier 0. A durable
observation recorded on the per-m ladder
machinery that [[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]
anatomizes, kept so the mintable statement is not lost.

## The observation

Through band ~100, the live tower is confined to

> K = a * q_43 + b * q_42, with K >= q_43

(q_42, q_43 the 42nd and 43rd convergent denominators of log2 3;
q_43 = 205632218873398596256 is L119's stall value K >= q'). The
statement is judged "two-line mintable" from the
ladder's own fixpoint structure: the stall pins the floor at q_43,
and the reachable rung values above it are combinations on the top
two denominators.

## What it rests on, and what would upgrade it

It rests on the same per-m machinery L119 and
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136]] certify (the
fixpoint at q' = q_43 from L119, the CF/denominator quantization of
the rung values); the confinement statement itself is
author-recorded and unminted. Adjacent corpus data to reconcile at
mint time: [[theory/g0_cycles/L238_wedge_census_pin/_index|L238]]'s
m = 92 census lists seven K values, q_43 plus small sums of the
denominators q_37, q_39, q_40, q_41 (for example q_43 + q_39 + q_37),
and apart from q_43 itself none has the form a * q_43 + b * q_42
with nonnegative integers a, b (all seven lie in [q_43, 2 * q_43),
where that form gives only q_43, 2 * q_42, q_43 + q_42 and
3 * q_42, with q_42 = 127940101513462006853). So the mint must pin
exactly which object "the live tower" quantifies over (ladder rung
floors per band vs census cells) and the coefficient domain of
(a, b) before the two-line proof is written. Upgrade: the mint
itself -- state the confinement with the band range and conventions
explicit, prove it from the ladder recursion, and file it beside
L119's by-product rows.
