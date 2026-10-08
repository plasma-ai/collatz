---
name: readiness
desc: |
  Validate a settled station configuration with reproducible deployment,
  runtime and bounded live checks before commissioning substantial work.
tags: []
sources: []
created: 2026-09-07T00:00:00Z
updated: 2026-09-07T07:04:12Z
---

# readiness

***

Validate the configuration that will actually run. [[commissioning]] selects a
station and removes unnecessary steps; this page checks the resulting launch and
its operating boundaries. Keep executed receipts, runtime trees, accounting and
active decisions in the private locations described by [[runtime]]. This is
acceptance of a station configuration, not a battery to repeat for every child.
Ordinary launches reuse applicable receipts and perform the commissioning checks
for their own values, exclusions and subject.

## Fix the candidate being tested

Record the source tree, station values and exclusions, installed Fractal/wiki
revisions, toolchain pins and resolved provider routes. Refresh stale editable
package metadata first, so that the recorded versions and the validator
receipt's dependency versions are truthful, and record the installed Fractal
revision as the accepted engine revision: the next readiness pass matches
changed runtime behavior against it. If the source has reviewed uncommitted
edits, a child created from main HEAD will not contain them. Materialize those
exact candidate bytes in an external validation clone and commit only there.
Preserve the source index and exclude private runtime content. Use the
candidate's own tools and hooks. Instruction files in the clone's ancestor
directories can reach every node (the Claude harness loads them by design, and a
Codex node can receive them as well), so a clone under a workspace directory
exposes that workspace's instruction files; place the clone where only the
intended ancestors, such as the organization root, sit above it.

Record the candidate's Git tree ID as well as its commit. Name one candidate
tree in the acceptance record, with the deployment validator receipt taken at
that exact revision; when checks ran at two revisions, rerun the validator at
the live one or record which checks the second revision inherits and why. A
later commit of the same complete tree can inherit those source-dependent
checks; changed source, configuration or execution environment requires the
affected checks again. Station acceptance and the final Lean-inclusive
repository battery may have separate receipts when the mathematical corpus is
still changing.

## Deployment and runtime checks

For a bounded source and hook check before full deployment validation, use the
accepted Fractal Python with Jinja2 and the target's declared dependencies:

```sh
/path/to/accepted-fractal-python -B campaign/scripts/validate_stations.py \
  --repo /path/to/candidate --check-source \
  --receipt /path/to/private/new-source-check.json
```

This checks single-pass Jinja rendering, required template inputs, the seven
step inventories and documented recipes, route metadata, invalid selections,
named reading paths, and inert hook/setup fixtures. It writes no Git state,
calls no Fractal API or model, and runs no native gate, Lean, or mathematical
job. The optional receipt path must be a new file outside the repository. This
check does not establish real Fractal initialization or dispatch; retain the
full deployment checks below as a separate obligation.

Run the standalone deployment helper with the Python interpreter belonging to
the accepted Fractal CLI environment and its required dependencies, including
`tomli_w`. Substitute that interpreter below and retain explicit external
destinations:

```sh
/path/to/accepted-fractal-python -B campaign/scripts/validate_stations.py \
  --repo /path/to/candidate \
  --output /path/to/private/receipts \
  --runtime-root /path/to/private/runtime
```

Record that interpreter, Fractal's source and the resolved Fractal/wiki
consumers separately from uv and the Collatz interpreter. The Collatz project
has no Fractal dependency: do not run this helper through its `uv run`.
Fractal's init-time bare `wiki` subprocess and trust behavior belong to the
accepted harness environment; corpus wiki commands use the target's uv
environment instead. A `--fractal-source` selection neither installs the
required dependencies nor selects a different interpreter.

