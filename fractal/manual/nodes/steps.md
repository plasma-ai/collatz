---
name: nodes/steps
desc: |
  The step-structure doctrine: what a step list is and the
  attached/detached distinction with PREPARE as its worked example, the
  fixed nine-step crew loop with its one structural condition, the
  attack, altitude, and proportionality invariants, the reserve-exit
  wind-down filing protocol, the literature license, the
  cache-optimality rationale for the pin layout, and the respect doctrine
  that governs the crew.
tags: []
sources: []
created: 2026-07-24T22:34:24Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steps

The doctrine for structuring a node's step list — the layer between the
node-type charter and the step pages. [[nodes/node_types|node_types]] names the
roles and pins each role's step inventory; the per-step pages under
`fractal/manual/nodes/` are the doctrine of the step files the templates under
`fractal/nodes/` carry. This page teaches how to read and work a step list: what
the list is and what its run modes mean, the fixed crew loop and the invariants
that bind it, why the pin layout is what it is, and the crew that holds it.
Every commissioned node works its list under this doctrine.

## What a step list is

A node's loop is its step files, run in filename order (`00-`, `01-`, ...) from
`$NODE_DIR/steps/`, each deployed from its type's template under
`fractal/nodes/` per [[nodes/node_types|node_types]]. The step list is that
inventory read as a design: an ordered sequence of seats, each seat carrying a
fixed run mode (attached or detached) and a fixed model pin. The pins are fixed
per [commissioning](../commissioning.md): pin changes are canon revisions, made
between campaigns from the operator's accomplishments ledger, never mid-run.
Fleet-wide evidence accrues in that ledger — the operator's own record, kept
outside the committed tree and read by no node; direction to running nodes
travels by radio, never through that ledger.

