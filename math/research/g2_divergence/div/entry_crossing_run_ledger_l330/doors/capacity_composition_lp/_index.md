---
name: research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/capacity_composition_lp
desc: |
  Walled door: close the floor by linearly composing the ledger's
  per-level counting capacities (an LP cut). Walled by an exact
  fence: the only binding constraint family is the sign-blind
  distinct-values pigeonhole, and an explicit hand-built flow
  satisfies every constraint with >= 1.78x headroom, so the cut
  class cannot close at any window size. Positive residue: a
  harness that closes the moment BOTH bands' entry caps are minted
  (either band alone leaves the LP unbounded).
tags: []
sources: []
status: walled
created: 2026-07-23T23:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/capacity_composition_lp

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/_index|..]]

***

**Status: walled.**

**The approach.** L330's ledger yields per-level counting
capacities: up-entry supply (b), crossing equalities (c), landing
parity (d), plus the block capacities of
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]](b).
The hope: some LINEAR composition of these capacities (an LP cut
over flow variables indexed by levels and channels) bounds a
divergent orbit's sustained demand below what divergence requires --
an accounting closure needing no new mechanism.

**The wall (an exact fence from the earlier record's later
verification work, recorded here as the door's obituary).**
Independent LP formulations at several granularities agreed
exactly: the optimal cut value is (J-4)/2 at every level-window J,
LITERALLY IDENTICAL for 3n+1, 3n-1, and 5n+1 -- the only BINDING
constraint family is the sign-blind distinct-values pigeonhole
(shadow price 2^{-j} per level), and deleting EVERY +1-aware entry
capacity changes nothing. Analytic permanence: entry-financeable
mass per level exceeds the pigeonhole mass for all j >= 3. A
solver-independent certificate seals it: an explicit hand-built
flow (a gap-1 bounce profile) satisfies EVERY constraint of the
class with headroom >= 1.78x, so no cut of this class closes at any
window size, regardless of numerics. The instrument is
constitutionally sign-blind; a closure from it would have been
wrong. (Source provenance: a decision census in the
program's verification material, negative in its strongest
pre-registered form; framing-grade citation -- any load-bearing
future use of its named lemmas must mint them first.)

**The boundary of the wall (two live residues, recorded exactly).**
(1) A crossing-telescope bonus: the DIV floor follows from weighted
DESCENT-LANDING mass alone -- up-entries never need independent
pricing; this sharpens where a future mechanism must aim (the
descent channel of (d), not the up-entry channel of (b)). (2) The
composition harness residue: demand relocates freely between the
bounded-gap band and the corridor band, and pricing BOTH at
2^j/j^{2+eps} collapses the LP to convergent -- a ready-made
closure harness the moment BOTH bands' entry-count caps are proved.
The quantifier is load-bearing and was verified the hard way in the
earlier record: a cap on either band ALONE leaves the LP value at its
sign-blind unbounded optimum -- demand simply relocates into the
uncapped band -- so a single-band cap buys nothing through this
harness.
Both live edges are entry-COUNT statements: they belong to the
spray residual carried as the spray_chain_pinning program door on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]].
