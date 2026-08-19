---
name: nodes/node_types
desc: |
  The corpus's node-type charter: the inventory of the two core node
  types (crew, scout) and the steward template with its four profiles
  (verify, kernel, compute, general), each type's step inventory with
  agent/model pins and its
  deployment, config, and seeding rules. It closes the propagation
  recursion: an operator stands up the root from here, and every node
  seeds its own children from the corpus alone.
tags: []
sources: []
created: 2026-07-24T21:10:03Z
updated: 2026-07-24T21:10:03Z
---

# nodes/node_types

The node-type charter for a campaign tree. It names every node type, pins the
step inventory and the agent/model that runs each step, and states the
deployment, configuration, and seeding rules that turn a type into a running
node. It is the page that closes the propagation recursion: an operator
configures the root from here, and every node configures its own children from
here and from the pages it cites, recursively, with nothing needed from outside
the corpus. Three binding companions travel with it —
[[nodes/node_authoring|node_authoring]] (the node-authoring canon: the NODE.md
skeleton, the corpus rules restated for nodes, and the commissioning defaults),
[[nodes/steps|steps]] (the step-structure doctrine: the attached/detached run
modes, the fixed crew loop and its invariants, and the cache rationale for the
pin layout), and the per-step pages under `wiki/nodes/`, which carry the
deployable step files themselves.

## The node-type inventory

Every node in the tree is one of six types, split into two families by how its
steps are obtained.

**Core types — canonical step pages, deployed by verbatim extraction.** The two
core types have their step files authored once, as pages under `wiki/nodes/`; a
node of either type is seeded by extracting those pages' fenced blocks
byte-exact (see Deploying step files).

- **crew** — the attack role at every depth: the root, the branch managers, and
  the leaves all run the one fixed crew profile, whose sole structural variation
  is MANAGE, required unless the node is a leaf.
- **scout** — one persistent lead-hunter per managing crew node, re-surveying as
  its parent's work evolves.

**Steward children — one template, four profiles.** Every other node deploys the
steward template of [[nodes/steward/_index|steward]]: five canonical fences with
four named slots, fixed by the commissioning profile (verify additionally runs
the full commissioning ceremony in [[nodes/verify|verify]]). Stewards are always
different-kind children and are never `--inherit`ed from a crew parent.

- **verify** — the fresh-context refutation node; the tree's Tier-1 promotion
  channel.
- **kernel** — a Lean formalization node that lifts a Tier-1 claim to Tier 2.
- **compute** — a bounded numerical/search node (certificate checking,
  enumeration).
- **general** — the corpus steward: judged maintenance and filing across tracked
  homes.

Three models crew the whole tree — fable-5, opus-5, and gpt-5.6-sol — and every
one is a full crew member: each member's step is taken seriously and used to the
maximum. The step inventories below carry the pins, and the pins are fixed per
[[nodes/steps|steps]]'s fixed-loop doctrine. The model assignment in force for
any campaign is `helm/orders.md`'s.

## crew

**When it is used.** At every attack node — the root, the branch managers, and
the leaves all run the same fixed profile: the nine steps below deploy at every
crew node, and the one structural condition is MANAGE — required unless the node
is a leaf. The run modes, the leaf condition, PREPARE's detached design and its
boundary-artifact discipline, and the fixed-loop doctrine are all
[[nodes/steps|steps]]'s.

**Step inventory** (deployed per Deploying step files below; pins fixed per
[[nodes/steps|steps]]).

- `00-PREPARE.md` — claude / claude-fable-5, `detached: true` —
  [[nodes/crew/crew__00_prepare|crew__00_prepare]]
- `01-SYNC.md` — claude / claude-fable-5 —
  [[nodes/crew/crew__01_sync|crew__01_sync]]
- `02-PLAN.md` — claude / claude-fable-5 —
  [[nodes/crew/crew__02_plan|crew__02_plan]]
- `03-ATTACK-I.md` — codex / gpt-5.6-sol, `detached: true` —
  [[nodes/crew/crew__03_attack_i|crew__03_attack]]
- `04-ATTACK-II.md` — claude / claude-opus-5, `detached: true` —
  [[nodes/crew/crew__04_attack_ii|crew__04_attack_ii]]
- `05-ATTACK-III.md` — claude / claude-fable-5, `detached: true` —
  [[nodes/crew/crew__05_attack_iii|crew__05_attack_iii]]
