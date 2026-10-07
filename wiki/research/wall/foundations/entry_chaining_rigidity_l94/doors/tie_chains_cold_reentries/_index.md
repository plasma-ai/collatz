---
name: research/wall/foundations/entry_chaining_rigidity_l94/doors/tie_chains_cold_reentries
desc: |
  Open door: the realization direction L94 deliberately leaves
  open -- tie chains (cross- and same-cycle) and exhaustion-priced
  cold re-entries, the two channels to which the run decomposition
  reduces L65's entry-tracking gap. Killing infinite instances of
  either is exactly the residue of L65(iii).
tags: []
sources: []
status: open
created: 2026-07-23T20:45:00Z
updated: 2026-10-07T21:12:00Z
---

# research/wall/foundations/entry_chaining_rigidity_l94/doors/tie_chains_cold_reentries

[[research/wall/foundations/entry_chaining_rigidity_l94/doors/_index|..]]

***

**Status: open** (the residue of
[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]] (iii) after
[[theory/wall/foundations/L94_entry_chaining_rigidity/_index|L94]]'s refusal; the
constraint stack for attacks lives on L65's entry_tracking door --
this door records what remains specifically open here).

**What the claim kills, and what it leaves.** The run decomposition
proves every deep-arrival sequence factors into phase-matches (exact
ledger decay), ties (arrival depth >= H + 1 exactly where the lead
meets the local height), and exhaustion-separated cold re-entries
(>= d_i halvings each). The forbidden region -- deep in-horizon
arrival at a non-matching phase at a non-tie step -- is empty by
exact arithmetic. What the claim does NOT say is that the two
surviving channels are rare, short, or terminating:

- **Tie chains.** Nothing here bounds the length of a chain of tie
  handoffs, cross- or same-cycle. Ties reset depth beyond the ledger
  (witnesses on the claim page: the 27-orbit's same-cycle tie at
  depth 3 from ledger 2; the 15099-orbit's reset to depth 13 from
  ledger 2), so a divergence scenario riding arbitrarily long tie
  chains is unconstrained by L94 alone. What a tie does cost
  is positional: it fires only where lead(t) = H_t, finitely many
  phases per germ pair per horizon, so a tie-chain kill would have
  to count tie opportunities against the budget of L65(ii) -- and
  must consume 6-specific input to be admissible (5x+1 satisfies
  L94 in full).
- **Cold re-entries.** A post-exhaustion re-entry carries no germ
  constraint at all beyond its price: >= d_i halvings spent between
  arrival i and arrival i+1. Killing infinite cold-re-entry
  sequences is the entry-tracking problem itself -- the tracking
  condition of L65(iii) with the exhaustion cost as the only
  handle.

**What opening it would take.** A mechanism satisfying the full
constraint stack of L65's entry_tracking door (6-specific
consumption, no per-class congruence forms, positional read,
germ-inventory bound, entry-sequence tracking), specialized to one
of the two channels: either a tie-opportunity counting argument (the
tie condition lead = H is the positional read L94 contributes) or an
exhaustion-ledger argument charging cold re-entries against the
wedge price of
[[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]].
Both channels are realized in nature (the 27-orbit realizes both tie
flavors, and L94's run classifier realizes exhaustion events along
its test orbits), so any kill must be asymptotic, not configurational.
