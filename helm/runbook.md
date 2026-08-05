---
name: runbook
desc: |
  The captain's standing procedure at the fleet boundary: the durability
  law that routes a ruling to the layer owning it, reading a fleet as a
  population, the pause and the resume, and how a judgment call reaches
  the sponsor. Captain-only; single writer, pruned in place.
tags: []
sources: []
created: 2026-08-05T07:05:40Z
updated: 2026-08-05T07:05:40Z
---

# runbook

The acts only the captain performs. The captain is the one actor in the tree
with no parent and the only one who answers to the sponsor — nobody else halts a
fleet, prices a resume, or routes a ruling to the layer that must carry it. This
page holds that work and nothing else. Single writer; pruned in place, never
appended.

A law is admitted here only if it is the captain's to perform, stays true as the
machinery is repaired, and is carried nowhere else. All three, or it is pruned
on sight. The third test is the one that fails quietly: a law with no home is
not thereby this page's law, and `wiki/nodes/node_authoring.md` § Operator
discipline — the rules for whoever drives machinery at any depth — is where most
homeless operator law belongs.

The sibling helm pages divide the present between them. `helm/doctrine.md` holds
why the ship fights this way, the consent surfaces, and the resumption posture.
`helm/orders.md` holds the standing constraints every node and campaign operates
under. `helm/ledger.md` holds mandates, arming, and pricing. `helm/chart.md`
holds the position and the routes.

**What a tool does is read from the tool, not from this page.** The tree commits
tool surfaces where a gate keeps them true — `wiki/tools.md` is held honest by
the gate battery. The instruments the fleet is *driven by* ship from elsewhere
and no gate here can hold them, so a flag, an exit code, or a per-verb behavior
written down here would be a claim with nothing keeping it honest, on a page
whose whole authority is that committed text is law. What this page records is
the discipline the behavior demands. A behavior the fleet must work around, with
a repair owed, belongs on `wiki/canon_friction.md`, which prunes each entry when
the repair lands.

**Identity of a running tool is its path and its package's location, never its
version string.** Two installations answer the same version and execute
different code, and a working checkout makes *which code is running* a live
question rather than a setup question. Assert provenance before trusting any
instrument, and again after any change to the environment.

## Reading a fleet

**A sweep reports only what it enumerated, and must say what that was.** A
population is not a roster of the living: the nodes that ended carry the
failures and the spend most worth counting. Any fleet accounting states the
population it covered, and a census that silently narrows its own scope reports
a calm it never measured. The same rule binds an instrument that bounds its own
coverage — truncation, sampling, top-N, no-retry — which is reported, or the
result lies by omission. A capped instrument reports quiet because it never
looked.

**A status is a claim about one node; the fleet's state is the join of them.**
No single reading settles a fleet-scale question, and the captain's judgment
rests on the census as a whole, cross-checked against what the tree itself
holds.

## The pause

Suspending a fleet is preferred to terminating it: suspension is reversible by
design, while a terminated lane must be re-armed rather than resumed.

**Record the boundary state of every lane before the halt** — which lane, which
iteration, which seat. The resume is ordered and priced from that record, and a
boundary not written down cannot be reconstructed once the fleet is dark.

## The resume

Four movements, in order.

1. **One lane proves the world before the fleet is committed to it.** Bring a
   single lane up and confirm it is really working — buying real time, moving
   real state — before anything else sails. Infrastructure failure can look like
   work failing, and it fails every lane at once.
2. **Cold repairs land only while the fleet is quiescent** — damage sweep for
   dirty trees and interrupted merges, canon and seed repairs made at the source
   and then propagated to every deployed copy, breakers re-armed. The proving
   lane stands down before the repairs begin.
3. **Restart in dependency order**: leaves and stewards, then managers, then
   root — with standing orders pinned into every inbox before the restart, not
   after it.
4. **The first full iteration of every lane is watched by hand.**

**A resume is not a briefing.** A resumed seat carries a plan it made against a
world that has since moved, and the longer the pause, the more that plan reads
as a fresh campaign — which is how a resumed manager comes to commission work
nobody ordered. Pinning the standing order before restart is the captain's half
of the defense; whatever the harness does to re-present an inbox is the other
half, and neither is a reason to skip the other.

**A lane reporting itself finished after a resume is investigated before it is
booked.** A pause freezes work; it does not complete it. The usual causes are a
mishandled boundary, an exhausted budget, or a seat ended on a condition nobody
chose — but the rule is the investigation, not the list, and the check is the
lane's docket against the record written at the boundary.

## The sponsor's desk

A judgment call is posed as a numbered question in plain English, one question
per decision, carrying enough context to be answered without reading anything
else, with lettered options and the recommendation first.

The answer is recorded verbatim beside the question. A decision that exists only
in conversation is a decision that did not happen.

## The durability law

**A ruling is promoted at the beat it is made, to the layer that owns it**:
fleet-boundary procedure to this page, standing constraints to `helm/orders.md`,
mandate and budget to `helm/ledger.md`, position and routes to `helm/chart.md`,
method and canon to `wiki/`, mathematics to `math/`.

The captain's working layer is machine-local by design. It is a desk, never a
home: it is rebuilt from committed content before a launch rather than recovered
afterward, and it holds the sole copy of nothing. Anything uncommitted is lost
at the next compaction or the next machine, and the loss is silent — which is
why promotion happens at the beat and not at the end.

## Waking cold

Hold every launch until the record has been read. `helm/doctrine.md` carries the
resumption posture and decides whether sailing is permitted at all;
`helm/chart.md` § "Relaunch: start here" owns the reading order into the
mathematics. Re-run `tools gate` before letting any judgment rest on it, and
re-assert tool provenance before trusting any instrument.

Read the committed record before any summary of it, including the last
captain's. An operating record that is not committed did not survive, whatever a
summary says about it.