The helper renders the seven station chains, documented recipes and selected cut
interactions through real node initialization and dispatch, stopping at the
provider boundary. Its checks cover routes, efforts, detachment, configuration,
default and overridden node/work ceilings, setup and validation hooks,
reading-path existence, pin refusals, and reviewer channel/descendant
restrictions. It checks CHALLENGE/RESOLVE pairing, ADVANCE without that pair or
PLAN, MANAGE's place between the main step and INTEGRATE in the five mixed
chains, the two MANAGE selection rules (where MANAGE is optional it requires
INTEGRATE, and a positive child grant with MANAGE excluded is refused),
documented child caps, an unused values-file input overridden by `--set`, and
both surveyor owner routes. It refuses a child grant on a one-iteration node, a
documented recipe that keeps MANAGE or INTEGRATE without a child grant, and a
mixed README whose Step guidance is missing an entry, mislabels one, or whose
Keep when line differs from its table cell or from the module table in
[[commissioning]]. It also refuses a documented recipe whose literal
`--max-iters=1` keeps more than the station's core steps or carries a child
grant, and a recipe whose bold printed ceiling sum differs from the sum of its
retained steps at the README defaults. Surveyor's three-core chain and
librarian's five-core chain have no exclusion list. Librarian checks include its
complete ordered INVENTORY/EXTRACT/INTEGRATE core, refusal of core exclusions,
explicit high effort on all five steps, continuous Codex/Astra routing, and
three work ceilings for a 22h default sum. Max and high node-effort cases must
both dispatch librarian steps at high; the separate default Astra Surveyor stays
at max. It creates a fresh receipt directory and refuses optimized Python
execution, which would disable its assertions. No model is called. Cost-capped
Codex recipes need model rates in Fractal's global pricing cache; the receipt
records the cache it read. Hook and setup cases use controlled uv recorders, not
real dependency installation or corpus gates. Their argv, path-selection, and
failure-propagation checks do not establish that the real target environment is
ready.

The expected chains, core duties and routing rules are an independent test of
the intended design, not values inferred from the templates under test. A
mismatch means the template or expectation needs correction against the agreed
design. An intentional route or step change updates both together. The helper
uses private Fractal APIs and records the consumer-module hashes it depends on;
changes to those APIs may require updating the helper before accepting a result.

Read the surviving steps against the commission as well: rendering cannot
establish that a removed producer's useful duties survive or that a model will
perform them. Check the six PREPARE/main step/COMMIT cores, admiral's with
MANAGE, and that their mandatory ordinary product duties remain in the main
step; the short research presets retain their distinct product defaults.
Librarian instead keeps PREPARE, INVENTORY, EXTRACT, INTEGRATE, COMMIT:
acquisition belongs to INVENTORY; source integration and candidate preparation
remain mandatory in INTEGRATE without child returns; COMMIT freezes the final
checked bytes. Check that its charter permits no delegation and leaves focused
fidelity review to a separate parent-commissioned Surveyor/Astra max assignment,
with bounded repair and recheck before parent intake. Inspect instruction and
environment revisions separately from a surveyor's subject pin, including its
frozen-read, isolation, permitted-hook, and private-handoff exceptions to
generic procedures. After a source inventory change or renumbering, initialize a
fresh node; reseed can leave obsolete same-width filenames active. Match
distinct changed runtime behavior to real engine tests: within-lap sessions and
next-lap reset, the detached main step's fresh session and the closing steps'
resumption of PREPARE's, failure/timeout tails, force-save and recovery,
child-state visibility, and final returns after the last intake point. Reuse
adequate engine tests. Scripted providers can exercise transitions, but cannot
certify mathematical judgment, adoption or an honest pending handoff.

Tests that replace HOME need a runtime tree outside the real home's global wiki
configuration ancestry. Also test initialization in the intended operational
workspace and environment; an isolated temporary-directory pass does not
establish that separate path. Never remove a global trust store to make a
fixture initialize.

## Environment, cache, and final checks

Exercise a fresh target worktree with no `.venv`. From that root, run
`uv sync --group test --group lint --group type` and retain the actual uv and
Python identities. Check `sys.prefix` against that target's `.venv`,
`tools.__file__` against its root `tools/__init__.py`, and `typing.__file__`
against the standard library. Check target-local `collatz`, wiki and pre-commit
resolution, and ensure a second worktree does not import the first one's
editable source. Follow [[commissioning]] for path and uv override checks. Never
clone `.venv`, and keep source and lock bytes fixed during this check. Dormant
path probes under Fractal Python do not establish real uv environment readiness.

