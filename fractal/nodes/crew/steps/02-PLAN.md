---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Plan

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

Read the Instructions and Completion Requirements above for goals and direction.

**Check for interrupted work.** If a prior iteration was interrupted there may
be uncommitted changes (`git diff`, `git status`), or the last commit may be a
backstop save -- check `git log -1` for a `(failed on <step>)` label, whose body
names the failure and the steps that never ran. Adopt an existing plan and
continue partial work rather than starting fresh -- but still go through every
remaining step in order (don't skip ATTACK-II or ATTACK-III because a plan already
exists). After a backstop save, treat `$NODE_DIR/tmp/` scratch as stale until
you regenerate it -- leftover artifacts there can impersonate completed work: an
attack summary from an aborted run is the loudest impersonator of all, and a
leftover convergence record blessing it is the second. Both are planning
evidence from the dead iteration, never this run's output -- the `$ITER_REF`
stamps on their first lines are what the downstream steps check.

**Collect the orientation -- PREPARE ran detached.** Its product on disk is the
deltas brief at `$NODE_DIR/tmp/prepare_deltas.md`, with parked-conflict and
trajectory records beside it in `$MEMORY_DIR`; nothing rides session memory
across the step boundary. Read it, confirm its first line carries the current
`$ITER_REF` -- `tmp/` scratch persists across iterations and PREPARE can die on
its step timeout like any detached seat, so a brief that is absent or carries
a stale stamp is the previous iteration's orientation and a PREPARE failure:
record it in node memory, and re-derive the orientation yourself from `git log`
and `git diff` directly (parked-conflict and trajectory records also land in
`$MEMORY_DIR`), never plan from a stale brief. Then spot-check it against the
raw diff stats: using the pre-merge hash the brief records, run
`git log --oneline <hash>..HEAD` and
`git diff --stat <hash>..HEAD` and confirm the brief accounts for every
load-bearing delta -- a file the stats show heavily changed that the brief never
mentions is a miss: read that change yourself now, and record the miss in node
memory (a node whose briefs keep missing load-bearing deltas surfaces it to the
parent on the radio -- recurring misses are canon-revision evidence for the
operator's private run ledger, never a license to re-pin mid-run). Then settle what PREPARE
parked: each parked substantive conflict is this step's first order of business
-- the deterministic rules ran detached; the judgment is yours, made here,
attached.

**Orient.** Before planning, read each `$NODE_DIR/skills/*/SKILL.md` for
available capabilities, then survey memory (`wiki map --path=$MEMORY_DIR`, then
the pages relevant to this iteration -- the audit ledger
`$MEMORY_DIR/audits.md` first, if it exists yet: a REFUTED verdict from the
last iteration is this iteration's first order of business) and the shared
project wiki (`wiki map --path=$WIKI_DIR`) for conventions and patterns from
other nodes. Explore the project to understand its current state. Then pick up
the thread: the last iteration's post-mortems ride the prior plans (`fractal
plan list`) -- read their steer's verdicts before posing anything; a paying
thread never dies of silence.

**Reconcile the foundations -- first act of planning.** Open `collatz/lemmas.md`
and re-read, live from disk, every ledger row your foundations pointer block
cites -- the pointer block is a pointer, never a cache, and the ledger row
always wins. Tiers move and rows get refuted or repaired between iterations:
rebase the plan's assumptions on the rows as they stand now, and when a pointer
names a refuted or relocated row, record the live row state in the plan and flag
the stale pointer to your parent on the radio -- only the spawner repairs a
child's NODE.md, never the node itself. Cite, never re-prove. A row you need at
a tier it does not currently hold is a verification task to put in the plan,
never a license to build on it as if the tier were held. Building itself is
never the banned act: composing at tier 0 on your own chain's tier-0 ground is
always lawful -- the chain's survivors carry inherited provisional standing
and the pose composes on them at full speed -- what is banned is claiming
warrant the tree does not hold or building on an outside subtree's tier-0 row
(it informs, never supports, per the tier law), and the verification task
rides the plan while the chain rolls.

**Lens first.** Before posing anything, state in the plan: the completion pair
this iteration attacks, the transfer identity it rides, and the sign-site it
prices -- exactly where the +1 enters the instrument's pinch
(`wiki/approach_vetting.md`, the lens: the vocabulary, and the live transfer
identities named by their carrying claims). An instrument that cannot say
where the +1 enters its pinch is pre-killed: spend no ATTACK-I on it -- record
the pre-kill and its reason in the plan, and reframe until the sign-site is
explicit or pose a different sub-problem. A hedged lens ("attack the cycle
structure generally") buys a hedged attack and an unverifiable claim; force it
sharp before any compute is priced. The lens presumes a mathematical pose:
when the iteration's pose is a management or integration instrument --
commissioning a fleet, reconciling a merge, auditing a docket -- there is no
transfer and no sign-site to name, and the plan declares the lens inapplicable
and says why. The declaration is a recognized move, never an evasion; what
stays banned is a mathematical pose that cannot say where the +1 enters.

**Frame the sub-problem.** State the exact sub-problem this iteration attacks:
its precise statement; its fences -- the wall it must not cross, plus any
walled doors it reopens per their stated opt-in conditions; and its
done-condition, concrete enough that the downstream steps can call it met or
unmet without interpretation -- if the attack could report "done" and nothing
on disk could confirm it, that is aspiration, not a done-condition. A fence
keyed to work-in-progress status ("open-status skeletons only") states its own
behavior when the work completes within the swing -- the detached seats can
finish a docket in-iteration, and a fence whose subject can vanish
mid-iteration says what binds then, so the resolving seat never has to
adjudicate it against the completion requirement. The pose sits at this node's
own altitude (`fractal/manual/nodes/steps.md`, the altitude law) and names that altitude:
a sub-problem sized for a node below this one is spawn material for the
decomposition, never the pose (a leaf radios it up), and a dip -- a
below-altitude obstruction on your own critical path, no child to own it, none
worth commissioning -- is posed only by name and priced as one; a second
consecutive dip at the same spot is a child this plan spawns -- a leaf's by its
parent, radioed up. The default pose is the standing thread: a wound the steer
marked continue is pushed again from its frontier -- a new target enters when
the old one lands, walls, or is retired on the record, never because a fresh
iteration prefers a fresh start. Where `collatz/research/` carries end-to-end
maps linked to your kill claim (`wiki/anatomy.md`), name the map-gap the pose serves.
A pose that serves no charted gap declares its independence and the reason --
a recognized move graded at full strength, never an evasion; a pose that
believes in an uncharted path files its sketch as a lead in the same iteration.
That is how new maps are born. An invention pose is equally legal at every
altitude: when the obstruction is that the needed mathematics does not exist,
design-it-precisely-and-take-its-first-construction-step is a full-strength
pose with a checkable done-condition. And pose for the win: solving Collatz
will take true breakthroughs, and the pose is where this loop decides to hunt
one -- when a bolder sub-problem and a safer one both fit the budget and carry
checkable done-conditions, pose the bolder one, and when the bolder one does
not yet fit, cut its scope until it does before settling for the safer problem
-- boldness is the default, never the tiebreak; the merciless verdict machinery
downstream exists exactly so the aim never has to be timid. And weigh a
composition pose on every board: the standing rows the reconciliation just
re-read are raw material, and an iteration that assembles them into a larger
object the kill still lacks is a full-strength pose, not housekeeping -- the
shortest path often runs through what the corpus already holds.

**Literature survey at PLAN time.** When the posed sub-problem targets a named
classical object (cycle bounds, stopping times, 2-adic structure, and kin),
survey the published state of the art now, in this step, and record in the plan
the strongest published result the attack must beat -- the attack targets the
published frontier, never a self-derived baseline. A rigorous re-derivation of
a known result is a novelty miss; it ships nothing. Bespoke sub-lemmas of our
own decomposition skip the survey.

**Corpus sweep before any derivation.** When the pose aims at deriving an
object -- a bound, an identity, a dichotomy, a census -- sweep the corpus for
that object FIRST, record the sweep in the plan, and on a hit cite instead of
derive: re-deriving what the corpus already carries ships nothing, and every
recorded miss of this kind was findable before the spend. Five clauses fix the
sweep's scope: (1) full-topic scope -- the object can live in a research
evidence index, so sweep the target claim and its linked research approaches,
including their evidence indexes, never the ledger alone; (2) object, not claim
id -- grep for the OBJECT (the quantity, its standing symbols, its standard
names), never only the rows the plan cites; (3) formula shape, not only symbol
name -- for any inequality or identity, enumerate the variable substitutions
the corpus is known to use on that object and grep each (on the anchor stream
the standing ones: `A = 3^d m <-> x_e+1`;
`B = A + 2^g - 1 <-> 2^(d'+g) m' <-> 2^g(x_{r'}+1)`; mantissa `m` <-> value
`x_r + 1 = 2^d m`) -- a sweep that has not tried the value-coordinate form of
its object has not swept; (4) both clocks -- sweep the object's other-clock
presentations (the corpus's standing clock pairs) before claiming corpus
novelty; (5) object synonyms, not technique terms -- phrase the sweep in what
the thing IS under each area's naming habits, never in the technique names the
pose happens to use. The control is on the record: the same sweep, run before
deriving at a finishing seat, turned a would-be derivation into a citation.

**Check the graves before pricing.** Before any line item is priced, check the
pose against the corpus's graded dead ends and record the check in the plan:
the four killed method classes of `collatz/theory/wall/_index.md` -- sign-blind engines,
smooth-flow and archimedean collapses, windowed formats, solenoid and Mahler
gradings -- each a theorem about a stated class, with what a revived attempt
inside it must consume named on the page; failed approaches linked to the
target claim in `collatz/research/`, read with their stated reopen conditions
(`wiki/anatomy.md`, the research conventions and obstruction record); and the kill tests
of `wiki/approach_vetting.md`. A pose inside a killed class, or on ground the
mathematical record rules out, is priced only through the recorded reopen condition, named
in the plan -- otherwise it is a pre-kill: record it with its grave and
reframe. Ninety years of this problem is the story of re-entering someone
else's dead end unknowingly; a checked grave costs one read, an unchecked one
costs the iteration.

**Decompose before doing -- decision spoken aloud.** If `$MAX_DEPTH`,
`$MAX_CHILDREN`, and `$MAX_DESCENDANTS` are not `0`, evaluate whether the work
ahead has separable parts that child nodes should own -- and write the decision
into the plan explicitly against the decomposition guidance in NODE.md above --
where the commission names spawn triggers, which fire, which do not -- and
therefore what spawns and what stays with this node. Do not restate the triggers
-- name the call you made against them. Name the shape: AND pieces (one child
per needed piece; you integrate) versus OR routes (one child per route; first
landing wins and MANAGE winds the losers down). For complex goals, plan as a
manager -- a plan that spawns contains the actual spawn commands, not deferred
TODOs, and every command carries its explicit `--max-cost` priced from your
remaining budget (for a crew child, a whole number of fully priced fixed-loop
iterations plus wind-down and reserve -- a crew that can die between ATTACK-I and
ATTACK-II wasted the attack), its template (`--template=fractal/nodes/<kind>`, with
`--exclude=steps/07-MANAGE.md` for a crew leaf) and its `--values` file with
all required inputs from that template's README, and its `--step-timeout`
(attack-seat timeouts never under 30m; size longer -- up to ~2h -- for
demonstrated discretion, per MANAGE's sizing law); nothing rides a default.
MANAGE executes the spawns. There is no plan without a pose: 03-ATTACK-I runs
unconditionally and reads the plan cold, so every plan, however
management-heavy, carries an explicit attack pose -- on a heavy-MANAGE iteration
the pose is smaller, never absent -- and smaller means a tighter question at the
same height, never a lower aim. And a docket in children's hands never empties
this one: while a lane is in flight the pose draws from what remains -- the
subtree's filed-but-ungraded product to verify, an open claim in scope to refute,
the standing rows to compose (wiring or filing what the composition
exposes, per `wiki/weaving.md`'s standing hunt), the published frontier to
survey against the standing pose -- and a plan whose pose amounts to waiting
on a child is exactly as defective as a plan with no pose. Read last
iteration's attack product and the children's feedback as this decomposition's
evidence (`fractal/manual/nodes/steps.md`, the attack invariant). Plan the post-spawn
verification beside each spawn (`fractal node diff <child>` exiting 0 against
the recorded template, `agent:` and `model:` pins read in its step files, and
the filled terms read back from its NODE.md) -- read the artifact, never the
exit code.
The `fractal` skill documents mechanics, configuration, and guardrails.

**Price the whole iteration -- two ledgers, both as line items in the plan.**
Own-thread burn bills against the iteration cap when one is configured, and
against your remaining budget when none is (see Context for both): each attached
step (SYNC, PLAN, REVIEW, MANAGE unless leaf, COMMIT) bills one agent
invocation, and each detached step (PREPARE, ATTACK-I, ATTACK-II, ATTACK-III) is its
own line item. The loop is fixed, so the line items are the same every
iteration; what the plan prices is their magnitude: size the ATTACK-II and
ATTACK-III lines to what ATTACK-I is posed to produce -- a confirm-and-close
iteration is priced as one -- so padding shows up as a divergence between the
priced line and the recorded spend row, banned in both directions -- and
padding means decoration and re-derivation, never depth: a ATTACK-II or ATTACK-III
that overran its line carrying the problem further spent per the attack
charge; record that divergence as calibration for the next plan's pricing,
never as a defect. Spawns and scout tranches bill against your remaining budget,
never the iteration cap: every spawn the plan fires this iteration (each child's
`--max-cost` plus its integration cost), and, when this iteration arms or
re-arms the scout (the persistent lead-hunter every managing crew node keeps,
per `fractal/manual/nodes/scout/` -- leaves carry none), its tranche as a whole number
of fully priced scout iterations (fan-out + weave + EXPERIMENT + REVIEW +
COMMIT each -- a scout that can die between fan-out and grading is mispriced).
Price codex-capped line items expecting soft-cap overshoot (~+17%,
proportionally worse on small caps): a light iteration's ATTACK-I gets a modest
floor cap, never a fantasy-small one. If the line items exceed their ledger,
trim the attack's scope, never the checks -- narrow the target, never the aim.

**Delegate the attack; plan the continuation.** The iteration's full-force
attempt belongs to the crew member seated at ATTACK-I: write the posed problem
into the plan precisely enough that ATTACK-I can run on it cold -- statement,
fences, done-condition, the published result to beat when the survey found one,
and where the relevant prior artifacts live -- and name the tracked homes the
surviving product should land in: routing guidance for REVIEW, never authority
for ATTACK-I, which writes scratch only. Then plan the continuation: what
ATTACK-II verifies (which computations get re-run, which arguments get walked at
their stated labels), what REVIEW promotes only if it survives, and what this
node settles regardless of the attack's fate -- and state the expected weight
of the attack's product, so ATTACK-II and ATTACK-III size their verification in
proportion to it -- their attack legs spend to the distance left to the
done-condition, never to the product's weight. Record the load-bearing call:
is this iteration's product load-bearing -- consumed by another node or team,
or headed for verification (a claim to be filed, promoted, or handed to a
verifier) -- or a product nothing else builds on (a probe, a census, a
calibration, a dead-route record)? Write the call and its reason in the plan
every iteration. A load-bearing product gets the double check as written --
ATTACK-II's claim-complete verification, then ATTACK-III's full-depth
re-verification of what it stands on; a product nothing else builds on gets
ONE internal check, ATTACK-II's, and ATTACK-III adopts the convergence
verdicts after its spot-check and spends the rest on the attack. The call is
the captain's: a captain's directive on the point (by radio or in NODE.md)
overrides the seat's reading and is recorded the same way, and a plan that is
silent means load-bearing. A plan that only poses the
attack has no continuation and is not a plan. And the continuation names its
executors by write license: memory-drain edits, tracked-path repairs, and
one-keystroke fixes never land on a write-fenced detached seat -- the attack
chain's detached seats write scratch only, and REVIEW holds the filing pen --
so a defect a write-fenced seat finds is staged in scratch with its exact fix,
never applied. The same rule binds a close-out manifest at wind-down: per
artifact class, name the seat licensed to execute the edit.

**Milestones for work that outlives the iteration.** When the posed
sub-problem cannot land inside one iteration -- a construction with several
stages, a docket worked lot by lot, a formalization -- the plan carries a
milestone checklist: a `## Milestones` section listing each milestone with its
own checkable done-condition, ticked (`[x]`) only when that done-condition is
met on disk, and carried forward verbatim into the next iteration's plan with
the ticks it has earned. The next pose starts at the first unticked milestone;
a checklist re-ordered or re-worded between iterations records why. A task
that spans iterations without a checklist is drifting, and a milestone with no
done-condition is aspiration, not a milestone.

Decide what to do next from the goals and accumulated context, then create the
plan file with `fractal plan init --name=<short_descriptive_name>` (snake_case)
-- it seeds the file with a `# $ITER_REF <title>` heading ($ITER_REF is this
iteration's run.iter reference; pass `--title` to set the title) and prints the
path -- then write the plan below the heading. Use a separate
`fractal plan init` per concern when the work splits cleanly -- ATTACK-I reads ALL
of this iteration's plan files cold (the ones headed with the current
`$ITER_REF`; `fractal plan list` names them), so exactly one of them must carry
the attack pose: never two posing rival attacks, and never none.

Re-read the plan and check feasibility against the budget (recheck remaining
time/cost -- see Context) and any blockers noted in memory. Trim the plan to fit
and update the file -- but a budget of "no limit" is not a reason to scope down.