- `06-REVIEW.md` — claude / claude-fable-5 —
  [[nodes/crew/crew__06_review|crew__06_review]]
- `07-MANAGE.md` — claude / claude-fable-5, required unless leaf —
  [[nodes/crew/crew__07_manage|crew__07_manage]]
- `08-COMMIT.md` — claude / claude-fable-5 —
  [[nodes/crew/crew__08_commit|crew__08_commit]]

The agent pin rides the model — codex for gpt-5.6-sol, claude for fable-5 and
opus-5 — and the deployed step file carries both pins explicit, per Caps and
inheritance below. The attack-chain triple is a roster invariant: ATTACK-I runs
gpt-5.6-sol, ATTACK-II runs claude-opus-5, and ATTACK-III runs claude-fable-5 —
exactly, at every crew node, at every depth. A deployed step whose
`agent:`/`model:` frontmatter differs from its canonical fence is a defective
seed (re-seed before start or kill-and-respawn, never patch in place), and a
step served by any other model at runtime is void and re-runs under the drop
law.

**Config guidance.** Sync mode is retired fleet-wide: every node is spawned
`--no-sync`, and each loop's canonical `01-SYNC` step is the thread's radio
contact — a directive radioed to a crew or scout node lands at its next SYNC;
stewards take radio per their profile's PREPARE and the detached EXECUTE's
radio-first opening, and a verifier's inbox stays sealed until its verdict
files. This page owns the sync default; the sole lawful exception is a
commission rider, written into each affected child's NODE.md at spawn time — a
rider absent from the seed does not exist. Give a steering child a spawn
allowance (`--max-depth`, `--max-children`, `--max-descendants`) sized to its
role; spawn mechanics and the post-spawn verification battery are the crew
MANAGE page's law. A single-mission crew leaf — MANAGE dropped, the leaf
lockdown (spawn allowances 0/0/0) — is additionally steered by editing its
NODE.md, which it re-reads every step, and posts the one-line outbox update at
COMMIT so it never looks dead and gets pruned. Caps and `--step-timeout` per the
same commissioning defaults; a leaf that must decompose gets a small steering
allowance and keeps MANAGE instead of the leaf lockdown.

## scout

**When it is used.** One persistent scout per managing crew node, from the
node's first iteration onward — the sole exception is a node that solves in
iteration 1. The scout runs the whole time its parent runs, re-surveying as
parent and sibling work evolves, so the parent is saved from walking bad paths
and is steered by GRADED leads. It is the tree's breakthrough-hunter: the
problem falls only to arguments it has not yet met, and the standing fan-out is
where the tree first sights them. It is workflow-powered: width comes from a
5–10 agent fan-out at SURVEY, never from thinning the read. It produces leads,
not verified claims, so it carries no crew-REVIEW audit movement and speaks
Tier-0 language throughout.

**Step inventory** (deployed per Deploying step files below; pins fixed per
[[nodes/steps|steps]]).

- `00-PREPARE.md` — claude / claude-fable-5, `detached: true` —
  [[nodes/scout/scout__00_prepare|scout__00_prepare]]
- `01-SYNC.md` — claude / claude-fable-5 —
  [[nodes/scout/scout__01_sync|scout__01_sync]]
- `02-PLAN.md` — claude / claude-fable-5 —
  [[nodes/scout/scout__02_plan|scout__02_plan]]
- `03-SURVEY.md` — claude / claude-fable-5, opus-5 on ultracode fan-out —
  [[nodes/scout/scout__03_survey|scout__03_survey]]
- `04-EXPERIMENT.md` — codex / gpt-5.6-sol, `detached: true` —
  [[nodes/scout/scout__04_experiment|scout__04_experiment]]
- `05-REVIEW.md` — claude / claude-fable-5 —
  [[nodes/scout/scout__05_review|scout__05_review]]
- `06-COMMIT.md` — claude / claude-fable-5 —
  [[nodes/scout/scout__06_commit|scout__06_commit]]

The scout's `05-REVIEW` is lead-grading: it grades EXPERIMENT's output on the
merits and never re-litigates it by default ([[nodes/steps|steps]] carries the
contrast with the crew ATTACK-II). PREPARE runs detached on fable-5 under the
same design and boundary-artifact discipline as the crew's PREPARE. Fan-out
mechanics — the orchestrator's and every `agent()` call's model pins and the
verify-it-actually-ran checks — are the SURVEY page's own binding text, not
config.