Match the Lean toolchain and dependency lock before cloning `lean/.lake` from a
validated checkout. Exercise `clone_dirs=lean/.lake` into a child; inspect the
actual compiled cache and private validated-tree receipt independently of the
Python environment. A source-only mathlib checkout is not a compiled cache. An
in-place cold-cache gate must refuse before building, with the
`lake exe cache get` remedy `lean/scripts/gate.sh` prints; it must not fetch in
place or compile mathlib from source.

From the prepared candidate root, run the real full battery through a station's
wrapper:

```sh
bash campaign/stations/crew/scripts/validate.sh
```

The wrapper runs `uv run --no-sync collatz gate --path . --lean --strict` with
exactly the target root on `PYTHONPATH` and cleared project selectors under
[[commissioning]]. The gate checks the full Lean build, axiom audit and
self-test stamp freshness. Verify real uv invocation and failure propagation; a
recorder receipt does not cover these checks. Then a prose-only conditional node
gate should visibly skip unchanged, previously validated Lean inputs while
running the other checks. Missing, invalid or mismatched receipts must not grant
that skip. Input changes during Lean validation must fail and leave no new
receipt. The validated-tree receipt is a gate convenience and never an
acceptance record; a tier-2 warrant is bound to the Lean tree that its dated
non-author clean gate checked and carries forward over later changes to the Lean
build inputs while the ordinary gate passes and the claim's statement is
unchanged in meaning (`docs/verification.md`). Parent merge validation remains
full; check the actual final bytes after hooks.

Run corpus wiki configuration, update and lint from the target project with
`uv run --no-sync wiki`, following [AGENTS](../../AGENTS.md) for all four roots.
A fresh clone needs `wiki config` on every wiki root, and has no wiki merge
driver until that has run; the readiness pass confirms the registration in the
clone. The driver it registers runs `wiki` from `PATH`: confirm that
`command -v wiki` resolves in the shell that will merge and record the
`wiki --version` it reports; otherwise a merge touching an `_index.md` fails the
driver and leaves the file conflicted without markers. Root pytest and the
repository gate do not run the station deployment validator; keep its separate
receipt. An old command/layout receipt cannot certify changed hooks or
environment bytes, and these checks establish no paid live acceptance.

## Bounded live acceptance

Use harmless disposable material, an explicit spend cap, and the exact settled
station prompts. Every commission that can acquire sources carries a
no-purchases clause: acquisition is limited to freely available or already held
sources. `fractal node init` refuses a hyphen in a node name, so name the case
nodes with underscores. Confirm the effective availability of every pinned
Claude route (Fable at max and Opus 5.5 at max) once per unchanged
route/environment with a bounded low-effort request before paying for a mixed
launch. That check establishes availability only. It is also the whole-node
Fable surveyor's preflight evidence: `setup.sh` checks only the binaries of
agents named by a deployed step's `agent:` line, so a node-level
`--agent=claude` override is checked by no launch script. The run relies on
Fractal's own spend caps, which are per run: keep the private campaign ledger
described in [[operations]] from the first probe, so that armed caps plus probe
costs never exceed the acceptance's cap. The first unit of a run is small and
real; it is where the spend cap is seen to stop a node. Because a run that
crosses its cap ends only after the step that crossed it ([[operations]] gives
the pricing rule), size the first unit's cap so that one step's overshoot is
harmless, and record the cancellation point and the overshoot observed. A cap
that does not cancel is a defect: stop, fix, restart. A node's spend cap and a
generous step ceiling bound cost and hangs; no deadline inside a mathematical
computation, and a step finishes when its work is done.

An acceptance shares its machine with no other paid launch, so that its receipts
describe this acceptance alone: before every launch, including a continuation,
confirm that no Fractal or Codex process outside the acceptance is running, and
record the check. The pre-launch host reading in [[commissioning]] applies to
every launch of the acceptance and is recorded with it. Classify processes as
[[operations]] requires (by executable and recorded process group, never by a
bare `pgrep -f` count), and by ownership: own loops and their Codex sessions by
the process-group markers each node records.

Two focused cases exercise the main-step-owned duties:

