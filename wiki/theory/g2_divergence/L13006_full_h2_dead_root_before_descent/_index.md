---
name: theory/g2_divergence/L13006_full_h2_dead_root_before_descent
title: "A full-H2 root can expire before any actual descent"
desc: "A fixed positive source has full pd depth3 and a long prefix minimum, yet every possible payment of its chosen root lies in a certified empty price window."
tags: []
sources: []
id: L13006
statement: |
  For the ordinary positive shortcut-three orbit of
  N=(7*2^456-19)/11, the source is full-pd of depth3 and has H2.
  It first descends below N at cut956 and reaches1 at cut3177.
  The fixed original q0=N, initially paid at0 with C_a=1,C_v=2,
  has its upper value and leading bodies paid exactly at cuts0..730.
  Every such source value lies in[2^450,2^601). With c=1/2,
  C_J=1 and eta=15/16 there is no first complete comparison edge
  from this root at any cut, regardless of source support or block length.
  In particular full H2 and prefix minimumhood through root expiry do not
  force an extension or an actual descent by the root's deadline.
status: proved
tier: 0
depends_on: [L13004]
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# A full-H2 root can expire before any actual descent

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13006_full_h2_dead_root_before_descent/_proof|_proof]]: Complete author-recorded proof of L13006, with the finite and source-conditioned scopes separated.

[[theory/g2_divergence/L13006_full_h2_dead_root_before_descent/evidence/_index|evidence/]]: Regenerating exact checks for the declared scope of L13006.

***

**Standing.** Author-recorded, tier0. The entire convergent orbit and all root
payments are regenerated. This refutes a deadline-local rule, not AF under
full divergence and global leastness, and not an unrestricted later exit.

**Dependency roles.** [[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/_index|L13004 excludes every paid pair throughout the interval containing all root-paid cuts]].

## How to verify

Read the [proof](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L13006_full_h2_dead_root_before_descent/evidence/main.py`.
Default and `--quick` regenerate the complete trajectory in a few seconds.
The separate L13004 entry point regenerates the consumed empty-window
certificate; neither a saved trajectory nor a saved certificate is read.

## Roadmap

The finite counterexample is complete. A bank's death alone still does not
establish any actual source/H2 exit. A forcing proof must use its global
source assumptions in addition to the properties tested here.