**The workflow skill is a scout seed surface.** SURVEY runs its fan-out per the
workflow skill the scout seed carries at `$NODE_DIR/skills/workflow/` (its
`SKILL.md` owns the fan-out mechanics) and treats that directory's absence as a
DEFECTIVE seed: it never improvises an unpinned fan-out — it skips the launch
and radios the parent. The stock node seed does not include this skill, so it
propagates by copy: the vetted master lives as the canonical fenced page
[[nodes/workflow|workflow]] under `wiki/nodes/`, deployed by extraction like the
step pages — the root's copy is extracted from it at operator stand-up, and the
spawner copies its own vetted copy into each scout's `skills/` between
`node init` and `node start`, verifying the directory exists before starting the
scout.

**Config guidance.** A scout is spawned `--no-sync` like every node — its
`01-SYNC` step is the thread's radio contact, and the weave is a line item of
its priced iteration, per its PLAN's pricing table (fan-out + weave + EXPERIMENT
\+ REVIEW + COMMIT). It is paced with `--sleep` (re-survey against fresh
parent/sibling state), never `--interval`, and is NOT bounded by `--max-iters`;
the standing cadence is 45-minute paced sleep at every rank, step-timeouts at
the ~2h manager-rank ceiling (sponsor-ruled: pacing is coverage-over-time — each
survey lands on evolved fleet state — and tranche economics read per the paced
cadence). Its `--max-cost` is a whole-number tranche of fully priced iterations,
so the scout never dies mid-grade; exhaustion and re-arming (in whole
iterations, only against graded-and-consumed leads) are the parent's MANAGE
events, per the crew MANAGE page. Size the scout's finish inside the wind-down
window (the finish-window economics row of
[[nodes/node_authoring|node_authoring]]): the parent fires `node finish` while
the final iteration is still active, before the reserve exit. Scout spend is the
tree's watch variable — governed by `--sleep` cadence times survey width. Its
commit scope (config `scope`, `--scope` at init) covers `math` — the filing pen
writes the target claims' `leads/` and `routes/` folders per [[anatomy]]'s
ladder.

**NODE.md charge.** On top of the [[nodes/node_authoring|node_authoring]]
skeleton, a scout's NODE.md names its target claims and charges two standing
hunts: the approach ladder — graded material files into the targets' `leads/`
and `routes/` folders per [[anatomy]], REVIEW's filing pen — and the
reformulation quarry: related concepts that could become equivalent or stronger
statements than the target, letting attack nodes bring foreign tools to bear — a
hunt for the kill, never a collection of curiosities; every such lead states its
implication direction and prices its bridge obligation per [[anatomy]]'s
reformulation-entry contract.

## The steward type

One template for every non-crew, non-scout node — verify, kernel, and compute
children, corpus-maintenance stewards, and any ad hoc node. Five canonical step
fences, deployed byte-exact to every steward:
`00-PREPARE, 01-PLAN, 02-EXECUTE, 03-AUDIT, 04-COMMIT` — the pages of
[[nodes/steward/_index|steward]], with `detached: true` on EXECUTE alone — the
steward's one attack seat, `agent: codex` / `model: gpt-5.6-sol` / `effort: max`
— and `requires_approval: false` on all five, the other four pinned
`agent: claude` / `model: claude-fable-5` / `effort: xhigh`. No step is
optional: AUDIT runs attached before COMMIT on every steward, every iteration —
fable auditing the detached attack model's product, the crew REVIEW pattern —
and PREPARE is always present — its boundary behavior is the profile's, not a
judgment.

Four named slots carry everything that varies, per
[[nodes/steward/steward__profiles|steward__profiles]]: `PREPARE_PROFILE`
(verify's isolation guard — never merge, inbox sealed; kernel's `lean/` resync;
compute's frozen-brief input check; general's mainline merge), `AUDIT_FOCUS`
(report contract; statement fidelity; central recomputation; corpus central
claim), `GATES` (the kernel gate chain with the fresh manifest; the shared
ledger/wiki/reflint/evidence chain for the rest), and `EXECUTE_CHARGE`, the one
slot authored fresh per commission under the profiles page's contract. The
commissioner deploys, fills, and verifies — exactly five files, one `##` title
each, and `grep -rn '{''{'` over the seed printing nothing; a surviving slot
token is a seed defect.