**Attached and detached, defined once.** An attached step runs in the node's
live loop cadence — interactive, operator-visible, part of the session the
operator can watch and steer as it happens. A detached step is dispatched to run
long and alone: nothing steers it mid-flight, and its product is collected at
the boundary — the loop touches it twice, at dispatch and at collection. This
paragraph is the sole definition; step pages carry only the pin
(`detached: true` in the step file's frontmatter) and never restate it.

What earns each mode follows from the definition. Detachment earns long,
self-contained work whose value comes from sustained, uninterrupted effort
against a brief that is complete at dispatch — a heavyweight PREPARE, a deep
ATTACK-I or EXPERIMENT run, an ATTACK-II or ATTACK-III pass over a finished
product. Attachment earns work whose value comes from judgment applied against
live state — the thread's radio contact (SYNC), planning, the review that
finalizes the iteration, management, the commit gate. A detached step cannot ask
questions, so its dispatching plan must pose everything it needs; an attached
step can, so it carries the steering. Run length is protected law: an attack
seat's step timeout (ATTACK-I, ATTACK-II, ATTACK-III, the scout's EXPERIMENT,
the steward's EXECUTE) is never set under 30 minutes, and a spawner lengthens a
child's max — up to about 2 hours — as the child demonstrates discretion at
choosing long against short work; long uninterrupted attack turns are where
breakthroughs happen, and nothing in this canon trains a node toward short ones.
The sizing mechanics are the crew MANAGE page's.

**Fence conflicts resolve toward containment.** When a plan's done-condition and
a step's containment rule name incompatible product paths, literal simultaneous
compliance is impossible, and the fence to keep is containment — the stronger
and the more checkable of the two. The step writes inside its containment rule
and records the divergence — the plan's named path, the actual path — in its
boundary artifact, where the downstream steps read it: a divergence recorded by
rule is what tells a conforming run from an improvisation.

**PREPARE is the worked example of an attachment choice.** The crew runs PREPARE
detached on fable-5 by design: orientation is the loop's highest-token,
lowest-judgment step — parent merges, diff sweeps, NODE.md re-reads — and
running it detached keeps the attached session's context for the mathematics.
Three disciplines make the detachment safe. PREPARE's product is on disk — the
deltas brief in the node's tmp, with its parked-conflict and trajectory records
in node memory; nothing rides session memory across the step boundary.
Substantive merge conflicts are PARKED fail-loud for attached PLAN — the
deterministic rules apply detached, judgment never does. And PLAN spot-checks
the brief against raw diff stats, so a thin brief is caught before it steers the
iteration. A node whose briefs keep missing load-bearing deltas records the
misses in its memory and radios its parent — canon-revision evidence for the
operator's ledger, never a license to re-pin mid-run.

## The fixed crew loop

The crew loop is nine steps, fixed:

- `00-PREPARE` — detached, fable-5 — orientation: merges and the deltas brief.

- `01-SYNC` — attached, fable-5 — the thread's one radio contact: inbox read and
  answered, feed scanned, directives held in-thread for PLAN.

- `02-PLAN` — attached, fable-5 — the pose, the pricing, the delegation
  contract.

- `03-ATTACK-I` — detached, gpt-5.6-sol — one full-force attempt at the posed
  sub-problem. The three attack movements are numbered, never named,
  deliberately: ATTACK-II and ATTACK-III are continuations of the attack under
  inheritance, not review steps — verification is each movement's floor, never
  its ceiling. The deployed filenames and model pins identify the seats.

- `04-ATTACK-II` — detached, opus-5 — the attack continued under inheritance:
  claim-complete verification of the attack product at its stated rungs, then
  the remaining distance attacked in full.

- `05-ATTACK-III` — detached, fable-5 — the anchor attack: inherits the assault
  and the verdicts, verifies what it stands on, and finishes the job.

- `06-REVIEW` — attached, fable-5 — the finalizer: the adversarial audit first
  (the central claim, hunted refutation-first), then the wrap-up — filing,
  grade, steer, memory, the fingerprint.

- `07-MANAGE` — attached, fable-5 — subtree census, spawning, steering (required
  unless the node is a leaf).

- `08-COMMIT` — attached, fable-5 — the commit and the gated finish.

Effort is pinned in every step file beside the model, set by the seat: the
attack seats — the crew's ATTACK-I, ATTACK-II, and ATTACK-III, the scout's
EXPERIMENT, the steward's EXECUTE — run `effort: max`, the proven depth for the
long detached grinds, and every other seat runs `effort: xhigh`. The loop is
fixed: no menus, no optional steps, no per-node reshaping — a crew node's steps
are these nine files, and a leaf's are eight. The one structural condition is
MANAGE: required unless the node is a leaf, decided by structure, never judgment
— a node with children, or a spawn allowance it may yet use, keeps it; a leaf
has nothing to manage, and its seed drops that one file. REVIEW is
unconditional, and its audit movement runs first in every iteration, however
small: law compliance is not a judgment call.

Two cold inheritance passes sit in the attack, and they answer the same charge
at different depths: ATTACK-II verifies every claim of the attack product at its
stated rungs and then attacks past them — the grind and the extension;
ATTACK-III spot-checks the convergence record, verifies at full depth everything
its own attack stands on, and finishes — the anchor. The second depth is owed to
load-bearing products — anything another node or team consumes, or that is
headed for verification; for a product nothing else builds on, PLAN records the
single-check call and ATTACK-III adopts the convergence verdicts after its
spot-check — one internal check, the captain's call per iteration, on the
record. The adversarial audit is REVIEW's first movement, run attached before
anything files: it picks the central claim of the iteration's product and hunts
the break — the law — its independence carried by the two fresh passes upstream,
not by a cold session of its own. None of these substitutes for another, none
repeats another's work, and none earns a tier.

ATTACK-I, ATTACK-II, and ATTACK-III carry one charge in three seats: solve the
problem in full. The names differ so an operator can read the loop at a glance;
the difference in the work is inheritance — ATTACK-I opens cold on the pose,
ATTACK-II inherits the assault and must verify every claim before standing on
it, ATTACK-III inherits both and anchors the finish — the filing pen is
REVIEW's. None of the three is a janitor for the one before it.

The fixed order carries one filing consequence, and the rule rides with it: the
filing seat (REVIEW) runs before the subtree-intake seat (MANAGE), so a filing
whose inputs still live on unmerged child branches cannot lawfully land in the
same iteration. The blessed shape is read-only screening plus an explicit intake
handoff — REVIEW screens the child branches without merging, records the handoff
for MANAGE, and the filing lands in the iteration that holds the merged bytes —
and a manifest or commission that conditions filing on merged children orders
its conditions against this loop rather than asking one seat to break it.

Because the loop never varies, an iteration's price is a constant of the design:
five attached seats (a leaf's four) on one cached thread, one agent invocation
each (sync mode is retired — its per-step sync invocations are replaced by the
single SYNC seat, and the detached dispatches still interrupt the thread and
re-write its cache prefix across the gaps), plus four detached line items priced
individually against the posed attack. PLAN prices magnitudes, never shapes. The
same constancy prices children: a crew child's `--max-cost` is a whole number of
fully priced iterations plus wind-down and reserve — a crew that can die between
ATTACK-I and ATTACK-II wasted the attack.

## The attack invariant

Every crew node, root to leaf, attacks its problem every single iteration. The
best managers do the job themselves: no node is just a manager, and the attack
is where decomposition insight comes from — a manager who has not fought the
problem this iteration is designing children from memory. The doctrine already
holds this for door nodes — "door parents still solve their own door: ... the
door's mathematics remains the parent's own primary work every iteration"
([doctrine](../doctrine.md), Doors and graves) — and the fixed loop holds it
universally. ATTACK-I scales rather than omits: a heavy-MANAGE iteration attacks
lightly, but a crew never ships an iteration with zero object-level contact —
PLAN poses the iteration's attack sharply, never excuses one. Delegation
suspends nothing: children in flight are the one wait-shaped state the loop
actually meets, and the law for it is that the parent solves and verifies while
they fly — its own docket's open remainder, the children's filed-but-ungraded
product, refutation attempts on open claims in its scope, the literature read
against the standing pose. Until the problem is solved every node has a job: an
iteration that merely watches child lanes is a skipped attack, never a light
one, and the finish path cannot open over active children anyway (COMMIT's gate
counts them), so the laps between a spawn and its landing are attack iterations
by design, not a queue. The only exits are the finish path (COMMIT's gates over
a done problem) and reserve mode, whose law is the node seed's `RESERVE.md` —
fractal's reserve mechanism; the `fractal` skill documents it — never a step
file's.

**Ordered signals are unconditional.** A signal an operator or commissioning
directive orders — a DRAINED radio at drain, a closeout notice at finish, an
escalation a seed's terms require — is an obligation of the ordered node
regardless of its position in the tree: no template conditional, parent shape,
or finish path variant excuses it, and a regenerated or hand-authored step file
that reintroduces a conditional around an ordered signal is a defect graded as
one. The operator's artifact verification — reading closeout commits for what
the radio should have said — is the operator's fallback, never the sender's
excuse.

A reserve exit uses one private handoff protocol. The reserve window is a
buffer, not a guarantee: children spend against the same ceiling while wind-down
runs, and a timeout can skip the remaining seats. A winding-down seat cannot
assume that its audit and commit seats will run. It preserves only product whose
verification status is explicit, without promotion or an unsupported change in
mathematical standing.

Record `[EXITED AFTER <LAST_COMPLETED_STEP>]` in the private filing commit and
terminal handoff, together with the artifacts and checks completed. The fixed
step order identifies missing internal review. Track that operational debt in
private campaign state. The parent's next audit-bearing pass checks the product
before integration, repairs or excludes unsupported material, and closes the
private handoff item.

A public claim or research page never carries the step marker, a parent task, or
a cleanup instruction. It states the actual mathematics and its warranted
standing; a tier-0 result may honestly retain a precise independent-review
obligation under [verification](../../../wiki/verification.md). This is a
mathematical limitation the next reader can assess, not a request to recover a
previous node's unfinished filing. Follow [runtime](../runtime.md) when
extracting the durable product from the private branch.

Every attack swings at its node's own altitude — the altitude law. Altitude is
the structural level of the problem the node owns: the root attacks the whole
problem's structure — the reductions, the decompositions, the spine; a front or
any coordinating manager attacks its kill's shape — the cross-claim structure
and the area-level mechanisms the kill turns on; a leaf attacks its posed
sub-problem, at whatever depth the pose runs. And height is held for composing:
a coordinating seat is where the subtree's standing results meet, so its swing
assembles them — cross-claim synthesis toward the object its kill still lacks,
with every connection the swing exposes wired or filed per `wiki/weaving.md`'s
standing hunt — and a parent whose swings only survey the level holds the
altitude without spending it. A sub-problem discovered below a node's altitude
is spawn material — recorded, priced, given to a child — never the node's next
pose: a parent that burrows buys leaf work at a manager's price while its
subtree spends unsteered, and a leaf that climbs re-derives structure its parent
owns — a frame a node believes wrong goes up by radio, never into its own swing.
A heavy-MANAGE iteration poses a smaller question at the same height — a
composition of what the subtree just landed is the natural one — never a
borrowed child's problem. The door-parent rule quoted above is this law's
instance, not its exception: the door is that parent's altitude. And altitude
scales the target, never the ambition: at every altitude the pose is a kill —
the leaf owes its sub-problem the same finality the root owes the theorem, and
an argument of a kind the problem has not met exists at every scale — so
composition and obsession read down the same way: a leaf composes its own
standing results and returns to its own wound. And altitude is why the invariant
pays — the swing is the node's steering instrument: what the attack learns
structurally is the evidence REVIEW's steer names and MANAGE's re-aims, spawn
charges, and kill calls spend, so a parent's attack whose findings could not
change how the subtree is steered was posed below altitude. A pose names its
altitude; a steer cites the swing. One dip is legal: a below-altitude
obstruction squarely on the node's own critical path, with no child to own it
and none worth commissioning, is attacked at the node's own hand, posed by name
and priced as a dip — and a second consecutive dip at the same spot is a child
that should exist, a decomposition defect fixed at MANAGE (a leaf's by its
parent), never a working altitude. The law binds the attack chain, so the scout
and the stewards fall outside its subject: the scout hunts leads at whatever
depth they live — its whole product is spawn material for the consumer's triage
— and a steward owns a task, never a problem; neither holds an altitude.

Proportionality is the same discipline read downstream, not its repeal: effort
at ATTACK-I is always full; after it, VERIFICATION spend follows the product.
ATTACK-II and ATTACK-III scale their verifying with what there is to verify, and
REVIEW its judging with what there is to judge — a clean win is confirmed and
closed, never re-derived and decorated — and padding is banned in both
directions: neither a rubber stamp nor a re-derivation of what held. What
proportionality frees, the attack charge spends: the budget a clean win releases
goes into carrying the problem further, never into decoration. A streak is the
same law compounding: while the swings keep landing, the next pose composes on
the chain's own tier-0 survivors at inherited provisional standing
(`wiki/anatomy.md`'s tier law), verification runs behind the chain — REVIEW
stages the survivors, the next PLAN prices the docket, the chain never waits on
the channel — and promotion runs bottom-up as one pooled batch in dependency
order (`fractal/manual/nodes/verify.md`). Where the chain outruns its evidence
duty, the frontier stays in research notes with its support and limitations
explicit, and consolidates into precise claims at the streak's natural pauses.
Research notes follow [anatomy](../../../wiki/anatomy.md); their lighter
structure never licenses an unsupported assertion or permits needed
computational inputs to exist only in scratch. Proportionality trims prose,
narrative, and derivation beyond the artifacts; it never trims coverage — every
claim gets its verdict and every stated computation its re-run, exactly as
pricing law trims the attack's scope, never the checks. Time obeys the same law:
a turn runs as long as its pose is still paying — a breakthrough-sized pose
earns its hours, and a bounded chore ends when its done-condition lands. Ending
early with the job done is discretion; stretching a done job is padding; and a
big pose abandoned at the first plateau is the costliest cut of all — a plateau
is not a done-condition: a pose has stopped paying only when pushing past the
flat proves it, never when the flat appears, and a run of bounded chores posed
where a kill stands open is the same cut in slow motion.

## Long jobs at step boundaries

Background work does not survive its launcher: a session teardown kills the gate
battery it was foregrounding, and an in-step workflow fan-out dies the moment
the turn that launched it ends. Two laws carry every long job across those
boundaries:

- **The battery-runner recipe.** A long gate battery (a many-leg `test.sh` run,
  a full evidence sweep) never rides the launching seat's foreground: run it
  detached in its own tmux session, writing a status file beside its log as it
  goes — per-leg verdict lines appended as each leg lands, a final ALL-GREEN or
  the first failure as the last line — and the NEXT seat reads the status file
  as the battery's record, re-running only what the file leaves undecided. A
  battery killed mid-run then costs the remainder, never the whole pass, and no
  seat holds a session open just to keep a battery alive.
- **The hold-the-turn law.** An in-step fan-out (a workflow launched from inside
  a seat) dies with the launching turn, so the seat that launches one HOLDS ITS
  TURN until the fan-out returns — never ends the turn on a promise to collect
  later. Work too long to hold a turn for goes to the battery-runner shape above
  or to a spawned child, never to a backgrounded process the step boundary will
  orphan.

## The literature license

The published state of the art is any seat's to read, at any altitude: a seat
whose posed object touches named classical territory surveys the literature
directly — the web is in bounds — and records the strongest published result the
attack must beat. What comes back is tier-0 prior-art context, never
verification: a citation shapes the pose and bounds the novelty claim, and no
external text warrants a rung. The captain's radio remains the fallback when a
seat cannot reach the literature, never the default path.

## The cache rationale

Every attached seat is fable-5 at xhigh, so the attached loop is one cached
thread; every detached seat runs in a fresh session (fable-5 at xhigh on
PREPARE; the attack trio at max — gpt-5.6-sol, opus-5, fable-5); no mid-thread
model switch exists. Prompt caches are per-model, so a single non-fable attached
seat anywhere in the loop would forfeit the whole thread prefix twice — the pin
layout is the precondition for the thread caching at all, and a sailor can
verify a whole loop against this one line. It is also the honest answer to why
the finalizing seat is attached fable: REVIEW lives in the thread that already
holds the plan, reading a prefix PLAN paid to write instead of re-ingesting the
iteration cold. A model drop on an attached seat is a fail-and-retry-same-model
event, never a re-seat. And the same fact read as law: with fixed pins, the
expected model at every seat is always the step file's pin, so the VOID gates
have nothing to adjudicate — nothing legitimate deviates.

## The crew

Three models crew the tree, each pinned to its seats by the loop above. One
assignment is chosen against a real argument, on purpose: the model that fought
the problem is often the one that can state what it won — but the verifier must
never be the mind that fought the problem, so the seat that verifies the attack
is never the seat that made it.

**The respect doctrine.** The pins assign seats; they do not rank crew members.
Every crew member's step is taken seriously and used to the maximum: its product
is read on the merits and engaged in full, whichever model produced it, and its
seat is given the whole brief, the whole budget, and the whole benefit of the
doubt that the seat was designed with. No crew member is a tool.

## The scout contrast

The scout's REVIEW is the contrast case to the crew's ATTACK-II: ATTACK-II
re-litigates everything by design; the scout's REVIEW is a grading step, not a
second prosecution. It grades EXPERIMENT's output on the merits — what the lead
is worth to the parent — and never re-litigates the experiment by default; a
re-run is warranted only when the graded output itself shows the experiment did
not test what it claims.

## See also

[[nodes/node_types|node_types]] — the node-type charter: the roles, each role's
step inventory with its pins, and the deployment and seeding rules.
[[nodes/node_authoring|node_authoring]] — the node-authoring canon a
commissioned NODE.md follows. The per-step pages under `fractal/manual/nodes/`
are the doctrine of the deployable step files under `fractal/nodes/` and of the
pin lines this page's doctrine fixes.
