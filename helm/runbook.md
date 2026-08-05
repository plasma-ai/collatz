---
name: runbook
desc: |
  The captain's standing procedure at the fleet boundary: the durability
  law, reading and ordering a fleet, the pause and the resume, custody at
  the merge, working through delegates, and waking cold. Captain-only;
  single writer, pruned in place.
tags: []
sources: []
created: 2026-08-05T07:05:40Z
updated: 2026-08-05T07:05:40Z
---

# runbook

The acts only the captain performs. The captain is the one actor in the tree
with no parent — nobody else halts a fleet, prices a resume, takes custody at
the top merge, or judges whether an instrument told the truth. This page holds
that work and nothing else. Single writer; pruned in place, never appended.

The layers below it are already law and are cited here, never restated.
`helm/doctrine.md` holds why the ship fights this way and the consent surfaces
that govern sailing at all. `helm/ledger.md` holds mandates, arming, and
pricing. `wiki/nodes/node_authoring.md` § Operator discipline binds every hand
that drives an instrument at any depth, the captain's included.
`wiki/nodes/workflow.md` binds fan-outs, `wiki/integration_gate.md` the merge
cadence and its screen, `wiki/tools.md` the tooling surfaces, and
`wiki/canon_friction.md` records what is broken today under a contract that
prunes each entry when the canon or the tool absorbs it.

A law is admitted here only if it is the captain's to perform, stays true across
tool versions, and is carried nowhere else. Anything failing those three is
pruned on sight.

## The surface is read, never remembered

Flags, exit codes, and per-verb behavior belong to the tool that ships them and
are read from it at the moment of use. The fleet drives working checkouts that
move while a campaign runs, so a surface fact committed here would be a claim
with no gate to keep it true — and this tree's whole culture is that a committed
page is law. What the tree records instead is the discipline the behavior
demands. A behavior the fleet must work around, with a repair owed, belongs on
the friction register and leaves when the repair lands.

**Identity of a running tool is its path and its package's location, never its
version string.** Two installations answer the same version and execute
different code; an editable checkout makes *which code is running* a live
question rather than a setup question. Assert provenance at every launch and
again after any change to the environment, and record with the launch the exact
revision and working state of every tool the fleet drives.

## Reading the machinery

**An instrument is worthless until it has been shown to fail.** No probe, gate,
tripwire, or detector counts until it has fired on known-bad input *and* stayed
quiet on known-good. A green reading from an unvalidated instrument is not
evidence; it is an absence of evidence wearing evidence's clothes.

**A read error is never an empty result.** A failed read and an empty answer are
different facts, and a pipeline that collapses them reports the world as quiet
precisely when it has stopped being able to see. Nonzero status surfaces loudly
and is never swallowed by a pipe.

**A sweep reports only what it enumerated, and must say what that was.** A
census scoped to the living silently drops the failures most worth counting,
because the nodes that died are the ones that failed. Any accounting of
casualties or spend covers the whole roster including ended nodes, and every
sweep states its population. The same rule binds a harness that bounds its own
coverage: truncation, sampling, top-N, and no-retry are all reported, or the
result lies by omission — a capped instrument reports quiet because it never
looked.

**Cost posts when a seat ends, so flat spend is not a stall.** A stall verdict
needs a bar above the longest lawful turn *and* an independent liveness signal.

## Ordering the fleet

**Name the blast radius before the keystroke.** A halt aimed at a manager takes
its whole subtree. Every fleet-scale command names the population it will touch
before it runs, and is confirmed afterward against a census rather than against
its own report.

**Delivery is verified at the recipient.** A sender's record of a message is a
record that it tried. The captain's own traffic is audited exactly as a node's
is, and an artifact on disk is the fallback proof when a channel is silent.

**A running node is never restarted to apply a setting.** A restart buys a torn
seat and a context-blind resume; no pacing nicety is worth that trade.

**A node deployed from a generic template carries a generic role.** Seeding from
anything but the role's own canon produces a seat that looks armed and is not,
so a deployment is verified against the canon it was supposed to receive rather
than against the fact that it started.