The verify, kernel, and compute profiles, unabbreviated: **verify** is the
fresh-context refutation node, the tree's Tier-1 promotion channel — isolation
is structural, its commissioning ceremony, report contract, and pricing remain
[[nodes/verify|verify]]'s law, and in-loop passes elsewhere are hygiene, never a
pass. **kernel** lifts an already-verified, known-useful claim into one Lean 4
proof — formalization only, never Lean-native proof search, under
[[lean_authoring|lean_authoring]]'s law; Tier 2 promotes only per the tier law
in [[anatomy]]. **compute** produces bounded computational evidence, never a
proof — its harness lands as a runnable leg under the claim's `evidence/` per
[[anatomy]], and finite verification is base-case coverage, never more. The
**general** profile is the corpus steward — judged maintenance and filing across
tracked homes, every write bound by `wiki/anatomy.md`.

Every steward is a single-mission leaf: `--no-sync` (the steward loop carries no
SYNC step — radio rides PREPARE where the profile allows it plus EXECUTE's
radio-first opening, and the COMMIT outbox line is the liveness signal), the
leaf lockdown, no spawning, caps priced per spawn from the spawner's remaining
budget, `--step-timeout` up to 1h where lake builds are in play.

## Deployment and seeding

The rules that turn a type into a running node, shared across all types. Applied
recursively, they are what closes the propagation recursion: a spawner has
everything here to seed a child of any type, and the child inherits the same
corpus and seeds its own children the same way.

### Deploying step files

