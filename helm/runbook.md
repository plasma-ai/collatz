---
name: runbook
desc: |
  The captain's standing procedure at the fleet boundary: the durability
  law that routes a ruling to the layer owning it, reading a fleet as a
  population, the pause and the resume, how a judgment call reaches the
  sponsor, the launch rebuild from a fresh clone, what the heartbeat
  watches, and how a run ends. Captain-only; single writer, pruned in
  place.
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
   dirty trees and interrupted merges, canon and template repairs made at the
   source (the tracked template folders) and carried to every deployed copy by
   the harness, never patched in a node by hand, breakers re-armed. The proving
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

The captain's scratch is a desk, never a home. Nothing in it is part of the
record, its layout is the captain's own, and it holds the sole copy of nothing
worth keeping: whatever is uncommitted is lost at the next compaction or the
next machine, and the loss is silent — which is why promotion happens at the
beat and not at the end. The instruments the captain runs from that desk are
private to the captain and specific to the harness; the repository carries what
they watch (below), never the scripts.

## The launch rebuild

A campaign is rebuilt from a fresh clone and the two tool packages alone;
nothing else may be assumed. The order is fixed: the two tool packages first,
installed editable from their working checkouts (installing the corpus tools
first would pull a released wiki underneath them), then the corpus tools and the
repo-local hooks, then the harness's initialization; provenance asserted before
any instrument is trusted. The sponsor's go is recorded verbatim in
`helm/ledger.md` before any node exists, and every node's fill values are
checked against that text before its spawn — a go pasted forward from an earlier
run is a falsified consent. The heartbeat's baseline — the provenance of the
three checkouts and the binaries — is written before the first spawn and is the
launch record; the heartbeat itself is armed machine-locally and runs every
fifteen minutes for the life of the run.

## The heartbeat

Every beat reads the whole population and reports what it enumerated. It
watches: spend against each lane's cap, and any node no lane owns; the end
reason of every node that finished since the last beat; three instant zero-cost
failures at any node, which is the credit breaker — the account is dead and the
fleet pauses; every merge onto the mainline, swept for deletions and
resurrections of tracked paths; every resumed node, re-pinned with a fresh
inbox; template drift on every active node; any new audit order against a result
already at the two-cycle ceiling; and the deadlines in the captain's directive
ledger, gated grants included. A leg is trusted only after it has fired on a
known-bad case and stayed quiet on a known-good one; an instrument that has not
done both is worthless, whatever it reports.

## The end of a run

After the drain, the last merge-up, and the last true-up: one final beat, every
alert acted on; the tree clean and the gate green; every ruling of the run in
the layer that owns it, or dropped by a decision written down — anything durable
still only on the desk is a defect; the tree proven to stand alone (nothing
committed names the desk, the workspace, a log, or a machine); the desk deleted
whole; and the fresh-clone property proven — the gate green with no scratch
present at all.

## Waking cold

Hold every launch until the record has been read. `helm/doctrine.md` carries the
resumption posture and decides whether sailing is permitted at all;
`helm/chart.md` § "Relaunch: start here" owns the reading order into the
mathematics. Re-run `tools gate` before letting any judgment rest on it, and
re-assert tool provenance before trusting any instrument.

Read the committed record before any summary of it, including the last
captain's. An operating record that is not committed did not survive, whatever a
summary says about it.

A compaction summary is a structured state document — role and constraints, the
rulings with their file locations, the repository state, the remaining work in
order — never a narrative. Anything in neither a file nor that document is gone.