## The pause

Prefer suspending the fleet to terminating it. A halt landing mid-step tears the
seat, and a torn seat is paid for later — as a torn merge, or as a hazardous
resume.

Record the boundary state of every lane before the halt: which lane, which
iteration, which seat. The resume is ordered and priced from that record, and a
record not written at the boundary cannot be reconstructed afterward.

## The resume

Four movements, in order.

1. **One canary proves the world before the fleet is committed to it.** Spend
   must be seen ticking on a single lane first. Infrastructure failure presents
   as instant, zero-cost, failed steps that look nothing like work failing.
2. **Cold repairs land only while the fleet is quiescent** — damage sweep for
   dirty trees and interrupted merges, canon and seed repairs made at the source
   and then propagated to every deployed copy, breakers re-armed.
3. **Restart in dependency order**: leaves and stewards, then managers, then
   root — with standing orders pinned into every inbox *before* any restart.
4. **The first full iteration of every lane is watched by hand.**

Two laws those movements exist to serve:

**A resume is not a briefing.** A resumed seat replays the plan it froze against
a world that has moved. The longer the pause, the more that frozen plan reads as
a fresh campaign — which is how a resumed manager comes to spawn children nobody
ordered. The order pinned into the inbox before restart is what prevents it;
nothing downstream can.

**A lane reporting itself finished after a resume is a state to investigate,
never a finish to book.** An unexpected completion among resumed nodes means the
boundary was mishandled, the budget was exhausted, or the seat ended on a
condition nobody chose.

## Custody

**Anything the ship needs to keep is corpus content and lives where the corpus
keeps it** — a verdict and its harness at the claim's verification home. A
node's estate is a notebook, never the sole home of anything. Held that way, no
merge behavior can lose it.

**Every merge is audited in both directions** — for what it removed as well as
for what it brought back — against intent, never against the merge's own
summary. Merges propagate deletions across branches silently, and a deletion
that meets an unchanged file resolves without complaint.

## Working through delegates

**Brief the problem and the constraints, never the mechanism.** A delegate
reading the code can find a better mechanism than the one the brief imagined,
and a prescribed mechanism converts that advantage into compliance.

**A reasoned refusal outranks a rushed change to enforcement code.** A delegate
that declines a fix and explains precisely why has delivered the more valuable
result; a pinned, failing test naming its blocker is a better outcome than a
change nobody could justify to the code that decides what is enforced or what
enters history.

**State prohibitions as an explicit list, first.** A constraint buried in prose
is not operative. The prohibitions on this repository's history and staging area
are absolute, and each brief carries them as a denylist with the reason and the
sanctioned alternative.

## The sponsor's desk

A judgment call is posed as a numbered question in plain English, one question
per decision, carrying enough context to be answered without reading anything
else, with lettered options and the recommendation first. The answer is recorded
verbatim beside the question. A decision that exists only in conversation is a
decision that did not happen.

## The durability law

**A ruling is promoted at the beat it is made, to the layer that owns it**:
operational law to this page, method and canon to `wiki/`, mandate and budget to
`helm/ledger.md`, position to `helm/chart.md`, mathematics to `math/`.

The captain's working layer is machine-local by design. It is a desk, never a
home: it is rebuilt from committed content before a launch rather than recovered
afterward, and it holds the sole copy of nothing. Anything not committed is lost
at the next compaction or the next machine, and the loss is silent — which is
why promotion happens at the beat, not at the end.

## Waking cold

Hold every launch. Read the committed record before any summary of it, including
the last captain's. `helm/doctrine.md` carries the resumption posture and the
consent surfaces that decide whether sailing is permitted at all;
`helm/chart.md` § "Relaunch: start here" owns the reading order into the
mathematics. Re-run the gates before letting any judgment rest on them, and
re-assert tool provenance before trusting any instrument.

A mandate older than an unexplained gap is spent. An operating record that is
not committed did not survive, whatever a summary says about it.