Each step page under `wiki/nodes/` carries the canonical step file, byte for
byte, inside its fenced step block (the \`\`\`markdown fence; marker length is
the formatter's to set, and extraction matches the opening fence's own length).
Deploy a step by extracting that fenced block VERBATIM — frontmatter and all —
and writing it as `$NODE_DIR/steps/<NN>-<NAME>.md`; the fence content is the
deployable artifact, no placeholders and no elision, and everything outside the
fence is documentation. Every canonical step's frontmatter —
`requires_approval: false` on all steps, explicit `agent:`/`model:`/`effort:`
pins on every step (effort per [[nodes/steps|steps]]'s seat law),
`detached: true` on the detached seats (per the step-inventory rows above) —
rides inside the fence and deploys with it. Each node runs the step files in its
own seed dir (`$NODE_DIR/steps/`), in filename order (`00-`, `01-`, ...).

`--inherit=all` is the crew-to-crew rule — always `all`, never a subset, and
there is no lawful hand-picked variant: a spawn that passes any narrower
`--inherit` value to a crew child is a seed-fidelity defect the spawn battery
must catch, not a configuration choice. It expands to `steps`, `scripts`,
`skills`, and `config` (the config.json flags; caps and NODE.md never inherit),
yielding identical bytes at every depth. The agent settings dirs (`.claude/`,
`.codex/` in the node dir) are not a surface: they inherit unconditionally on
every init, flag or no flag — model, env, and permission settings flow down the
tree by default. Different-kind children (scout and the steward profiles) are
always seeded from the pages above, never inherited. Deleting step files from a
child's `steps/` before starting it is how a spawner shapes the deployed set,
and for a crew child exactly one deletion is legal: dropping `07-MANAGE.md` from
a leaf's seed — every other crew step deploys at every crew node, every
iteration; a steward deploys all five of its files, always. The seed is
immutable to the node itself — a node never edits its own `NODE.md`, `steps/`,
or `skills/`; only the spawner shapes a child's seed, so the deployed steps must
be right at spawn time.

### Caps and inheritance

Caps and NODE.md never inherit. `--inherit` carries only the opted-in surfaces
(steps, scripts, skills, config); the agent config rides unconditionally, and
config inheritance carries pacing and preference keys but never caps. The
spawner prices every child's `--max-cost` explicitly as a capped share of its
own REMAINING budget, covering the child's whole iteration shape — solve plus
wind-down plus reserve, and for a manager or scout its fan-outs as line items.
Never copy a parent's dollar pools into a child seed: the pricing rule
propagates, the numbers do not.

Model assignment is always explicit, never inherited — both `agent:` and
`model:` on every step row (deployed verbatim from the step pages, the steward's
one authored slot bound by its contract), and the model pinned on every workflow
`agent()` call. The Claude side of the pin is the child's agent config:
`--agent=claude` at init, then the child's `.claude/settings.json` set per the
model policy in force and verified existence-first between `node init` and
`node start` — never a `--model` flag at init. The codex side is the step row
plus the `.codex/` staging below. Nothing rides a node or session default; a
tier-critical step that ran on the wrong model is void and re-runs — a model
drop is an invocation-time event, and the gate converts a silent quality loss
into a detectable, retryable one. MANAGE/COMMIT verify the pins on a spawned
child's recorded step rows — read via `fractal node activity`, never the raw db
— rather than taking the plan as given.

### Codex instructions staging

Every step gpt-5.6-sol crews — the crew ATTACK-I, the scout's EXPERIMENT, and
the steward's EXECUTE — runs under the campaign math instructions, not the stock
codex persona. The node's codex config dir (`.codex/`) carries `math_prompt.md`,
byte-identical to the bytes extracted from the
[[nodes/codex_math_instructions|codex_math_instructions]] fence, staged beside
`config.toml`, which names it with `model_instructions_file = "math_prompt.md"`
— the key placed ABOVE the first `[section]` header, because below a header it
lands inside that table and silently names nothing. Children receive the file
through fractal's instructions-file seeding; codex fails closed on a missing
file. The post-spawn verification — byte-compare against the master copy, key
placement, reading the persona answer in the output rather than the exit code —
is the crew MANAGE page's spawn-verification law. A gpt-5.6-sol step's own
prompt only INVOKES this system layer ("your system instructions govern; these
are the step's specifics") and never restates the claim ladder or the outcome
labels it already mandates.

### NODE.md authoring

Every child's NODE.md is authored fresh. Its skeleton — the compact seed block
copied verbatim with its sentinel heading grepped before `fractal node start`,
then mission (opening with the sponsor's go message verbatim), role, budget, and
radio/tandem wiring — is fixed here; each part's content is
[[nodes/node_authoring|node_authoring]]'s law: point there, restate nothing. On
top of that skeleton, the spawner writes:

- the completion requirements — and, when the child attacks a target the corpus
  already bounds, an escalated-deliverable contract naming the number to beat,
  set mechanically from the ledger row at spawn time, never from a
  hand-remembered figure, with completion binding to the REVIEW having run on
  the FINAL text;
- the commit-authorization sentence, verbatim as the crew MANAGE fence carries
  it (it is the canonical wording's deployed carrier) — without it the math
  instructions withhold commit authorization from gpt-5.6-sol steps;
- the foundations pointer block: the ledger rows the child stands on, written as
  pointers, never copies — the ledger row always wins; cite, never re-prove. A
  row needed at a tier it does not hold is a verification task, not a license.

The pointer block's shape (example rows — a real block names the rows its child
actually stands on):

```markdown
### Foundations (pointer block)

Rows this node stands on — read them live before building:

- L315 (the spine iff, Tier 2) — the kernel-certified decomposition a kill lands
  through; row + its owner page.
- L9 (bad-set structure, Tier 1) — the floor, closure, and divergence/cycle
  decomposition of the bad set; row + its owner page.

SENTINEL: the ledger row always wins. Your first act in every PLAN is reading
these rows in the live `math/lemmas.md` and reconciling — tiers move, refuted
rows get repaired. Cite, never re-prove: re-derivation of a verified row is
burn. A row you need at a tier it does not hold is a verification task, not a
license.
```

NODE.md is injected above every step at runtime and owns the loop-wide law once
— a step prompt never restates template law. Step files still carry their own
step-scoped mechanics (the COMMIT fences carry the completion check and finish
mechanics, the attached crew fences their radio and memory escape hatches);
filling a steward's charge slot means honoring those shapes, never stripping
them.

## See also

[[nodes/node_authoring|node_authoring]] — the node-authoring canon: the NODE.md
skeleton and compact seed block, the corpus rules restated for nodes, and the
commissioning defaults; it governs on any gap here. [[nodes/steps|steps]] — the
step-structure doctrine: run modes, the fixed crew loop and its invariants, and
the cache rationale for the pin layout. [[nodes/verify|verify]] — the full
verify-child commissioning ceremony. [[lean_authoring|lean_authoring]] — the
Lean law a kernel child works under. The per-step pages under `wiki/nodes/`
carry the deployable step files for the two core types; the crew MANAGE page
carries the spawn mechanics and the post-spawn verification battery.