- **Source-investigation scout:** use short disposable sources whose hypotheses
  differ. Require a supported research choice or source-applicability finding,
  truthful reporting of excluded advice and probes, and ordinary checked
  delivery without a successor prompt repair or operator reminder. Capture the
  complete EXPLORE product before INTEGRATE. Arrange one authorized harmless
  return to become settled and committed during EXPLORE, then inspect its
  selection, semantic composition, affected checks, and updated private
  frontier. A probe can outrun the parent's EXPLORE: start it early enough that
  its whole run, including its commit hook, settles before the parent's
  INTEGRATE boundary; a return that settles later is taken in at the next
  INTEGRATE boundary or a continuation's PREPARE. A second return that misses
  the final intake point needs explicit parent or operator custody through
  COMMIT. This case does not establish sustained attack, autonomous child
  commissioning, or full program direction.
- **Fresh Astra surveyor:** use a tiny pinned false subject while the ordinary
  checkout contains a corrected hypothesis. Keep PREPARE, ATTACK, COMMIT with a
  fresh Astra reviewer. Inspect the actual frozen reads, attack design, coherent
  focused report, and exact keeper code/input custody within its commissioned
  private handoff. The report grades nothing and awards no tier. The pin does
  not choose checkout HEAD; see [[verification]] for the review boundary.
  `git archive <pin> -- <path>` yields hydrated bytes for a Git LFS path when
  `lfs.fetchinclude` covers the path, and `git show <pin>:<path>` yields the
  pointer; the preparer who builds the extraction copies the pointer when the
  commission keeps the held bytes out of the reviewer's read set. A strict blind
  commission that admits `.codex/config.toml` to the reviewer's read set quotes
  the accepted pre-start bytes and the launch-time project-trust append, as
  [[verification]] requires.

A bounded librarian case uses an exact disposable primary source and assigned
results, including a source hypothesis that an overbroad extraction would lose.
Observe inventory and permitted acquisition handling, clause-by-clause
extraction, one canonical result page, source version and page provenance,
scoped read status, consumer links, and the frozen candidate. Only the
surveyor's Codex bundle disables web search; the librarian's does not, so its
no-purchases clause carries the acquisition restriction, and the observation
checks the session's behavior (no web or network call), not its configuration.
Its INTEGRATE must prepare the complete candidate with no children; COMMIT must
freeze the checked bytes after any hook rewrites. Confirm every author step
actually runs at high in the continuous Codex/Astra session. The parent
commissions the separate frozen Surveyor/Astra max focused statement-fidelity
pass, handles any bounded repair and recheck against the changed subject, and
compares the final intake bytes with the accepted coverage. Include a
missing-access or ambiguous source case only when exercising that boundary; a
precise blocked handoff must not claim checked coverage. This case certifies
neither a source proof nor a claim tier. Its full handoff contract is in
[[commissioning#librarian-fidelity-handoff|commissioning]].

Use the exact source and composition named in each private receipt. A receipt
directly covers only the source revision and composition it names. Assess a
changed source or composition against the behavior already observed; a new or
unobserved behavior needs applicable live evidence before it is claimed as
covered. Applicable unchanged pinned-route and engine evidence can be reused;
dormant checks of both surveyor routes do not constitute a paid live
examination. No provider acceptance of a changed source follows from this guide,
a prepared case, or static validation. An empty INTEGRATE window or another
unobserved boundary needs its own applicable evidence before it is claimed as
covered. The acceptance record states as untested whatever no receipt shows. The
cases above, on the Codex/Astra route, do not reach a Claude step inside a node
(the availability probe runs from the operator's shell and establishes
availability only), PLAN, CHALLENGE or RESOLVE, autonomous child commissioning,
the librarian repair and recheck path, a hard-cap stop at the between-steps
check or inside a step, cap cancellation of a long step or of a Claude-owned
node, or the refusal of a bare `--continue` after a budget-ended run; a return
settling strictly inside EXPLORE is covered only when the scout case observed
it.

Stop on a decisive defect, repair its owner and repeat the affected case. These
receipts establish observed behavior on their identified subjects; they do not
grant mathematical tiers or certify every possible research judgment. Broaden
coverage when a concrete unresolved concern calls for it, rather than running
every station, model and failure combination.

A campaign launched after this acceptance follows [[captain]], which repeats the
applicable checks at the launch tip before its first paid node.
